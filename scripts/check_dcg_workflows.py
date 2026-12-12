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
    anchors = [anchor for workflow in workflows for anchor in [workflow["id"], *workflow.get("aliases", [])]]
    gaps = json.loads((data / "dcg_workflow_gaps.json").read_text(encoding="utf-8"))
    if len(set(anchors)) != len(anchors) or any(item["workflow"] and item["workflow"] not in ids for item in gaps["items"]):
        print("Workflow anchors must be unique and every related-workflow link must resolve.")
        return 1
    linked = {}
    for workflow in workflows:
        for source in workflow["sources"]:
            linked.setdefault(ROOT / source["path"], []).append(workflow["id"])
    manuals = sorted((ROOT / "policies/verified").glob("manual-*"))
    if not manuals:
        print("No saved policy manual found.")
        return 1
    policies = sorted(manuals[-1].glob("[1-9]*.md"))
    screening_file = data / "dcg_workflow_screening.json"
    screening = json.loads(screening_file.read_text(encoding="utf-8"))
    unlinked_paths = {path.relative_to(ROOT).as_posix() for path in policies if path not in linked}
    if any(path not in unlinked_paths or not reason.strip() for path, reason in screening.items()):
        print("Review screening notes against the current manual and workflow links.")
        return 1
    coverage = []
    for series in sorted({path.name[0] for path in policies}):
        files = [path for path in policies if path.name.startswith(series)]
        entries = []
        for path in files:
            heading = path.read_text(encoding="utf-8").splitlines()[0]
            entries.append(dict(title=heading.removeprefix("# "),
                                path=path.relative_to(ROOT).as_posix(),
                                workflows=sorted(set(linked.get(path, [])))))
        mapped = sum(bool(entry["workflows"]) for entry in entries)
        for entry in entries:
            if entry["path"] in screening:
                entry["screening"] = screening[entry["path"]]
        coverage.append(dict(series=f"{series}00", saved=len(files),
                             linked=mapped, screened=sum("screening" in entry for entry in entries),
                             remaining=sum(not entry["workflows"] and "screening" not in entry for entry in entries),
                             files=entries))
    report = data / "dcg_workflow_coverage.json"
    expected = json.dumps(coverage, ensure_ascii=False, indent=2) + "\n"
    if args.refresh_coverage:
        report.write_text(expected, encoding="utf-8")
    elif not report.is_file() or report.read_text(encoding="utf-8") != expected:
        print("Coverage changed. Review the new records and run this check with --refresh-coverage.")
        return 1
    print(f"Verified saved sources for {len(workflows)} DCG workflows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
