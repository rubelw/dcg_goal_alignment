"""Local, rule-based interview for one district goal and one school year."""
import argparse
from datetime import date
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile


# Each step ends at a role handoff. The saved file is the shared working record.
STEPS = (
    ("Board", "Set direction", (
        ("vision", "What should be true for students in 25 years? Include the year.", "By 2051, every child can read well."),
        ("milestone", "What result should we see in three to five years? Include a date and number.", "90% by June 2032."),
        ("community", "What did the community tell you? Give the source and date."),
        ("siac", "What did the School Improvement Advisory Committee suggest? Give the ID and date, or say what is pending."),
        ("goal", "What will this year's goal improve?", "Grade 3 reading."),
        ("measure", "How will we count the result? Say who is counted and give the unit.", "Percent of grade 3 students tested who meet the common reading standard."),
        ("direction", "Which way should the number go?", "higher / lower"),
        ("target", "What number do you propose by year-end? Use the unit you just chose.", "82"),
        ("deadline", "When is the year-end goal due?"),
        ("owner", "Who owns the annual result?", "Superintendent"),
        ("interim_target", "What number do you want at midyear?"),
        ("interim_due", "When will the Board check it?"),
    )),
    ("District administrator", "Check the facts and shape the proposal", (
        ("start_status", "Do you have a sourced starting number?", "known / missing"),
        ("start_owner", "Who will find the missing number?"),
        ("start_due", "When will they bring it back?"),
        ("resolved", "Did the starting number come back?", "found / pending"),
        ("start", "What was the starting number?"),
        ("start_date", "When was the result measured?"),
        ("start_source", "Where can someone check the starting number? Give the report and counts if available."),
        ("received", "When did you receive the missing number?"),
        ("siac_response", "What did staff change because of committee or community input? Explain any suggestion you did not use."),
        ("choices", "What choices and tradeoffs should the Board discuss? Include any city or county role and the source if it matters."),
        ("recommendation", "What do staff ask the Board to do?"),
    )),
    ("Board", "Record the first decision", ()),
    ("Superintendent", "Plan the district work", (
        ("superintendent_work", "What will the superintendent do to support this goal?"),
        ("superintendent_due", "By what date will the superintendent check that work?"),
        ("superintendent_evidence", "What shared evidence will show the work happened?"),
    )),
    ("District administrator", "Plan the staff work", (
        ("administrator_owner", "Which district administrator owns the staff work?"),
        ("administrator_work", "What will this person do to help schools reach the goal?"),
        ("administrator_due", "When will the superintendent check that work?"),
        ("administrator_evidence", "What shared evidence will show the work happened?"),
    )),
    ("Principal", "Plan the school work", (
        ("principal_owner", "Which principal or school owns this work?"),
        ("principal_work", "What will the school do to help reach the same goal?"),
        ("principal_due", "When will the principal check that work?"),
        ("principal_evidence", "What shared evidence will show the work happened?"),
    )),
    ("Teacher", "Check the classroom starting point", (
        ("class_id", "What is the classroom goal ID?"),
        ("class_school_id", "What is the parent school goal ID?"),
        ("class_skill", "What skill will you check?"),
        ("class_start_due", "When is the starting check due?"),
        ("class_owner", "Who owns the check and any makeup?"),
        ("class_as_of_date", "What is the date of this check-in?"),
        ("class_makeup_due", "What is the new check date? Keep the original date in the record."),
        ("class_start_date", "When was the starting check completed?"),
        ("class_start_evidence", "What was the starting count, who was counted and what shared task did you use?"),
        ("class_agreed_date", "When did the teacher and principal agree on the target?"),
        ("class_target", "What target did you agree on? Include the group and deadline."),
        ("class_support", "What help will the principal provide?"),
        ("class_recheck_due", "When will the teacher and principal check again?"),
        ("class_report", "What happened at the recheck? Name any roster change, comparable results and what staff will do next."),
    )),
    ("Superintendent", "Lead the midyear check", (
        ("interim_date", "When did you check progress?"),
        ("interim_status", "Can you compare this result with the target?", "comparable / changed / missing"),
        ("interim_actual", "What number did you get? Use the goal's unit."),
        ("interim_source", "Where can someone check the midyear result? Note any change in how it was counted."),
        ("interim_issue", "What is missing or different about this check?"),
        ("interim_evidence_owner", "Who will check or get this evidence?"),
        ("interim_evidence_due", "When will they report back?"),
        ("support", "Which group still needs help? Use group results safe to share."),
        ("change", "What will staff keep or change based on the result?"),
        ("change_owner", "Who will lead the change?"),
        ("change_due", "When will they report back?"),
    )),
    ("District administrator", "Check year-end results", (
        ("year_date", "When did you check the year-end result?"),
        ("year_status", "Can you compare this result with the target?", "comparable / changed / missing"),
        ("year_actual", "What number did you get? Use the goal's unit."),
        ("year_source", "Where can someone check the year-end result? Note any change in how it was counted."),
        ("year_issue", "What is missing or different about this check?"),
        ("year_evidence_owner", "Who will check or get this evidence?"),
        ("year_evidence_due", "When will they report back?"),
        ("change_result", "What did the follow-up show about the midyear change? Include the actual check date or explain what is still open."),
        ("year_support", "Who still needs help? Use group results safe to share."),
        ("next_proposal", "What should the Board keep or change next year, and why?"),
    )),
    ("Board", "Record the next decision", ()),
    ("Superintendent", "Hand off to the next year", (
        ("next_work", "What work carries into next year?"),
        ("next_owner", "Who owns that work?"),
        ("next_due", "When will the next owner bring it back?"),
        ("next_evidence", "What evidence should they bring?"),
        ("report_owner", "Who will report back to the committee?"),
        ("report_due", "When will they report back?"),
        ("report_back", "What will they tell the committee about its advice and the Board's decision?"),
    )),
)

