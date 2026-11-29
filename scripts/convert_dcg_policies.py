"""Convert the supplied DCG policy PDFs to a traceable Markdown snapshot."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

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


def render_page(text):
    """Keep layout-sensitive blocks intact while exposing prose as editable paragraphs."""
    blocks = []
    for block in re.split(r"\n[ \t]*\n", text.strip("\n")):
        if not block.strip():
            continue
        lines = [line.rstrip() for line in block.splitlines()]
        layout = any(re.search(r"^ {2,}|\S {2,}\S", line) for line in lines)
        starts_list = any(re.match(r"\s*(?:[*•-]|\d+[.)]|[a-zA-Z][.)])\s", line) for line in lines)
        if layout or starts_list or any(line.lstrip().startswith(("#", ">", "|")) for line in lines):
            blocks.append("~~~text\n" + "\n".join(lines) + "\n~~~")
        else:
            blocks.append(" ".join(line.strip() for line in lines))
    return "\n\n".join(blocks)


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
        warnings = []
        if ocr:
            warnings.append(f"OCR pages {', '.join(map(str, ocr))}. Verify against the PDF.")
        if kind != "Reference" and duplicates[kind, code] > 1:
            warnings.append("Another source file has this identifier. Verify which version applies.")
        heading = title if kind == "Reference" else f"{kind} {code} — {title}"
        sections = []
        for i, content in enumerate(pages, 1):
            note = "**OCR transcript. Check this page against the PDF.**\n\n" if i in ocr else ""
            rendered = render_page(content) or "*No text recovered. Consult the original PDF.*"
            # A Markdown cleanup must never remove a non-whitespace character from the source.
            normalize = lambda value: re.sub(r"\s+", "", value)
            recovered = re.sub(r"(?m)^~~~(?:text)?$", "", rendered)
            if content.strip() and normalize(content) != normalize(recovered):
                raise ValueError(f"Text changed in {pdf.name}, page {i}")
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
