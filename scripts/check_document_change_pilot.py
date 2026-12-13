#!/usr/bin/env python3
"""Check fictional document-change cases without editing any project files."""

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE = ROOT / "tests/fixtures/document-change-pilot.json"


def check_trend(trend):
    baseline, latest = trend["baseline"], trend["latest"]
    rates = []
    for result in (baseline, latest):
        count, total = result.get("count"), result.get("total")
        if count is None or total is None:
            return "BLOCKED", f'{result["period"]} needs a count and total.'
        if type(count) is not int or type(total) is not int or not 0 <= count <= total or total == 0:
            return "FAIL", f'{result["period"]} has an invalid count or total.'
        rates.append(f'{result["period"]} {count}/{total} ({count / total:.1%})')

    comparisons = ("group", "measure", "definition")
    summary = "; ".join(rates)
    for field in comparisons:
        if not baseline.get(field) or not latest.get(field):
            return "BLOCKED", f"{summary}. Comparison needs the {field} for both periods."
        if baseline[field] != latest[field]:
            return "BLOCKED", f"{summary}. Different {field}: {baseline[field]} vs {latest[field]}."
    return "PASS", f"{summary}. Group, measure and definition match in the fixture."


def run_checks(manifest):
    if manifest.get("fictional") is not True:
        raise ValueError("The pilot accepts only fixtures marked fictional.")
    cases = manifest["cases"]
    if not cases or len({case["id"] for case in cases}) != len(cases):
        raise ValueError("Provide nonempty cases with unique IDs.")
    results = []
    for case in cases:
        case_id = case["id"]
        source_path = (ROOT / case["source_review"].split("#", 1)[0]).resolve()
        if not source_path.is_relative_to(ROOT) or not source_path.is_file():
            results.append((case_id, "source", "BLOCKED", "Saved source review is missing."))
        candidate = case["candidate"]
        actual_hash = hashlib.sha256(candidate["text"].encode()).hexdigest()
        if actual_hash == candidate["reviewed_sha256"]:
            results.append((case_id, "draft-version", "PASS", "Candidate matches the reviewed text."))
        else:
            results.append((case_id, "draft-version", "FAIL", "Draft review is stale. Candidate text changed."))
        for handoff in case.get("handoffs", []):
            expected, recorded = handoff["expected"], handoff["recorded"]
            if not recorded:
                status, reason = "BLOCKED", f'{handoff["from"]} needs evidence for the route to {expected}.'
            elif expected != recorded:
                status, reason = "FAIL", f'{handoff["from"]} points to {recorded}. Expected {expected}.'
            else:
                status, reason = "PASS", f'{handoff["from"]} routes to {recorded}.'
            results.append((case_id, handoff["id"], status, reason))
        if "trend" in case:
            trend = case["trend"]
            status, reason = check_trend(trend)
            results.append((case_id, trend["id"], status, reason))
    keys = [(case_id, check_id) for case_id, check_id, _, _ in results]
    if len(set(keys)) != len(keys):
        raise ValueError("Check IDs must be unique within each case.")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, nargs="?", default=DEFAULT_FIXTURE)
    args = parser.parse_args()
    try:
        results = run_checks(json.loads(args.fixture.read_text(encoding="utf-8")))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Invalid fixture: {error}\n")
    print("Fictional document-change pilot")
    for case_id, check_id, status, reason in results:
        print(f"{status} {case_id}/{check_id} — {reason}")
    print(" · ".join(f"{sum(result[2] == status for result in results)} {status.lower()}"
                     for status in ("PASS", "FAIL", "BLOCKED")))
    return int(any(result[2] != "PASS" for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