DECISION = (
    ("status", "Is this a proposal, a deferral without a recorded vote, or a confirmed action?", "proposed / deferred / confirmed"),
    ("date", "What is the meeting date?"),
    ("source", "Where can someone check the official decision? Give the minutes, date and item."),
    ("motion", "What exact motion was recorded?"),
    ("vote", "What vote was recorded? Include the tally and individual votes if recorded."),
    ("result", "What direction came out of the meeting?"),
)

NUMBERS = {"target", "interim_target", "start", "interim_actual", "year_actual"}
COMPARISONS = {
    "interim_due": ("deadline", "<"), "start_date": ("interim_due", "<"),
    "received": ("start_date", ">="), "first_date": ("received", ">="),
    "superintendent_due": ("first_date", ">="), "administrator_due": ("first_date", ">="),
    "principal_due": ("first_date", ">="), "interim_date": ("first_date", ">="),
    "change_due": ("interim_date", ">="), "year_date": ("interim_date", ">"),
    "last_date": ("year_date", ">="), "next_due": ("last_date", ">"),
    "interim_evidence_due": ("interim_date", ">="),
    "year_evidence_due": ("year_date", ">="),
    "report_due": ("last_date", ">="),
    "class_makeup_due": ("class_as_of_date", ">="),
    "class_agreed_date": ("class_start_date", ">="),
    "class_recheck_due": ("class_agreed_date", ">"),
}


def questions(index, answers, mode):
    stage = STEPS[index][1]
    if stage in {"Record the first decision", "Record the next decision"}:
        prefix = "first_" if index == 2 else "last_"
        for key, prompt, *example in DECISION:
            status = answers.get(prefix + "status")
            if key in {"source", "motion", "vote"} and status != "confirmed":
                continue
            if key == "source" and mode == "practice":
                prompt = "Give this fictional meeting record an item or reference."
            yield prefix + key, prompt, example
        return

    for key, prompt, *example in STEPS[index][2]:
        if key == "class_makeup_due" and answers.get("class_as_of_date", "") <= answers.get("class_start_due", ""):
            continue
        missing = answers.get("start_status") == "missing"
        if key in {"start_owner", "start_due", "resolved"} and not missing:
            continue
        if key in {"start", "start_date", "start_source", "received"}:
            if missing and answers.get("resolved") != "found":
                continue
            if key == "received" and not missing:
                continue
        prefix, _, field = key.partition("_")
        if prefix in {"interim", "year"}:
            status = answers.get(prefix + "_status")
            if status is None and prefix + "_actual" in answers:
                if field == "status":
                    continue
                status = "comparable"
            if field in {"actual", "source"} and status == "missing":
                continue
            if field in {"issue", "evidence_owner", "evidence_due"} and status not in {"changed", "missing"}:
                continue
        yield key, prompt, example


