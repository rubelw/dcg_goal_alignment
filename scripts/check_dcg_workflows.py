"""Identify procedure diagrams that need review after a source file changes."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    workflows = json.loads((ROOT / "docs/_data/dcg_workflows.json").read_text(encoding="utf-8"))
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
    print(f"Verified saved sources for {len(workflows)} DCG workflows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
