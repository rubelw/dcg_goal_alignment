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
ILLUSTRATIVE_HOURLY_RATE = 50
STEP_ROLES = {
    "Board": ["School Board"],
    "Board and secretary": ["School Board", "Board secretary"],
    "Board and superintendent": ["School Board", "Superintendent"],
    "Principal": ["Building principal"],
    "Principal or lead administrator": ["Building principal", "Lead administrator"],
    "Superintendent and Board": ["Superintendent", "School Board"],
    "Parent or guardian": ["Student or family"],
    "Parent or eligible student": ["Student or family"],
    "Student and family": ["Student or family"],
    "Student, family, or staff": ["Student or family", "Employee"],
    "Student, family, and coach": ["Student or family", "Coach"],
    "School and family": ["School staff", "Student or family"],
    "School, student, and family": ["School staff", "Student or family"],
    "Classroom and office staff": ["Classroom staff", "School office staff"],
    "Building principal and transportation director": ["Building principal", "Transportation director"],
    "Superintendent and principal": ["Superintendent", "Building principal"],
    "Business Office and superintendent": ["Business Office", "Superintendent"],
    "Teacher and principal": ["Teacher", "Building principal"],
    "Volunteer and administration office": ["Volunteer", "District office"],
    "School staff and volunteer": ["School staff", "Volunteer"],
    "Review panel and principal": ["Review panel", "Building principal"],
    "Student and Board": ["Student or family", "School Board"],
    "Investigator and administrator": ["Investigator", "Administrator"],
    "School Board and superintendent": ["School Board", "Superintendent"],
    "School": ["School staff"],
    "District": ["District staff"],
    "School district staff": ["District staff"],
}
PREFERRED_ROLE_LABELS = {
    "activities director": "Activities director",
    "substitute coordinator": "Substitute coordinator",
}


def role_key(role):
    return " ".join(role.split()).casefold()


def task_roles(role):
    return STEP_ROLES.get(role, [role])


def standardize_register_roles(entries):
    """Keep a single filter label per role, including new capitalization variants."""
    labels = PREFERRED_ROLE_LABELS.copy()
    action_roles = {}
    for entry in entries:
        for role in entry["roles"]:
            labels.setdefault(role_key(role), " ".join(role.split()))
        action = entry.get("task", entry.get("next"))
        if action:
            key = re.sub(r"[^\w]+", " ", action.casefold()).strip()
            owners = {role_key(role) for role in entry["roles"]}
            seen = action_roles.setdefault(key, set())
            if seen & owners:
                raise ValueError(f"Duplicate register action for the same role: {action}")
            seen.update(owners)
    for entry in entries:
        entry["roles"] = list(dict.fromkeys(labels[role_key(role)] for role in entry["roles"]))
        for field in ("owner", "role"):
            if field in entry:
                entry[field] = labels.get(role_key(entry[field]), entry[field])


def build_duties():
    duties = []
    workflows = json.loads((DATA / "dcg_workflows.json").read_text(encoding="utf-8"))
    for workflow in workflows:
        stale = any(
            not (ROOT / source["path"]).is_file()
            or hashlib.sha256((ROOT / source["path"]).read_bytes()).hexdigest() != source["sha256"]
            for source in workflow["sources"]
        )
        for step in workflow["steps"]:
            duties.append(dict(
                workflow=workflow["id"], title=workflow["title"], category=workflow["category"],
                role=step["role"], roles=task_roles(step["role"]), task=step["text"], stale=stale,
            ))
    return duties


def build_gap_tasks(review_ids):
    gaps = json.loads((DATA / "dcg_workflow_gaps.json").read_text(encoding="utf-8"))["items"]
    tasks = {}
    for gap in gaps:
        id = gap["id"]
        if id in tasks:
            raise ValueError(f"Duplicate gap task: {id}")
        owner = gap.get("owner")
        related = gap.get("related_rollouts", [])
        if set(related) - review_ids:
            raise ValueError(f"Unknown rollout linked from gap: {id}")
        task = dict(gap, owner=owner or "Owner to propose", related_rollouts=related)
        task["roles"] = task_roles(task["owner"])
        basis = hashlib.sha256(
            json.dumps([gap["evidence"], gap["next"], owner], ensure_ascii=False).encode()
        ).hexdigest()
        if owner and gap.get("cost_basis") == basis:
            low, high = gap["hours"]
            if type(low) is not int or type(high) is not int or not 0 <= low <= high or not gap["assumption"].strip():
                raise ValueError(f"Invalid gap estimate: {id}")
            task["cost"] = dict(hours=[low, high], assumption=gap["assumption"],
                                dollars=[low * ILLUSTRATIVE_HOURLY_RATE, high * ILLUSTRATIVE_HOURLY_RATE])
        else:
            task["cost"] = None
        tasks[id] = task
    return sorted(tasks.values(), key=lambda task: task["priority"])


