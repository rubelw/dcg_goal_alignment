"""Build the public review queue from the saved Simbli draft indexes."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/_data"
PACKETS = ROOT / "sources/dcg/board_meetings/public_packets"
DRAFT = re.compile(r"^\|\s*(\w+)\s*\|\s*\[\[DRAFT\s*-\s*([^\]]+)\]\s*(.+?)\]\(https?://[^)]+\)\s*\|")
HEADING = re.compile(r"^#{2,}\s+(\d+)\.")
AGENDA_ITEM = re.compile(r"^-\s+([a-z])\.\s+(.+)", re.IGNORECASE)
OUTCOME_LABELS = {
    "first_reading": "First reading approved. Final adoption unverified.",
    "waiver_and_adoption": "Second reading waived and policy adopted.",
    "final_adoption": "Final adoption approved.",
    "deferred": "Board deferred action.",
    "rejected": "Board declined adoption.",
}
ADOPTION_OUTCOMES = {"waiver_and_adoption", "final_adoption"}


def set_decision_labels(review):
    decision = review.get("decision")
    outcome = review.get("outcome")
    effective = review.get("effective_date")
    if bool(decision) != bool(outcome) or (outcome and outcome not in OUTCOME_LABELS):
        raise ValueError(f"Board decision and a recognized outcome are required together: {review['id']}")
    if decision and not (ROOT / decision).is_file():
        raise ValueError(f"Missing Board decision citation: {decision}")
    adopted = outcome in ADOPTION_OUTCOMES
    if effective and not adopted:
        raise ValueError(f"Effective date needs a verified adoption decision: {review['id']}")
    review["outcome_label"] = OUTCOME_LABELS.get(outcome, "Board action unverified.")
    if adopted:
        review["effective_date_label"] = (
            f"Effective {date.fromisoformat(effective).isoformat()}" if effective else "Effective date unverified"
        )
    elif not outcome:
        review["effective_date_label"] = "Effective date unverified"


def rollout_tasks(reviews):
    tasks = []
    ids = set()
    for review in reviews:
        outcome = review.get("outcome")
        status = "Proposed · adoption unverified"
        if outcome == "deferred":
            status = "On hold · Board deferred action"
        elif outcome == "rejected":
            status = "Closed · Board declined adoption"
        elif review["stale"]:
            status = "Needs review · draft changed or missing"
        elif outcome == "first_reading":
            status = "Proposed · first reading only"
        elif outcome in ADOPTION_OUTCOMES:
            status = "Active · adoption verified"

        for task in review.get("tasks", []):
            task_id = f"{review['id']}-{task['id']}"
            if task_id in ids or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", task_id):
                raise ValueError(f"Invalid or duplicate rollout task ID: {task_id}")
            ids.add(task_id)
            for field in ("department", "owner", "task", "when", "evidence"):
                if not task.get(field, "").strip():
                    raise ValueError(f"Rollout task needs {field}: {task_id}")
            completion = task.get("completion")
            if completion and not (ROOT / completion).is_file():
                raise ValueError(f"Missing rollout completion evidence: {task_id}")
            tasks.append(dict(task, id=task_id, review=review["id"], policy=review["title"],
                              status="Complete · public evidence linked" if completion and status.startswith("Active") else status,
                              decision=review.get("decision"), effective_date_label=review.get("effective_date_label")))
    return tasks


def agenda_items(path):
    section = ""
    items = {}
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else ():
        heading = HEADING.match(line)
        item = AGENDA_ITEM.match(line)
        if heading:
            section = heading[1]
        elif item and section:
            items[section + item[1].lower()] = item[2]
    return items


def build():
    reviews = json.loads((DATA / "dcg_policy_impact_reviews.json").read_text(encoding="utf-8"))
    drafts = {}
    for index in sorted(PACKETS.rglob("Simbli-*-attachment-index.md")):
        meeting = index.name.split("-")[1]
        agenda = agenda_items(index.with_name(f"Simbli-{meeting}-agenda.md"))
        for line in index.read_text(encoding="utf-8").splitlines():
            match = DRAFT.match(line)
            if match is None:
                continue
            item, reading, title = (part.strip() for part in match.groups())
            key = f"{meeting}:{item}:{title.split(':', 1)[0]}"
            motion = agenda.get(item.lower(), "").lower()
            stage = (
                "First reading with proposed waiver and adoption"
                if "waiv" in motion and "adopt" in motion
                else "Proposed immediate adoption"
                if "adopt" in motion and "immediat" in motion
                else reading.replace("1st", "First").replace("2nd", "Second").capitalize()
            )
            saved = re.search(r"\[Saved PDF\]\(([^)]+)\)", line)
            path = index.parent / unquote(saved[1]) if saved else None
            if key in drafts:
                raise ValueError(f"Duplicate policy item: {key}")
            drafts[key] = dict(
                meeting=meeting, date=index.relative_to(PACKETS).parts[0], item=item,
                title=title, stage=stage, index=index.relative_to(ROOT).as_posix(),
                pdf=path.relative_to(ROOT).as_posix() if path and path.is_file() else "",
                sha256=hashlib.sha256(path.read_bytes()).hexdigest() if path and path.is_file() else "",
            )
    for review in reviews:
        source = ROOT / review["source"]
        if not source.is_file():
            raise ValueError(f"Missing impact review source: {review['source']}")
        for key in review["drafts"]:
            if key not in drafts or "review" in drafts[key]:
                raise ValueError(f"Missing or multiply reviewed policy item: {key}")
            drafts[key]["review"] = review["id"]
            drafts[key]["review_stale"] = review["reviewed_drafts"].get(key) != drafts[key]["sha256"] or not drafts[key]["sha256"]
        review["stale"] = any(drafts[key]["review_stale"] for key in review["drafts"])
        set_decision_labels(review)
    return dict(reviews=reviews, drafts=list(drafts.values()), tasks=rollout_tasks(reviews))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = DATA / "dcg_policy_impacts.json"
    expected = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != expected:
            print("Policy impact queue changed. Run python3 scripts/build_dcg_policy_impacts.py.")
            return 1
    else:
        target.write_text(expected, encoding="utf-8")
    print("Policy impact queue matches the saved packet indexes and review data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