def check_answer(key, value, answers, example):
    if not value:
        raise ValueError("Enter an answer, or use /save to stop.")
    if key in {"direction", "start_status", "resolved", "first_status", "last_status", "interim_status", "year_status"}:
        if value not in example[0].split(" / "):
            raise ValueError("Choose " + example[0] + ".")
    if key in NUMBERS:
        try:
            valid = Decimal(value).is_finite()
        except InvalidOperation:
            valid = False
        if not valid:
            raise ValueError("Enter a number such as 82. Put the unit in the measure.")
    if key.endswith(("_date", "_due")) or key == "deadline" or key == "received":
        parsed = date.fromisoformat(value)
        if parsed.isoformat() != value:
            raise ValueError("Use YYYY-MM-DD, for example 2027-09-15.")
        if key in COMPARISONS:
            other, op = COMPARISONS[key]
            if other in answers:
                prior = date.fromisoformat(answers[other])
                valid = {"<": parsed < prior, ">": parsed > prior, ">=": parsed >= prior}
                if not valid[op]:
                    raise ValueError(f"Check the date against {other.replace('_', ' ')} ({prior}).")


def active_steps(state):
    return [(i, role, stage) for i, (role, stage, _) in enumerate(STEPS)
            if role != "Teacher" or state.get("classroom")]


def classroom_status(a):
    if "class_target" in a:
        return "Class target agreed on"
    if "class_start_evidence" in a:
        return "Ready to agree"
    if a.get("class_as_of_date", "") > a.get("class_start_due", "") and a.get("class_start_due"):
        return "Starting check overdue"
    return "Pending starting check"


def next_step(state):
    answers = state["answers"]
    for index, role, stage in active_steps(state):
        if any(key not in answers for key, _, _ in questions(index, answers, state["mode"])):
            return index, role, stage
    return None


