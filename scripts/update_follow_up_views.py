"""Refresh the owner view from the central public follow-up records."""

import argparse
from collections import defaultdict
from datetime import date
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TRACKER = Path("dcg-current/open-follow-ups.md")
OWNER_VIEW = Path("dcg-current/follow-ups/by-owner.md")


def render_owner_view(source):
    assignments = defaultdict(list)
    seen = set()
    for action, record in re.findall(r"(?ms)^## (W\d+)\n(.*?)(?=^## |\Z)", source):
        if action in seen:
            raise ValueError(f"Duplicate follow-up ID: {action}")
        seen.add(action)
        fields = dict(re.findall(r"(?m)^- \*\*([^*]+):\*\* (.+)$", record))
        try:
            owners = [owner.strip() for owner in fields["Owner"].split("·")]
            step = fields["Next step"]
            status, closure = fields["Status"].split(" **Closed on and evidence:** ", 1)
            due, review = fields["Staff due"].split(" **Proposed Board review:** ", 1)
        except (KeyError, ValueError) as error:
            raise ValueError(f"Incomplete follow-up record: {action}") from error
        if not all(owners):
            raise ValueError(f"Missing owner for {action}")
        due_match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})(?: \(proposed\))?\.?", due)
        if due_match:
            due_date = date.fromisoformat(due_match[1])
            due_label = f"{due_date:%B} {due_date.day}, {due_date.year}"
            if "(proposed)" in due:
                due_label += " (proposed)"
        elif due == "Unconfirmed.":
            due_date = date.max
            due_label = "Unconfirmed"
        else:
            raise ValueError(f"Use YYYY-MM-DD or Unconfirmed for the staff due date on {action}")
        entry = (f"- **Due {due_label}** · [{action}](../open-follow-ups.md#{action.lower()}) · {step}\n"
                 f"  - **{status}** Proposed Board review: {review} Closeout: {closure}")
        if "Supports" in fields:
            entry += f"\n  - **Supports:** {fields['Supports']}"
        for owner in dict.fromkeys(owners):
            assignments[owner].append((due_date, action, entry))
    if not seen:
        raise ValueError("No follow-up records found")

    lines = [
        "# Assignments by owner",
        "",
        "**Independent public-record review.** Find your role to see your follow-ups in staff due-date order.",
        "Staff reports go through the superintendent. For W05, the secretary records the dates.",
        "",
        "This page is generated from [Open follow-ups](../open-follow-ups.md).",
        "Edit the tracker on a branch in this repository. GitHub refreshes this page after you push.",
        "",
    ]
    for owner, entries in sorted(assignments.items()):
        lines.extend([f"## {owner}", "", *(entry for _, _, entry in sorted(entries)), ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that the owner view is current.")
    args = parser.parse_args()
    expected = render_owner_view((ROOT / TRACKER).read_text())
    output = ROOT / OWNER_VIEW
    if args.check:
        if not output.exists() or output.read_text() != expected:
            parser.exit(1, "Owner view is stale. Run python3 scripts/update_follow_up_views.py.\n")
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(expected)


if __name__ == "__main__":
    main()
