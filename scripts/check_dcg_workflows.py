"""Identify procedure diagrams that need review after a source file changes."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-coverage", action="store_true", help="Regenerate the public policy coverage counts.")
    args = parser.parse_args()
    data = ROOT / "docs/_data"
    workflows = json.loads((data / "dcg_workflows.json").read_text(encoding="utf-8"))
    stale = []
    for workflow in workflows:
        for source in workflow["sources"]:
            path = ROOT / source["path"]
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != source["sha256"]:
                stale.append(f'{workflow["id"]}: {source["path"]}')
    if stale:
        print("Review the affected steps against the current adopted records before updating source hashes:")
        print("\n".join(stale))
        return 1
    ids = {workflow["id"] for workflow in workflows}
    gaps = json.loads((data / "dcg_workflow_gaps.json").read_text(encoding="utf-8"))
    if len(ids) != len(workflows) or any(item["workflow"] and item["workflow"] not in ids for item in gaps["items"]):
        print("Workflow IDs must be unique and every related-workflow link must resolve.")
        return 1
    linked = {ROOT / source["path"] for workflow in workflows for source in workflow["sources"]}
    manuals = sorted((ROOT / "policies/verified").glob("manual-*"))
    if not manuals:
        print("No saved policy manual found.")
        return 1
    policies = sorted(manuals[-1].glob("[1-9]*.md"))
    coverage = []
    for series in sorted({path.name[0] for path in policies}):
        files = {path for path in policies if path.name.startswith(series)}
        coverage.append(dict(series=f"{series}00", saved=len(files),
                             linked=len(files & linked), remaining=len(files - linked)))
    report = data / "dcg_workflow_coverage.json"
    expected = json.dumps(coverage, indent=2) + "\n"
    if args.refresh_coverage:
        report.write_text(expected, encoding="utf-8")
    elif not report.is_file() or report.read_text(encoding="utf-8") != expected:
        print("Coverage changed. Review the new records and run this check with --refresh-coverage.")
        return 1
    print(f"Verified saved sources for {len(workflows)} DCG workflows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
