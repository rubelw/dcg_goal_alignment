#!/usr/bin/env python3
"""Summarize reviewer-entered evidence for the local DCG governance pilot."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "analysis/guides/dcg-governance-pilot.json"
STATES = {"met", "contradicted", "missing", "not_applicable", "review_required"}


def markdown_anchors(text):
    """Read ATX and setext headings and explicit HTML anchors outside fenced code."""
    anchors = set()
    used_slugs = set()
    fence = None
    previous = ""
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker and fence is None:
            fence = marker[1]
            previous = ""
            continue
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if line.startswith(("    ", "\t")):
            previous = ""
            continue
        for tag in re.findall(r"<[A-Za-z][^>]*>", line):
            anchors.update(re.findall(r"""\s(?:id|name)=["']([^"']+)["']""", tag))
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        underline = re.fullmatch(r" {0,3}(?:=+|-+)\s*", line)
        title = heading[1] if heading else previous if underline else ""
        if title:
            slug = re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-")
            candidate = slug
            suffix = 1
            while candidate in used_slugs:
                candidate = f"{slug}-{suffix}"
                suffix += 1
            used_slugs.add(candidate)
            anchors.add(candidate)
        previous = line.strip() if not heading and not underline else ""
    return anchors


def saved_reference(root, reference):
    """Verify a repository file and, for Markdown, a supported fragment."""
    if not isinstance(reference, str) or not reference.strip():
        return False
    path_text, separator, fragment = reference.partition("#")
    relative = Path(unquote(path_text))
    if relative.is_absolute():
        return False
    root = root.resolve()
    try:
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            return False
        if separator and path.suffix.lower() in {".md", ".markdown"}:
            return unquote(fragment) in markdown_anchors(path.read_text(encoding="utf-8"))
    except (OSError, RuntimeError, ValueError):
        return False
    return True


def validate_check_ids(checks):
    if not isinstance(checks, list) or not checks:
        raise ValueError("Supply at least one check.")
    ids = set()
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Each check must be an object.")
        check_id = check.get("id")
        if not isinstance(check_id, str) or not check_id.strip() or check_id in ids:
            raise ValueError("Supply nonempty, unique check IDs.")
        ids.add(check_id)


def evaluate(check, root=ROOT):
    criteria = check["criteria"]
    if not criteria:
        raise ValueError("A test must list at least one acceptance criterion.")
    authority = check.get("authority")
    if not isinstance(authority, list) or not authority or not all(
        isinstance(ref, str) and ref.strip() for ref in authority
    ):
        raise ValueError("A check must list at least one governing authority reference.")
    if any(not saved_reference(root, ref) for ref in authority):
        return "UNVERIFIED"
    results = []
    for criterion in criteria:
        result = criterion["evidence_state"]
        if result not in STATES:
            raise ValueError(f"Unknown evidence state: {result}")
        citations = criterion.get("citations", [])
        if not isinstance(citations, list) or (result != "missing" and not citations) or any(
            not saved_reference(root, ref) for ref in citations
        ):
            result = "missing"
        results.append(result)
    if "contradicted" in results:
        return "FAIL"
    if "review_required" in results:
        return "REVIEW REQUIRED"
    if all(result == "not_applicable" for result in results):
        return "NOT APPLICABLE"
    if "missing" in results:
        return "PARTIAL" if "met" in results else "UNVERIFIED"
    return "PASS"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", type=Path, default=PILOT)
    args = parser.parse_args()
    try:
        pilot = json.loads(args.review.read_text(encoding="utf-8"))
        validate_check_ids(pilot["checks"])
        outcomes = [(check, evaluate(check)) for check in pilot["checks"]]
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Invalid evidence review: {error}\n")
    print(f'DCG governance pilot · {pilot["review_date"]}')
    counts = Counter()
    for check, status in outcomes:
        counts[status] += 1
        print(f'{status} {check["id"]} — {check["title"]} ({check["period"]})')
        print(f'  Follow-up: {check["follow_up"]}')
    print(" · ".join(f"{count} {status.lower()}" for status, count in sorted(counts.items())))
    return int(any(status not in {"PASS", "NOT APPLICABLE"} for _, status in outcomes))


if __name__ == "__main__":
    raise SystemExit(main())
