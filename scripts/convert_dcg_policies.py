"""Convert the supplied DCG policy PDFs to a traceable Markdown snapshot."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources/dcg/additional_llm_data/dcg_school_board_policies"
MANUAL = "https://simbli.eboardsolutions.com/Policy/PolicyListing.aspx?S=36031143"
NAME = re.compile(r"^(Policy|Regulation|Exhibit)\s+(\S+)\s+(.+)$")


def extract(pdf):
    raw = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    pages = raw.split("\f")
    if pages[-1] == "":
        pages.pop()
    ocr = []
    for i, text in enumerate(pages, 1):
        if text.strip():
            continue
        with TemporaryDirectory() as temp:
            image = Path(temp) / "page"
            subprocess.run(["pdftoppm", "-f", str(i), "-l", str(i), "-r", "250",
                            "-singlefile", "-png", str(pdf), str(image)], check=True)
            pages[i - 1] = subprocess.check_output(
                ["tesseract", str(image.with_suffix(".png")), "stdout", "quiet"], text=True
            )
            ocr.append(i)
    return pages, ocr


LIST_MARKER = re.compile(r"^(?P<mark>[•●▪◦○‣*–—-]|\d+[.)]|[A-Za-z][.)]|[ivxlcdmIVXLCDM]{2,}[.)]|\([0-9A-Za-z]+\))\s+(?P<body>.+)$")


def graphical_bullets(pdf, pages):
    """Restore dots drawn as shapes that Poppler's text output omits."""
    xml = subprocess.check_output(["pdftotext", "-bbox-layout", str(pdf), "-"])
    document = ET.fromstring(xml)
    result = {}
    for index, page in enumerate(document.findall(".//{*}page"), 1):
        lines = pages[index - 1].splitlines()
        candidates = {
            " ".join(line.strip().split())
            for line in lines if line.startswith("  ") and len(line.strip()) > 5
            and not LIST_MARKER.match(line.strip())
        }
        if not candidates:
            continue
        positions = []
        for line in page.findall(".//{*}line"):
            words = line.findall("{*}word")
            key = " ".join(" ".join((word.text or "") for word in words).split())
            if key in candidates:
                positions.append((key, float(line.get("xMin")), float(line.get("yMin")),
                                  float(line.get("yMax"))))
        if not positions:
            continue
        with TemporaryDirectory() as temp:
            image = Path(temp) / "page"
            subprocess.run(["pdftoppm", "-f", str(index), "-l", str(index), "-r", "144",
                            "-gray", "-singlefile", str(pdf), str(image)],
                           check=True, stderr=subprocess.PIPE)
            pixels = image.with_suffix(".pgm").read_bytes()
        magic, dimensions, max_value, pixels = pixels.split(b"\n", 3)
        if magic != b"P5" or max_value != b"255":
            raise ValueError(f"Unexpected grayscale image format for {pdf.name}, page {index}")
        width, height = map(int, dimensions.split())
        x_scale = width / float(page.get("width"))
        y_scale = height / float(page.get("height"))
        bullets = Counter()
        for key, left, top, bottom in positions:
            x0 = max(0, round((left - 13) * x_scale))
            x1 = max(0, round((left - 2.5) * x_scale))
            center = (top + bottom) / 2
            y0 = max(0, round((center - 3) * y_scale))
            y1 = min(height, round((center + 3) * y_scale))
            ink = [(x, y) for y in range(y0, y1) for x in range(x0, x1)
                   if pixels[y * width + x] < 105]
            if not ink:
                continue
            xs, ys = zip(*ink)
            dx, dy = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
            # A compact, isolated mark is a bullet. Exclude borders and text at crop edges.
            if (2 <= dx <= 10 and 2 <= dy <= 10 and .6 <= dx / dy <= 1.7
                    and len(ink) >= dx * dy / 2
                    and min(xs) > x0 and max(xs) < x1 - 1
                    and min(ys) > y0 and max(ys) < y1 - 1):
                bullets[key] += 1
        result[index] = bullets
    return result


