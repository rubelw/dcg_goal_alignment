"""Replay fictional evidence variants for every saved DCG workflow step."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/_data"
WORKFLOWS = DATA / "dcg_workflows.json"
RESULTS = DATA / "dcg_process_tabletop.json"


def assess(records):
    """A known missed step fails. Unclear evidence keeps the case open."""
    if "skipped" in records:
        return "fail"
    if "missing" in records:
        return "open"
    return "pass"


def replay(workflows):
    categories = defaultdict(Counter)
    results = {}
    reviewed_steps = {}
    for workflow in workflows:
        identifier = workflow["id"]
        if identifier in results or not workflow["steps"] or not workflow["sources"]:
            raise ValueError(f"Duplicate or incomplete workflow: {identifier}")
        for source in workflow["sources"]:
            path = ROOT / source["path"]
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != source["sha256"]:
                raise ValueError(f"Saved source requires review: {identifier} · {source['path']}")

        steps = workflow["steps"]
        if any(not step["role"].strip() or not step["text"].strip() for step in steps):
            raise ValueError(f"Missing role or instruction: {identifier}")
        complete = ["documented"] * len(steps)
        outcomes = Counter([assess(complete)])
        for index in range(len(steps)):
            for status in ("skipped", "missing"):
                case = complete.copy()
                case[index] = status
                outcomes[assess(case)] += 1
        expected = {"pass": 1, "fail": len(steps), "open": len(steps)}
        if outcomes != expected:
            raise ValueError(f"Unexpected fictional replay result: {identifier}")
        results[identifier] = len(steps)
        reviewed_steps[identifier] = steps
        categories[workflow["category"]].update(steps=len(steps), workflows=1, **outcomes)

    total = sum(categories.values(), Counter())
    return {
        "workflow_sha256": hashlib.sha256(WORKFLOWS.read_bytes()).hexdigest(),
        "total": dict(total),
        "categories": {name: dict(counts) for name, counts in sorted(categories.items())},
        "steps_by_workflow": results,
        "reviewed_steps": reviewed_steps,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the saved replay against the current catalog.")
    args = parser.parse_args()
    result = replay(json.loads(WORKFLOWS.read_text(encoding="utf-8")))
    expected = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not RESULTS.is_file() or RESULTS.read_text(encoding="utf-8") != expected:
            parser.exit(1, "The saved tabletop differs from the current catalog. Review the changes and replay.\n")
        print(f"Verified tabletop coverage for {result['total']['workflows']} workflows.")
    else:
        print(expected, end="")


if __name__ == "__main__":
    main()
