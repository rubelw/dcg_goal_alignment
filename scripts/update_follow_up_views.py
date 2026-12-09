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
    as_of = date.fromisoformat(re.search(r"(?m)^\*\*Status checked as of:\*\* (\d{4}-\d{2}-\d{2})$", source)[1])
    sections = ("Do next", "Waiting", "Past due", "Done")
    assignments = defaultdict(lambda: defaultdict(list))
    seen = set()
    for action, record in re.findall(r"(?ms)^## (W\d+)\n(.*?)(?=^## |\Z)", source):
        if action in seen:
            raise ValueError(f"Duplicate follow-up ID: {action}")
        seen.add(action)
        fields = dict(re.findall(r"(?m)^- \*\*([^*]+):\*\* (.+)$", record))
        try:
            owners = [owner.strip() for owner in fields["Owner"].split("·")]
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
        proposed = "(proposed)" in due
        waiting = fields["Waiting for"]
        if closure.rstrip(".") != "Open":
            section = "Done"
        elif due_date < as_of and not proposed:
            section = "Past due"
        elif waiting != "None.":
            section = "Waiting"
        else:
            section = "Do next"
        if due_date < as_of and proposed and section != "Done":
            due_label += " · Date needs review"
        elif due_match and not proposed:
            due_label += " (confirmed)"
        tasks = dict(re.findall(r"(?m)^  - (.+?): (.+)$", record))
        if set(tasks) != set(owners):
            raise ValueError(f"Role tasks must match owners for {action}")
        for owner in dict.fromkeys(owners):
            entry = (
                f"- **Due {due_label}** · [{action}](../open-follow-ups.md#{action.lower()}) · {tasks[owner]}\n"
                f"  - **{status}** Proposed Board review: {review} Closeout: {closure}\n"
                f"  - **Waiting for:** {waiting}"
            )
            if "Supports" in fields:
                entry += f"\n  - **Supports:** {fields['Supports']}"
            if "Case-study proposed measure" in fields:
                entry += f"\n  - **Case-study proposed measure:** {fields['Case-study proposed measure']}"
            assignments[owner][section].append((due_date, action, entry))
    if not seen:
        raise ValueError("No follow-up records found")

    lines = [
        "# Assignments by owner",
        "",
        "**Independent case-study checklist.** Find suggested requests by reporting role. The roles and dates carry no authority as DCG staff assignments or Board directions.",
        "An open item means this review still needs evidence. The W07–W11 measures are case-study proposals.",
        "Staff reports go through the superintendent. For W05, the secretary records the dates.",
        "",
        "This page is generated from [Open follow-ups](../open-follow-ups.md).",
        f"**Status checked as of:** {as_of.isoformat()}",
        "After editing the tracker or changing its check date, run `python3 scripts/update_follow_up_views.py`.",
        "",
    ]
    for owner, entries in sorted(assignments.items()):
        lines.extend([f"## {owner}", ""])
        for section in sections:
            items = entries[section]
            lines.extend([f"### {section}", "", *(entry for _, _, entry in sorted(items)), *(["None."] if not items else []), ""])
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
