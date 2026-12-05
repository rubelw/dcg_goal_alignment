#!/usr/bin/env python3
"""Build the downloadable starter kit from its editable Markdown files."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "examples/new-district-starter"
ARCHIVE = ROOT / "docs/new-district-starter.zip"


def main():
    with ZipFile(ARCHIVE, "w") as archive:
        for path in sorted(STARTER.rglob("*.md")):
            entry = ZipInfo(path.relative_to(STARTER.parent).as_posix())
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, path.read_bytes())


if __name__ == "__main__":
    main()
