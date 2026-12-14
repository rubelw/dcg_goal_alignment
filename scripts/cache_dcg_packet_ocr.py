#!/usr/bin/env python3
"""Cache searchable text for scanned packet PDFs without altering the originals."""

import argparse
import hashlib
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "sources/dcg/board_meetings/archive/ocr-text-v2"


def cache_scan(pdf):
    if pdf.suffix.lower() != ".pdf" or not pdf.is_file():
        raise ValueError(f"Expected an existing PDF: {pdf}")

    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    target = CACHE / f"{digest}.txt"
    if target.is_file():
        return "cached", target

    extracted = subprocess.run(
        ["pdftotext", "-layout", str(pdf.resolve()), "-"],
        check=True, capture_output=True, text=True,
    )
    pages = extracted.stdout.removesuffix("\f").split("\f")
    scanned_pages = [number for number, page in enumerate(pages, start=1) if not page.strip()]
    if not scanned_pages:
        return "text already available", None

    with tempfile.TemporaryDirectory(prefix="dcg-packet-ocr-") as directory:
        prefix = Path(directory) / "page"
        image = prefix.with_suffix(".png")
        for number in scanned_pages:
            subprocess.run(
                ["pdftoppm", "-f", str(number), "-l", str(number), "-r", "165",
                 "-gray", "-png", "-singlefile", str(pdf.resolve()), str(prefix)],
                check=True, capture_output=True,
            )
            pages[number - 1] = subprocess.run(
                ["tesseract", str(image), "stdout", "quiet"],
                check=True, capture_output=True, text=True,
            ).stdout
    text = "\f".join(pages)
    if not text.strip():
        raise ValueError(f"OCR returned no text: {pdf}")

    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=CACHE, delete=False) as temporary:
        temporary_path = Path(temporary.name)
        temporary.write(text)
    temporary_path.replace(target)
    return "OCR saved", target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="PDF files or directories to scan")
    parser.add_argument("--file-list", type=Path, help="Text file with one PDF path per line")
    args = parser.parse_args()
    paths = list(args.paths)
    if args.file_list:
        paths.extend(Path(line) for line in args.file_list.read_text().splitlines() if line.strip())
    if not paths:
        parser.error("provide a PDF, directory, or --file-list")

    pdfs = dict.fromkeys(
        pdf.resolve()
        for path in paths
        for pdf in (sorted(path.rglob("*.pdf")) if path.is_dir() else (path,))
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as workers:
        for pdf, (status, cached) in zip(pdfs, workers.map(cache_scan, pdfs)):
            print(f"{status}\t{cached or ''}\t{pdf}", flush=True)


if __name__ == "__main__":
    main()
