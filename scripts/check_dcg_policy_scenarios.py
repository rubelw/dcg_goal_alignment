#!/usr/bin/env python3
"""Replay source-backed scenarios against current or reviewer-entered policy rules."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "analysis/guides/dcg-policy-scenarios.json"
STAGED_CANDIDATES = "analysis/guides/dcg-policy-scenario-candidates.json"
DOCUMENT_CATALOGS = ("dcg-document-checks.json", "dcg-manual-requirements.json")
WORKFLOW_COVERAGE = Path("docs/_data/dcg_workflow_coverage.json")
INLINE_FORM_LINK = re.compile(r"\]\((pdf/[^)]+\.pdf)\)")


def document_catalogs(root):
    return [json.loads((root / "analysis/guides" / name).read_text(encoding="utf-8"))
            for name in DOCUMENT_CATALOGS]


def companion_sources(root):
    return {
        document["authority"].split("#", 1)[0]: document["path"]
        for catalog in document_catalogs(root)
        for document in catalog["documents"].values()
        if document["path"].endswith(".pdf") and document["authority"].startswith("policies/verified/")
    }


def check_form_route(record, form, read):
    """Check which file a reader opens from the saved policy entry."""
    try:
        text = read(record).decode("utf-8")
        pdf_header = read(form)[:5]
    except (OSError, UnicodeError, subprocess.CalledProcessError):
        return "BLOCKED", f"Readable policy entry and saved attachment needed for {form}."
    destinations = [(Path(record).parent / link).as_posix() for link in INLINE_FORM_LINK.findall(text)]
    if destinations != [form] or pdf_header != b"%PDF-":
        return "FAIL", f"Expected one link to the saved PDF {form}. Found {destinations}."
    return "PASS", f"The policy entry opens the intended saved form {form}."


def coverage_gaps(suite, root=ROOT):
    """Explain the next evidence check for every source without a scenario."""
    workflow_rows = {
        entry["path"]: entry
        for series in json.loads((root / WORKFLOW_COVERAGE).read_text(encoding="utf-8"))
        for entry in series["files"]
    }
    checks = json.loads((root / "analysis/guides/dcg-document-checks.json").read_text(encoding="utf-8"))
    companion_forms = companion_sources(root)
    mapped = covered_sources(suite)
    blocked_editions = {
        checks["documents"][check["document"]]["path"]
        for check in checks["checks"]
        if check["id"].endswith("-edition") and check.get("blocked")
    }
    partial = mapped & suite.get("coverage_notes", {}).keys()
    for source in sorted((current_sources(root) - mapped - companion_forms.keys()) | partial):
        path = Path(source)
        row = workflow_rows.get(source, {})
        if not (root / path).is_file():
            kind, detail = "missing source", "Locate the saved governing document."
        elif source in partial:
            kind, detail = "partial scenario coverage", suite["coverage_notes"][source]
        elif source in suite.get("coverage_notes", {}):
            kind, detail = "specific evidence needed", suite["coverage_notes"][source]
        elif source in blocked_editions:
            kind, detail = "edition", "Match the saved handbook to the version approved for use."
        elif path.name == "607-04-r-1.md":
            kind, detail = "table", "Verify the applicable year column and pair each grade with its class-size maximum."
        elif source in suite.get("no_standalone_scenario", ()) and row.get("screening"):
            kind, detail = "no standalone scenario", row["screening"]
        elif row.get("screening") and not row.get("workflows"):
            kind, detail = "screened workflow", row["screening"]
        elif path.suffix.lower() == ".pdf" and "handbook" not in path.name.lower():
            kind, detail = "attachment", "Review the actual form or notice for required fields and its handoff."
        elif row.get("workflows"):
            kind, detail = "workflow available", "Trace an expected outcome to the saved source. Related workflows: " + ", ".join(row["workflows"])
        else:
            kind, detail = "individual review", "Read the operative text and identify a decision, duty, deadline, or exception to test."
        yield source, kind, detail


def covered_sources(suite):
    return {
        topic[key].split("#", 1)[0]
        for topic in suite["topics"].values()
        for key in ("source", "prior_source")
        if key in topic
    }


def current_sources(root):
    sources = set()
    for catalog in document_catalogs(root):
        for document in catalog["documents"].values():
            if document.get("record_index"):
                continue
            sources.add(document["path"])
            if document["authority"].startswith("policies/verified/"):
                sources.add(document["authority"].split("#", 1)[0])
    return sources


def replay_staged(suite, root=ROOT, git_root=None):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(git_root or root), *args], stderr=subprocess.PIPE)

    changed = set(git("diff", "--cached", "--name-only", "--no-renames", "-z").decode().split("\0"))
    affected = {
        topic_id: topic["source"].split("#", 1)[0]
        for topic_id, topic in suite["topics"].items()
        if topic["source"].split("#", 1)[0] in changed
    }
    companions = companion_sources(root)
    for record, form in companions.items():
        if {record, form} & changed:
            status, detail = check_form_route(record, form, lambda path: git("show", f":{path}"))
            yield "form-link", record, status, detail
    mapped = covered_sources(suite)
    partial = mapped & suite.get("coverage_notes", {}).keys()
    pending = (current_sources(root) - mapped - companions.keys()) | partial
    for source in sorted(changed & pending):
        detail = suite.get("coverage_notes", {}).get(
            source, "This current document needs a source-backed scenario before changing it."
        )
        yield "coverage", source, "BLOCKED", detail
    if not affected:
        return
    try:
        submitted = json.loads(git("show", f":{STAGED_CANDIDATES}"))
    except subprocess.CalledProcessError:
        submitted = {}
    for topic_id, source in affected.items():
        try:
            blob = git("rev-parse", "--verify", f":{source}").decode().strip()
        except subprocess.CalledProcessError:
            yield topic_id, "staged-source", "BLOCKED", "The mapped document was removed from the index."
            continue
        entry = submitted.get(topic_id, {})
        if entry.get("blob") != blob:
            yield topic_id, "staged-review", "BLOCKED", (
                f"Stage a rule table in {STAGED_CANDIDATES} for staged blob {blob}."
            )
            continue
        yield from replay(suite, {topic_id: entry["rules"]}, root, staged=True)


def matches(facts, conditions):
    for field, expected in conditions.items():
        if field not in facts:
            raise ValueError(f"Unknown scenario input {field!r}")
        actual = facts[field]
        if isinstance(expected, dict):
            if set(expected) != {"gt"} or type(expected["gt"]) is not int or type(actual) is not int:
                raise ValueError(f"Expected an integer 'gt' comparison for {field!r}")
            if actual <= expected["gt"]:
                return False
        elif type(actual) is not type(expected) or actual != expected:
            return False
    return True


def replay(suite, candidates=None, root=ROOT, *, staged=False):
    topics = suite["topics"]
    selected = topics if candidates is None else candidates
    if not selected or selected.keys() - topics.keys():
        raise ValueError("Supply at least one known topic ID.")
    for topic_id in selected:
        topic = topics[topic_id]
        rules = topic["current_rules"] if candidates is None else candidates[topic_id]
        source = topic["source"].split("#", 1)[0]
        for scenario in topic["scenarios"]:
            if not staged and not (root / source).is_file():
                yield topic_id, scenario["id"], "BLOCKED", f"Saved source missing: {source}"
                continue
            for rule in rules:
                if matches(scenario["facts"], rule["when"]):
                    actual = rule["outcome"]
                    expected = scenario["expected"]
                    if actual == expected:
                        yield topic_id, scenario["id"], "PASS", json.dumps(actual)
                    else:
                        yield topic_id, scenario["id"], "FAIL", (
                            f"expected {json.dumps(expected)}; got {json.dumps(actual)}"
                        )
                    break
            else:
                yield topic_id, scenario["id"], "BLOCKED", "The decision table leaves this situation open."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--candidate", type=Path, help="JSON decision tables transcribed from a clean proposed document.")
    mode.add_argument("--staged", action="store_true", help="Replay rule tables for mapped documents staged in Git.")
    mode.add_argument("--coverage", action="store_true", help="List cataloged source paths with no scenario.")
    mode.add_argument("--forms", action="store_true", help="Check all saved policy-to-form links.")
    parser.add_argument("--git-root", type=Path, default=ROOT, help="Git checkout supplying the index for --staged.")
    args = parser.parse_args()
    if args.git_root != ROOT and not args.staged:
        parser.error("--git-root requires --staged")
    try:
        suite = json.loads(SUITE.read_text(encoding="utf-8"))
        if args.coverage:
            sources = current_sources(ROOT)
            covered = covered_sources(suite)
            companions = companion_sources(ROOT)
            blocked = 0
            screened = 0
            partial = 0
            for source, kind, detail in coverage_gaps(suite):
                if kind == "no standalone scenario":
                    screened += 1
                    status = "SCREENED"
                elif kind == "partial scenario coverage":
                    partial += 1
                    status = "PARTIAL"
                else:
                    blocked += 1
                    status = "BLOCKED"
                print(f"{status} coverage/{source} [{kind}] — {detail}")
            print(f"{len(sources & covered)} behavioral paths mapped · {len(companions)} form-link paths · {screened} screened · {partial} partial · {blocked} blocked")
            return int(bool(blocked or partial))
        candidates = json.loads(args.candidate.read_text(encoding="utf-8")) if args.candidate else None
        if args.forms:
            results = [
                ("form-link", record, *check_form_route(record, form, lambda path: (ROOT / path).read_bytes()))
                for record, form in sorted(companion_sources(ROOT).items())
            ]
        else:
            results = list(replay_staged(suite, git_root=args.git_root) if args.staged else replay(suite, candidates))
    except (AttributeError, KeyError, OSError, TypeError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(2, f"Invalid scenario input: {error}\n")
    if not results:
        print("No scenario topics matched staged documents.")
        return 0
    counts = Counter()
    for topic, scenario, status, result in results:
        counts[status] += 1
        print(f"{status} {topic}/{scenario} — {result}")
    print(" · ".join(f"{counts[status]} {status.lower()}" for status in ("PASS", "FAIL", "BLOCKED")))
    return int(any(status != "PASS" for _, _, status, _ in results))


if __name__ == "__main__":
    raise SystemExit(main())
