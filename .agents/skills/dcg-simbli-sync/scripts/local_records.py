#!/usr/bin/env python3
"""List saved DCG meeting records and fingerprints without using the network."""

import argparse
from datetime import date
import hashlib
from pathlib import Path
import re
import subprocess


DATE = re.compile(r"\b(\d{1,2})[/-](\d{1,2})[/-](20\d{2})\b")
NAME = re.compile(r"agenda|minutes|^attachment", re.I)
MEETING_ID = re.compile(r"(?:^Simbli-|[?&]MID=)(\d+)\b", re.I)
TYPE_PATTERNS = {
    "bargaining": r"collective bargaining|bargaining proposal",
    "committee": r"committee|teacher quality meeting|\bTQ minutes\b",
    "workshop": r"workshop|work session",
    "hearing": r"public hearing",
    "organizational": r"organizational mtg|organizational meeting|annual and regular meeting|regular meeting.{0,8}(?:old|new) board",
    "special": r"special meeting",
    "regular": r"regular meeting",
}
TYPES = (*TYPE_PATTERNS, "other", "any")


def read_header(path):
    if path.suffix.lower() == ".md":
        return "\n".join(path.read_text(errors="replace").splitlines()[:12])
    result = subprocess.run(
        ["pdftotext", "-f", "1", "-l", "1", "-layout", str(path), "-"],
        capture_output=True, text=True, errors="replace",
    )
    return "\n".join(result.stdout.splitlines()[:30])


def matches_date(header, day):
    numeric = (day.month, day.day, day.year)
    if any(tuple(map(int, match)) == numeric for match in DATE.findall(header)):
        return True
    return bool(re.search(
        rf"\b{day:%B}\s+0?{day.day},?\s+{day.year}\b", header, re.I,
    ))


def matches_type(found, requested):
    if requested == "any" or found is None:
        return True
    if requested == "other":
        return found not in ("regular", "special")
    if requested == "special" and found == "hearing":
        return True
    if requested == "regular" and found == "organizational":
        return True
    return requested == found


def inventory(root, day, meeting_type, meeting_id=None):
    packet_root = root / "sources" / "dcg" / "board_meetings"
    date_folders = {day.isoformat(), f"{day.year}-{day.month}-{day.day}"}
    for path in sorted(packet_root.rglob("*")):
        if path.suffix.lower() not in {".pdf", ".md"} or not path.is_file():
            continue
        dated_folder = not date_folders.isdisjoint(path.parts)
        is_markdown = path.suffix.lower() == ".md"
        document = NAME.search(path.name) or "minutes_and_transcripts" in path.parts
        if is_markdown and not re.fullmatch(r"Simbli-\d+-(?:agenda|minutes)\.md", path.name, re.I):
            continue
        if not dated_folder and not document:
            continue

        header = read_header(path)
        ids = set(MEETING_ID.findall(path.name + "\n" + header))
        if meeting_id and ids and ids != {meeting_id}:
            continue
        # Classify from the title area so references to other meetings in the
        # body of an agenda do not change its type.
        title_lines = [line.strip() for line in header.splitlines() if line.strip()][:4]
        title = "\n".join(title_lines)
        found = next((kind for kind, pattern in TYPE_PATTERNS.items()
                      if re.search(pattern, title, re.I)), None)
        if not matches_type(found, meeting_type):
            continue
        if matches_date(header, day):
            if "minutes tab" in header.lower() and is_markdown:
                kind = "minutes tab outline"
            elif "minutes" in path.name.lower() or "meeting minutes" in header.lower():
                kind = "minutes candidate"
            else:
                kind = "agenda or dated document candidate"
            if not found:
                kind += " (meeting type unclear)"
            if re.search(r"cancell?ed", title, re.I):
                kind += " (cancelled listing)"
        elif dated_folder and document:
            kind = "review manually (wrong date or unreadable header)"
        elif dated_folder and not is_markdown:
            kind = "packet file to inspect"
        else:
            continue
        if meeting_id and not ids:
            kind += " (meeting ID unverified)"
        with path.open("rb") as file:
            digest = hashlib.file_digest(file, "sha256").hexdigest()
        yield kind, digest, path.relative_to(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("date", type=date.fromisoformat)
    parser.add_argument("--type", required=True, choices=TYPES,
                        help="use other for sessions besides regular and ordinary special meetings")
    parser.add_argument("--meeting-id", type=lambda value: str(int(value)),
                        help="exclude records tied to a different Simbli meeting ID")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    for kind, digest, path in inventory(args.root.resolve(), args.date, args.type, args.meeting_id):
        print(f"{kind}\t{digest}\t{path}")


if __name__ == "__main__":
    main()