def cost_basis(review):
    """Invalidate estimates when the checked drafts or implementation plan change."""
    fields = ("reviewed_drafts", "tasks", "training", "implementation", "calendar_window",
              "calendar_feasibility", "evaluation", "effective_date")
    basis = {field: review.get(field) for field in fields}
    basis["tasks"] = [
        {field: task[field] for field in ("id", "department", "owner", "task", "when")}
        for task in review.get("tasks", [])
    ]
    return hashlib.sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()


def build_cost(review, estimate):
    if not estimate:
        return {"status": "Cost review open"}
    if review["stale"] or estimate["basis"] != cost_basis(review):
        return {"status": "Cost estimate needs recheck"}
    tasks = estimate["tasks"]
    if set(tasks) != {task["id"] for task in review["tasks"]}:
        raise ValueError(f"Cost estimate must cover each rollout task: {review['id']}")
    for task in tasks.values():
        low, high = task["hours"]
        if type(low) is not int or type(high) is not int or not 0 <= low <= high or not task["assumption"].strip():
            raise ValueError(f"Invalid staff hour range or assumption: {review['id']}")
    low, high = (sum(task["hours"][end] for task in tasks.values()) for end in (0, 1))
    amounts = {}
    for kind in ("direct", "recurring"):
        amount = estimate.get(f"{kind}_amount")
        if amount:
            minimum, maximum = amount["dollars"]
            if (type(minimum) is not int or type(maximum) is not int or minimum > maximum
                    or not amount["period"].strip() or not (ROOT / amount["source"]).is_file()):
                raise ValueError(f"Invalid documented {kind} cost: {review['id']}")
            amounts[kind] = amount
    return dict(
        status="Illustrative planning estimate",
        staff_hours=[low, high], hourly_rate=ILLUSTRATIVE_HOURLY_RATE,
        labor_dollars=[low * ILLUSTRATIVE_HOURLY_RATE, high * ILLUSTRATIVE_HOURLY_RATE],
        tasks=tasks, direct=estimate["direct"], recurring=estimate["recurring"], amounts=amounts,
    )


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
                              roles=task_roles(task["owner"]),
                              cost=review["cost"].get("tasks", {}).get(task["id"]),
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
    costs = json.loads((DATA / "dcg_policy_rollout_costs.json").read_text(encoding="utf-8"))
    if set(costs) - {review["id"] for review in reviews}:
        raise ValueError("A policy cost estimate has no matching impact review.")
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
        review["cost"] = build_cost(review, costs.get(review["id"]))
        set_decision_labels(review)
    tasks = rollout_tasks(reviews)
    duties = build_duties()
    gaps = build_gap_tasks({review["id"] for review in reviews})
    # An unreviewed draft gets intake work only, until a review identifies supported rollout tasks.
    reviewed_rollouts = {review["id"] for review in reviews if review.get("tasks")}
    draft_reviews = [
        dict(draft, roles=["Case-study maintainer"])
        for draft in drafts.values()
        if draft.get("review") not in reviewed_rollouts
    ]
    entries = [*tasks, *duties, *gaps, *draft_reviews]
    standardize_register_roles(entries)
    rollout_by_id = {task["id"]: task for task in tasks}
    for gap in gaps:
        shared_id = gap.get("same_work_as")
        if shared_id:
            shared = rollout_by_id.get(shared_id)
            if not shared or shared["review"] not in gap["related_rollouts"] or shared["roles"] != gap["roles"]:
                raise ValueError(f"Shared gap task needs a matching rollout task and owner: {gap['id']}")
    roles = sorted({role for task in entries for role in task["roles"]}, key=str.casefold)
    return dict(reviews=reviews, drafts=list(drafts.values()), tasks=tasks, duties=duties,
                gap_tasks=gaps, draft_reviews=draft_reviews, roles=roles,
                illustrative_hourly_rate=ILLUSTRATIVE_HOURLY_RATE)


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