def write_atomic(path, content):
    with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as pending:
        temp = Path(pending.name)
        try:
            pending.write(content)
            pending.close()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def packet(state):
    a = state["answers"]

    def get(key):
        return a.get(key, "Pending")

    def review(prefix, target):
        actual = prefix + "_actual"
        if a.get(prefix + "_status") in {"missing", "changed"}:
            return "Cannot judge the target. " + evidence_task(prefix)
        if actual not in a or target not in a:
            return "Pending"
        if prefix + "_status" not in a:
            return "Earlier record. Check that this result can be compared before judging the target."
        result, threshold = Decimal(a[actual]), Decimal(a[target])
        met = result <= threshold if a.get("direction") == "lower" else result >= threshold
        return "Target met" if met else "Target missed"

    def evidence_task(prefix):
        return (f"{get(prefix + '_issue')} Owner: {get(prefix + '_evidence_owner')}. "
                f"Due: {get(prefix + '_evidence_due')}.")

    open_checks = "\n".join(
        f"- {label} evidence to check: {evidence_task(prefix)}"
        for prefix, label in (("interim", "Midyear"), ("year", "Year-end"))
        if a.get(prefix + "_status") in {"changed", "missing"}
    )

    if open_checks:
        open_checks += "\n"

    def decision(prefix):
        status = get(prefix + "status")
        status_label = {
            "confirmed": ("Fictional recorded action" if state["mode"] == "practice"
                          else "Recorded action, attested by user"),
            "proposed": "Proposal", "deferred": "Deferred",
        }.get(status, "Pending")
        lines = [f"- Status: {status_label}.", f"- Meeting: {get(prefix + 'date')}.",
                 f"- Direction: {get(prefix + 'result')}"]
        if status == "confirmed":
            lines.extend(f"- {label}: {get(prefix + key)}" for key, label in (
                ("source", "Record"), ("motion", "Exact motion"), ("vote", "Recorded vote")))
        return "\n".join(lines)

    starting = f"{get('start')} on {get('start_date')}. Source: {get('start_source')}"
    if a.get("start_status") == "missing":
        history = f"Initially missing. Assigned to {get('start_owner')} by {get('start_due')}."
        starting = f"{history} Received {get('received')}. {starting}" if "start" in a else history
    handoff = next_step(state)
    assignments = "\n".join(
        f"- {label} ({owner}): {get(key + '_work')} Due {get(key + '_due')}. Evidence: {get(key + '_evidence')}"
        for key, label, owner in (
            ("superintendent", "Superintendent", get("owner")),
            ("administrator", "District administrator", get("administrator_owner")),
            ("principal", "Principal", get("principal_owner")),
        )
    )
    banner = ("**Fictional practice. All results, dialogue, motions and votes are examples.**"
              if state["mode"] == "practice" else
              "**Working draft. Check user-entered sources and meeting records before relying on them.**")
    destination = f"{handoff[1]} — {handoff[2]}" if handoff else get("next_owner")
    completed = [step for step in active_steps(state) if handoff is None or step[0] < handoff[0]]
    handoff_log = "\n".join(f"{number}. {role} — {stage}."
                            for number, (_, role, stage) in enumerate(completed, start=1)) or "No steps complete yet."
    classroom = ""
    if state.get("classroom"):
        classroom = f"""
### Classroom handoff

- IDs: {state['goal_id']} → {get('class_school_id')} → {get('class_id')}
- Skill: {get('class_skill')}. Status: **{classroom_status(a)}**.
- Starting check: {get('class_start_due')}. Owner: {get('class_owner')}. Makeup: {get('class_makeup_due')}. Last checked: {get('class_as_of_date')}.
- Starting evidence: {get('class_start_evidence')} · {get('class_start_date')}.
- Target: {get('class_target')} · agreed {get('class_agreed_date')}. Support: {get('class_support')}.
- Next check: {get('class_recheck_due')}. Group result and response: {get('class_report')}.
"""
    work_status = "Planning only. Validate Board direction before acting."
    if a.get("first_status") == "confirmed":
        work_status = "Check these assignments against the recorded direction."

    title = get("goal").rstrip(".") if "goal" in a else "School district goal"
    return f"""# {title}

**Annual goal and progress packet**

**Goal ID** · {state['goal_id']}

{banner}

## At a glance

- **What we want to improve:** {get('goal')}
- **Who leads:** {get('owner')}
- **How we will know:** {get('measure')}
- **Year-end result:** {get('year_actual')} against {get('target')}. {review('year', 'target')}
- **What comes next:** {get('next_work')} Owner: {get('next_owner')}. Due: {get('next_due')}.

## Goal card

- Proposed 25-year direction: {get('vision')}
- Proposed intermediate milestone: {get('milestone')}
- Annual goal: {get('goal')}
- Measure: {get('measure')} Desired direction: {get('direction')}.
- Starting number: {starting}
- Annual target: {get('target')} by {get('deadline')}. Owner: {get('owner')}.
- Midyear target: {get('interim_target')} on {get('interim_due')}.

## Decision sheet

- Community input: {get('community')}
- Committee input: {get('siac')}
- What changed in the proposal: {get('siac_response')}
- Choices and tradeoffs: {get('choices')}
- Staff recommendation: {get('recommendation')}
- Year-end proposal: {get('next_proposal')}

## Meeting script

- President: “We are here to consider goal {state['goal_id']}. What result do we want? What does the evidence show?”
- Superintendent: “I will explain the staff recommendation, the choices, and the next report date.”
- President: “What did we hear from the community? What changed in the plan?”
- President, for a posted action item: “Is there a motion? Is there a second, if required? We will discuss the motion and vote. I will state the result and who will report back.”
- For posted action, use the district meeting process. The secretary records the exact motion and vote from the meeting.

## Staff assignments

{work_status}

{assignments}
{classroom}
## Progress scorecard

- Midyear on {get('interim_date')}: {get('interim_actual')} against {get('interim_target')}. {review('interim', 'interim_target')}. Evidence: {get('interim_source')}
- Help still needed: {get('support')}
- Staff response: {get('change')}
- Year-end on {get('year_date')}: {get('year_actual')} against {get('target')}. {review('year', 'target')}. Evidence: {get('year_source')}
- Follow-up evidence: {get('change_result')}
- Help still needed at year-end: {get('year_support')}
- Use group results in the Board scorecard. Use the district's approved records process for individual evaluations.

## Draft minutes record

### First meeting
{decision('first_')}

### Year-end meeting
{decision('last_')}

## Action tracker

- Starting measure: {starting}
{open_checks}- Midyear change: {get('change')} Owner: {get('change_owner')}. Due: {get('change_due')}. Follow-up: {get('change_result')}
- Next cycle: {get('next_work')} Owner: {get('next_owner')}. Due: {get('next_due')}. Evidence: {get('next_evidence')}
- Committee report-back: {get('report_owner')} by {get('report_due')}. {get('report_back')}

## Handoff record

**Next handoff:** {destination}

{handoff_log}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="JSON file to start or resume")
    parser.add_argument("--classroom", action="store_true", help="include a teacher handoff in a new record")
    parser.add_argument("--export", type=Path, help="write a Markdown packet and exit")
    args = parser.parse_args()
    path = args.record
    try:
        if args.export and (args.export.suffix != ".md" or args.export.resolve() == path.resolve()):
            raise ValueError("Choose a separate .md file for the packet.")
        if path.exists():
            state = json.loads(path.read_text(encoding="utf-8"))
            if state.get("version") != 1:
                raise ValueError("This file is not a version 1 goal record.")
        else:
            if args.export:
                raise ValueError("Start the record before exporting.")
            mode = input("Is this practice or live? [practice / live] ").strip()
            if mode not in {"practice", "live"}:
                raise ValueError("Choose practice or live.")
            goal_id = input("Give the goal a short ID, such as READ-01. ").strip()
            if not re.fullmatch(r"[A-Za-z0-9-]{1,40}", goal_id):
                raise ValueError("Use 1–40 letters, digits, or dashes for the goal ID.")
            state = {"version": 1, "mode": mode, "goal_id": goal_id, "answers": {}}
            if args.classroom:
                state["classroom"] = True
            write_atomic(path, json.dumps(state, indent=2) + "\n")
        if args.export:
            write_atomic(args.export, packet(state))
            print(f"Packet saved to {args.export}")
            return
        print("Use public or group results only. Keep student names and private staff details out.")
        print("Each answer is saved. Type /save to stop and share the record.")
        step = next_step(state)
        if step is None:
            print("Cycle complete. Export the packet with --export.")
            return
        index, role, stage = step
        print(f"{state['goal_id']} · {stage}")
        if input(f"Who is taking this step? Enter {role} to continue. ").strip().casefold() != role.casefold():
            print(f"Saved for {role}.")
            return
        if index == 2 and "start" not in state["answers"]:
            print("The starting number is still missing. Consider deferring the goal until staff bring it back.")
        if stage in {"Record the first decision", "Record the next decision"}:
            print("Choose confirmed only after checking the official meeting record, or the fictional record in practice mode.")
        answers = state["answers"]
        for key, question, example in questions(index, answers, state["mode"]):
            if key in answers:
                continue
            while True:
                value = input(f"{question}{' [' + example[0] + ']' if example else ''} ").strip()
                if value == "/save":
                    return
                try:
                    check_answer(key, value, answers, example)
                except ValueError as error:
                    print(f"Try again. {error}")
                    continue
                answers[key] = value
                write_atomic(path, json.dumps(state, indent=2, ensure_ascii=False) + "\n")
                break
        following = next_step(state)
        if following:
            print(f"Step complete. Next: {following[1]} — {following[2]}.")
        else:
            print("Cycle complete. Export the packet with --export.")
    except (EOFError, KeyboardInterrupt):
        print("\nStopped. Any saved answers can be resumed.")
    except (OSError, ValueError, KeyError, AttributeError, TypeError) as error:
        parser.exit(1, f"Could not continue. {error}\n")


if __name__ == "__main__":
    main()