def render_page(text, bullets=None):
    """Render prose and lists, keeping spacing where a table or form needs it."""
    bullets = (bullets or Counter()).copy()
    output = []
    audit = []

    def prose(lines):
        if not lines:
            return
        first = lines[0].strip()
        if len(lines) == 1 and re.match(r"^(?:Policy|Regulation|Exhibit) .+?\s{2,}Status:", first):
            title, status = re.split(r"\s{2,}(?=Status:)", first)
            output.extend((f"**{title}**", f"**{status}**"))
        elif len(lines) == 1 and first.startswith("Original Adopted Date:"):
            output.append(re.sub(r"((?:Original Adopted|Last Revised|Last Reviewed) Date:)", r"**\1**", first))
        else:
            merged = " ".join(line.strip() for line in lines)
            # Escape Markdown control characters only when they would begin a block.
            if merged.startswith(("#", ">", "|", "-", "*", "_", "`")):
                merged = chr(92) + merged
            output.append(merged)
        audit.extend(lines)

    for block in re.split(r"\n[ \t]*\n", text.strip("\n")):
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue
        marks = []
        for line in lines:
            stripped = line.strip()
            mark = LIST_MARKER.match(stripped)
            key = " ".join(stripped.split())
            if mark:
                marks.append((mark["mark"], mark["body"]))
            elif bullets[key]:
                marks.append(("•", stripped))
                bullets[key] -= 1
            else:
                marks.append(None)

        column_rows = sum(bool(re.search(r"\S {4,}\S", line)) for line in lines)
        if column_rows >= 2 or (column_rows and re.search(r"_{4,}", block)):
            output.append("~~~text\n" + "\n".join(lines) + "\n~~~")
            audit.extend(lines)
            continue

        current = []
        stack = []
        for line, mark in zip(lines, marks):
            indent = len(line) - len(line.lstrip())
            if mark:
                prose(current)
                current = []
                marker, body = mark
                while stack and indent < stack[-1] - 1:
                    stack.pop()
                if not stack or indent > stack[-1] + 1:
                    stack.append(indent)
                level = len(stack) - 1
                if re.fullmatch(r"\d+[.)]", marker):
                    prefix = marker
                elif re.fullmatch(r"(?:[A-Za-z]+[.)]|\([0-9A-Za-z]+\))", marker):
                    prefix = "- " + marker
                else:
                    prefix = "-"
                item = "    " * level + prefix + " " + body
                if output and re.match(r"^(?: {4})*(?:-|\d+[.)]) ", output[-1]):
                    output[-1] += "\n" + item
                else:
                    output.append(item)
                audit.append(line)
            elif stack and indent >= stack[-1] - 1:
                output[-1] += " " + line.strip()
                audit.append(line)
            else:
                stack.clear()
                previous = current[-1] if current else ""
                previous_indent = len(previous) - len(previous.lstrip())
                starts_list_intro = previous.endswith(".") and line.endswith(":")
                if current and (abs(indent - previous_indent) > 1
                                or starts_list_intro
                                or (previous.endswith((".", ";", ":")) and len(previous) < 95)):
                    prose(current)
                    current = []
                current.append(line)
        prose(current)
    if "".join(re.sub(r"\s+", "", line) for line in audit) != re.sub(r"\s+", "", text):
        raise ValueError("Policy lines changed order or were lost during formatting.")
    return "\n\n".join(output)


def convert(source, output):
    pdfs = sorted(source.glob("*.pdf"))
    if not pdfs:
        raise ValueError(f"No PDFs found in {source}")
    entries = []
    for pdf in pdfs:
        normalized = " ".join(pdf.stem.split())
        match = NAME.fullmatch(re.sub(r"(?<=\d) +(?=-[RE]\()", "", normalized))
        kind, code, title = match.groups() if match else ("Reference", "—", normalized)
        slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
        # Long export filenames are often truncated. The digest also prevents a slug collision.
        digest = sha256(pdf.name.encode()).hexdigest()[:10]
        filename = f"{slug[:100].rstrip('-')}-{digest}.md"
        entries.append((kind, code, title, pdf, filename))
    duplicates = Counter((kind, code) for kind, code, *_ in entries)
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    for kind, code, title, pdf, filename in entries:
        pages, ocr = extract(pdf)
        bullets = graphical_bullets(pdf, pages)
        warnings = []
        if ocr:
            warnings.append(f"OCR pages {', '.join(map(str, ocr))}. Verify against the PDF.")
        if kind != "Reference" and duplicates[kind, code] > 1:
            warnings.append("Another source file has this identifier. Verify which version applies.")
        heading = title if kind == "Reference" else f"{kind} {code} — {title}"
        sections = []
        for i, content in enumerate(pages, 1):
            note = "**OCR transcript. Check this page against the PDF.**\n\n" if i in ocr else ""
            rendered = render_page(content, bullets.get(i)) or "*No text recovered. Consult the original PDF.*"
            sections.append(f"## PDF page {i}\n\n{note}{rendered}")
        banner = "\n".join(f"- {warning}" for warning in warnings)
        metadata = (
            f"# {heading}\n\n"
            "**Archived working copy. Confirm the current wording in the official manual before proposing edits.**\n\n"
            f"- Source PDF: `{pdf.name}`\n"
            f"- Source SHA-256: `{sha256(pdf.read_bytes()).hexdigest()}`\n"
            f"- [Official DCG policy manual]({MANUAL})\n"
        )
        destination = output / filename
        source_hash = sha256(pdf.read_bytes()).hexdigest()
        if destination.exists() and f"Source SHA-256: `{source_hash}`" not in destination.read_text():
            raise ValueError(f"Source changed for {pdf.name}. Use a new snapshot directory.")
        destination.write_text(metadata + banner + "\n\n" + "\n\n".join(sections) + "\n")
        safe_title = heading.replace("|", "\\|")
        rows.append(f"| [{safe_title}]({filename}) | {len(pages)} | {' '.join(warnings) or 'Text extracted'} |")
    (output / "README.md").write_text(
        "# Archived DCG policy copies\n\n"
        f"{len(entries)} supplied PDFs converted to Markdown. Dates and status inside a copy describe its source PDF. "
        "Check the [official manual](" + MANUAL + ") for current wording.\n\n"
        "| Document | PDF pages | Review notes |\n| --- | ---: | --- |\n" +
        "\n".join(rows) + "\n"
    )
    print(f"Converted {len(entries)} PDFs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=ROOT / "policies/snapshot")
    args = parser.parse_args()
    convert(args.source, args.output)
