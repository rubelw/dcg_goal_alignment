#!/usr/bin/env python3
"""List saved DCG meeting records and fingerprints without using the network."""

import argparse
from datetime import date
import hashlib
from pathlib import Path
import re
import subprocess


DATE = re.compile(r"\b(\d{1,2})[/-](\d{1,2})[/-](20\d{2})\b")
TYPE = re.compile(r"regular meeting|special meeting|(?:board )?workshop|work session", re.I)
NAME = re.compile(r"agenda|minutes|^attachment", re.I)


def inventory(root, day, meeting_type):
    packet_root = root / "sources" / "dcg" / "board_meetings"
    date_folders = {day.isoformat(), f"{day.year}-{day.month}-{day.day}"}
    for path in sorted(packet_root.rglob("*.pdf")):
        dated_folder = not date_folders.isdisjoint(path.parts)
        document = NAME.search(path.name) or "minutes_and_transcripts" in path.parts
        if not dated_folder and not document:
            continue
        if document:
            # Later packets may include earlier minutes as generic attachments.
            result = subprocess.run(
                ["pdftotext", "-f", "1", "-l", "1", "-layout", str(path), "-"],
                capture_output=True, text=True, errors="replace",
            )
            header = "\n".join(result.stdout.splitlines()[:30])
            dates = {tuple(map(int, match)) for match in DATE.findall(header)}
            if (day.month, day.day, day.year) in dates:
                kind = "minutes candidate" if "meeting minutes" in header.lower() else "agenda or dated document candidate"
                match = TYPE.search(header)
                if not match:
                    kind += " (meeting type unclear)"
                elif meeting_type not in match[0].lower() and not (
                    meeting_type == "workshop" and "work session" in match[0].lower()
                ):
                    continue
            elif dated_folder:
                kind = "review manually (wrong date or unreadable header)"
            else:
                continue
        else:
            kind = "packet file to inspect"
        with path.open("rb") as file:
            digest = hashlib.file_digest(file, "sha256").hexdigest()
        yield kind, digest, path.relative_to(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("date", type=date.fromisoformat)
    parser.add_argument("--type", required=True, choices=("regular", "special", "workshop"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    for kind, digest, path in inventory(args.root.resolve(), args.date, args.type):
        print(f"{kind}\t{digest}\t{path}")


if __name__ == "__main__":
    main()
