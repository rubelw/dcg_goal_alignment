#!/usr/bin/env python3
"""Check the order and timing of reviewed process events against dated requirements."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path

if __package__:
    from .check_dcg_governance_evidence import saved_reference, validate_check_ids
else:
    from check_dcg_governance_evidence import saved_reference, validate_check_ids

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TRACE = ROOT / "analysis/guides/dcg-process-trace.json"


def check_trace(data, root=ROOT):
    checks = data["checks"]
    validate_check_ids(checks)
    as_of = date.fromisoformat(data["as_of"])
    events = data["events"]
    for check in checks:
        before = events[check["start"]]
        after = events[check["end"]]
        missing = []
        for event_id, event in ((check["start"], before), (check["end"], after)):
            if (event.get("status") != "verified" or not event.get("date")
                    or not event.get("source") or not saved_reference(root, event["source"])):
                missing.append(event_id + ": " + event.get("reason", "Verify the dated event and source."))
        if missing:
            yield check["id"], "UNVERIFIED", " ".join(missing)
            continue
        start, end = (date.fromisoformat(event["date"]) for event in (before, after))
        if start > as_of or end > as_of:
            yield check["id"], "UNVERIFIED", "An event falls after the review date."
            continue
        target = data["requirements"][check["requirement"]]
        if not saved_reference(root, target["source"]):
            yield check["id"], "UNVERIFIED", "Governing source is missing."
            continue
        if target.get("effective_from") is None:
            yield check["id"], "REVIEW REQUIRED", "Governing version or effective date needs confirmation."
            continue
        first = date.fromisoformat(target["effective_from"])
        last = date.fromisoformat(target["effective_through"]) if target.get("effective_through") else as_of
        if not first <= start <= last or not first <= end <= last:
            yield check["id"], "REVIEW REQUIRED", "The events and rule are from different periods."
            continue
        days = (end - start).days
        if days < 0:
            yield check["id"], "FAIL", "Recorded dates show the second step occurred before the first."
        elif "calendar_days" in target and days > target["calendar_days"]:
            yield check["id"], "FAIL", f"{days} calendar days elapsed. Limit is {target['calendar_days']}."
        else:
            yield check["id"], "PASS", f"Recorded order fits the check. {days} calendar days elapsed."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, default=DEFAULT_TRACE)
    args = parser.parse_args()
    try:
        data = json.loads(args.trace.read_text(encoding="utf-8"))
        results = list(check_trace(data))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Invalid process trace: {error}\n")
    counts = Counter(status for _, status, _ in results)
    for check_id, status, detail in results:
        print(f"{status} {check_id} — {detail}")
    print(" · ".join(f"{count} {status.lower()}" for status, count in sorted(counts.items())))
    return int(any(status != "PASS" for _, status, _ in results))


if __name__ == "__main__":
    raise SystemExit(main())
