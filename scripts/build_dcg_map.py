#!/usr/bin/env python3
"""Build the linked DCG case map from public and fictional case records."""
import argparse
import html
import json
from pathlib import Path
import re
import subprocess
import textwrap
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/dcg-map"
CURRENT = Path("dcg-current")
AGENDA_HISTORY = CURRENT / "agenda-history"
JULY = AGENDA_HISTORY / "2026-july"
DEC = CURRENT / "upcoming-agendas/2026-december"
DEC_REVIEW = AGENDA_HISTORY / "2026-december/2026-12-14-record-check.md"
DEC_RECONCILIATION = "december-16-reconciliation"
GUIDES = Path("analysis/guides/2027-28-start")
TRACKER = CURRENT / "open-follow-ups.md"
WORKFLOW = Path("annual-cycle/workflow-register.md")
GOALS = CURRENT / "goals-and-progress.md"
READING = GUIDES / "one-goal-tutorial.md"
ANNUAL = JULY / "fictional-objectives-through-2036.md"
FINANCE = JULY / "fictional-finance-handoffs-2032-36.md"
WALK = JULY / "june-to-july-solo-walkthrough.md"
REPO = "https://github.com/rubelw/dcg_goal_alignment/blob/main/"


def read(path):
    return (ROOT / path).read_text()


def plain(text):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).replace("**", "").replace(r"\$", "$").strip()


def slug(text):
    return re.sub(r"[^\w\s-]", "", text.lower()).replace(" ", "-")


def rows(text):
    for line in text.splitlines():
        if line.startswith("|") and line.endswith("|"):
            yield [part.strip() for part in line[1:-1].split("|")]


def headings(path, level):
    return re.findall(r"^" + "#" * level + r" (.+)$", read(path), re.M)


def source(path, anchor=""):
    if not (ROOT / path).is_file():
        raise ValueError(f"Missing source: {path}")
    if anchor and path.suffix == ".md":
        if anchor not in {slug(line) for line in re.findall(r"^#+ (.+)$", read(path), re.M)}:
            raise ValueError(f"Missing section: {path}#{anchor}")
    return REPO + quote(str(path), safe="/") + (f"#{anchor}" if anchor else "")


class Case:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def node(self, id, label, lane, kind, path, anchor="", *, status="", year="", detail="", url=None):
        if id in self.nodes:
            raise ValueError(f"Duplicate node: {id}")
        record_url = source(path, anchor)
        self.nodes[id] = dict(id=id, label=label, lane=lane, kind=kind, status=status, year=year,
                              detail=detail, url=url or record_url, record=record_url)

    def edge(self, start, label, end):
        for id in (start, end):
            if id not in self.nodes:
                raise ValueError(f"Missing endpoint: {id}")
        self.edges.append(dict(start=start, end=end, label=label))


def add_roles(case):
    staff = GUIDES / "district-staff-roles.md"
    community = Path("roles/community.md")
    roles = {
        "board": ("School Board", Path("roles/school-board.md")),
        "president": ("Board president", GUIDES / "board-secretary.md"),
        "secretary": ("Board secretary", GUIDES / "board-secretary.md"),
        "superintendent": ("Superintendent", Path("roles/superintendent.md")),
        "administrator": ("District administrators", staff),
        "teaching": ("Teaching and Learning", staff),
        "data": ("Data lead", staff),
        "services": ("Student Services", staff),
        "hr": ("Human Resources", staff),
        "communications": ("Communications", staff),
        "operations": ("Operations", staff),
        "finance": ("Business Office", staff),
        "career": ("Career education lead", staff),
        "counseling": ("Counseling and scheduling", staff),
        "technology": ("Technology lead", staff),
        "elementary": ("Elementary principals", Path("roles/principals.md")),
        "middle": ("Middle school principal", Path("roles/principals.md")),
        "high": ("High school principal", Path("roles/principals.md")),
        "teachers": ("Teachers and teacher teams", Path("roles/teachers.md")),
        "solo": ("Teacher who teaches a course alone", Path("analysis/examples/districtwide-goal-alignment/high-school-singleton-goals.md")),
        "support": ("Intervention and support staff", Path("roles/district-staff.md")),
        "evaluator": ("Designated evaluator", Path("analysis/guides/integrating-with-current-evaluation.md")),
        "students": ("Students", community),
        "families": ("Families", community),
        "school-staff": ("Teachers and other school staff", staff),
        "community": ("Community members", community),
        "siac": ("School Improvement Advisory Committee", Path("analysis/examples/board-calendar/siac-example.md")),
        "siac-liaison": ("SIAC liaison (example)", Path("analysis/examples/board-calendar/siac-example.md")),
    }
    partners = Path("analysis/workflow/04_cross_organization_alignment/README.md")
    for id, name in (("grimes", "City of Grimes"), ("dallas-center", "City of Dallas Center"),
                     ("county", "Dallas County")):
        roles[id] = (name, partners)
    for id, (label, path) in roles.items():
        case.node(id, label, "roles", "Role", path)
    for child in ("teaching", "data", "services", "hr", "communications", "operations", "finance",
                  "career", "counseling", "technology"):
        case.edge("administrator", "coordinates", child)
    for child in ("elementary", "middle", "high"):
        case.edge("superintendent", "assigns work and support", child)
        case.edge(child, "sets school goals and supports", "teachers")
        case.edge("teachers", "shares group classroom results with", child)
        case.edge(child, "shares group school results with", "superintendent")
    for principal in ("elementary", "middle", "high"):
        case.edge(principal, "provides group counts and missing-score information to", "data")
    case.edge("services", "provides attendance and support counts to", "data")
    case.edge("data", "coordinates definitions and reporting dates with", "administrator")
    case.edge("data", "provides checked starting numbers and progress summaries to", "teaching")
    case.edge("data", "provides verified group evidence and flags gaps for", "superintendent")
    case.edge("high", "sets school goals and arranges scoring support for", "solo")
    case.edge("solo", "shares group classroom results with", "high")
    case.edge("teachers", "checks learning with", "students")
    case.edge("teachers", "works with", "support")
    case.edge("superintendent", "assigns work", "administrator")
    case.edge("board", "sets goals and checks progress", "superintendent")
    case.edge("superintendent", "reports district results and next steps to", "board")
    case.edge("board", "gives feedback and reviews the superintendent's work", "superintendent")
    for role in ("administrator", "elementary", "middle", "high", "teachers", "solo"):
        case.edge("evaluator", "reviews individual work and support as assigned", role)
    for group in ("students", "families", "school-staff", "community"):
        case.edge(group, "shares needs and ideas with", "siac")
        case.edge("siac", "shares the response and next steps with", group)
    case.edge("siac", "shares needs and goal recommendations with", "board")
    case.edge("board", "records its decision for follow-up by", "siac-liaison")
    case.edge("siac-liaison", "reports the decision and open items back to", "siac")
    case.edge("president", "leads meetings for", "board")
    case.edge("secretary", "records decisions for", "board")

    for start, label, end in (
        ("board", "provides direction and review questions to", "president"),
        ("superintendent", "plans agenda and brings draft packet to", "president"),
        ("president", "passes agenda order and follow-up read-back to", "secretary"),
        ("board", "supplies decisions and requests for", "secretary"),
        ("secretary", "shares recorded decisions and return dates with", "superintendent"),
        ("administrator", "returns district results and open requests to", "superintendent"),
        ("teaching", "reports curriculum checks and group findings to", "superintendent"),
        ("services", "reports access, support starts and barriers to", "superintendent"),
        ("hr", "reports group staffing, vacancies and retention to", "superintendent"),
        ("communications", "reports family feedback and response counts to", "superintendent"),
        ("communications", "shares public updates and ways to respond with", "families"),
        ("operations", "reports project schedule, cost and service effects to", "superintendent"),
        ("finance", "reports forecasts, budget options and service effects to", "superintendent"),
        ("career", "brings work-based learning requests, placements and gaps to", "high"),
        ("counseling", "brings course requests, placements and access gaps to", "high"),
        ("technology", "shares tool access, safeguards and pilot evidence with", "teaching"),
        ("support", "shares group intervention results and barriers with", "teachers"),
        ("students", "provide learning evidence through class work to", "teachers"),
        ("teachers", "shares agreed individual evidence privately with", "evaluator"),
        ("solo", "shares agreed individual evidence privately with", "evaluator"),
    ):
        case.edge(start, label, end)
    for principal in ("elementary", "middle", "high"):
        case.edge("teaching", "shares common tasks and scoring support with", principal)
        case.edge("services", "shares student support plans with", principal)
        case.edge("operations", "shares school-day impacts and readiness dates with", principal)
        case.edge(principal, "shares agreed individual evidence privately with", "evaluator")
    case.edge("administrator", "shares agreed individual evidence privately with", "evaluator")
    for partner in ("grimes", "dallas-center", "county"):
        case.edge(partner, "public plans inform district growth and access checks", "operations")
        case.edge("operations", "can share school access and capacity needs through public processes", partner)


def add_public(case):
    case.node("vision", "DCG vision and Strategic Roadmap", "public", "Plan", GOALS,
              "roadmap-items-and-the-district-vision", status="Published")
    case.node("approval", "November 23, 2026 · Board approves three goals", "public", "Decision",
              GOALS, year="2026", status="Approved",
              url="https://simbli.eboardsolutions.com/SB_Meetings/ViewMeeting.aspx?S=36031143&MID=33620&T=1")
    section = read(DEC_REVIEW).split("## December 16 reconciliation\n", 1)[1]
    reconciliation = re.split(r"\n#{2,6} ", section, maxsplit=1)[0]
    decisions = {item: (plain(action), plain(open_items))
                 for item, action, open_items in rows(reconciliation)}
    minutes = re.search(r"\[Official minutes\]\((https://[^)]+)\)", reconciliation).group(1)
    case.node("december", "December 14 · Regular Board meeting", "public", "Review",
              DEC_REVIEW, DEC_RECONCILIATION, year="2026", status="Minutes posted · December 16 review",
              detail=" ".join((f"Consent, item 7. {decisions['7'][0]}",
                               f"New business, items 11(a)–(c). {decisions['11(a)–(c)'][0]}",
                               f"Items 11(j), 11(k), and 11(o). {decisions['11(j), 11(k), 11(o)'][0]}",
                               "Implementation and comparable results still need evidence.")), url=minutes)
    case.node("december-policy-actions", "December 14 · Policy votes and publication", "public", "Policy review",
              DEC_REVIEW, DEC_RECONCILIATION, year="2026", status="Votes verified · publication and rollout checks open",
              detail=" ".join(f"Item {item}. {decisions[item][0]} {decisions[item][1]}"
                              for item in ("10(a)", "11(e)", "11(f)")))
    case.edge("december", "records policy votes", "december-policy-actions")
    case.node("policy", "Grading and academic recognition", "public", "Policy review",
              TRACKER, "w06", status="Separate policy question")
    case.node("portrait", "Portrait of a Graduate evidence", "public", "Evidence",
              DEC_REVIEW, "su-01--the-roadmap-student-support-and-school-plans",
              status="Schedule saved · adoption and use unverified",
              detail="The December packet lists planned design, Board review, and rollout milestones.")
    case.node("partners", "City, county, and district priorities", "public", "Context",
              Path("analysis/workflow/04_cross_organization_alignment/README.md"))
    for id in ("grimes", "dallas-center", "county"):
        case.edge(id, "offers context within its own authority", "partners")
    case.edge("partners", "informs comparison", "vision")
    case.edge("vision", "sets direction for", "approval")
    case.edge("board", "decides", "approval")
    case.edge("secretary", "records", "approval")
    for row in rows(read(GOALS)):
        match = re.match(r"\*\*\[(SU-\d+)\]\(([^)]+)\) · (.+?)\*\*", row[0])
        if match:
            id, target, title = match.groups()
            path, _, anchor = target.partition("#")
            if target.startswith("https://"):
                goal_url = target
            else:
                pdf = (ROOT / GOALS.parent / unquote(path)).resolve().relative_to(ROOT)
                goal_url = source(pdf, anchor)
            case.node(id, title, "public", "Goal", GOALS, status="Approved", year="2026",
                      detail=" ".join(plain(value) for value in row[1:]), url=goal_url)
            case.edge("approval", "approves", id)
            case.edge(id, "superintendent leads", "superintendent")
            case.edge(id, "find meeting evidence in", "december")
        roadmap = re.fullmatch(r"([A-E]) · (.+)", plain(row[0]))
        if roadmap and len(row) == 3:
            code, title = roadmap.groups()
            id = f"roadmap-{code}"
            case.node(id, title, "public", "Roadmap area", GOALS,
                      "roadmap-items-and-the-district-vision", detail=plain(row[1]))
            case.edge("vision", "names", id)
    for code in "ABCDE":
        case.edge("SU-01", "reports progress in", f"roadmap-{code}")
    case.edge("SU-01", "could use if confirmed", "portrait")
    case.edge("SU-02", "supports learning spaces", "roadmap-E")
    case.node("facilities", "Facilities and construction planning", "public", "Context",
              Path("analysis/workflow/07_facilities_plan/README.md"))
    case.edge("facilities", "informs project oversight", "SU-02")
    for id, title, name in (("finance-score", "Finance scorecard", "dcg-finance-scorecard.md"),
                            ("board-score", "Six-area oversight scorecard", "dcg-six-area-board-scorecard.md"),
                            ("public-log", "2026–27 public progress log", "")):
        path = Path("analysis/research") / name if name else CURRENT / "2026-27-monthly-log.md"
        case.node(id, title, "public", "Evidence", path)
    case.edge("SU-03", "checked against", "finance-score")
    case.edge("approval", "tracked through", "public-log")
    case.edge("public-log", "uses", "board-score")
    for id, month in (("january", "2027-january/2027-01-25-superintendent-review-handout.md"), ("february", "2027-february/2027-02-22.md")):
        case.node(id, f"{id.title()} 2027 · Proposed evidence review", "public", "Review",
                  CURRENT / "upcoming-agendas" / month, year="2027", status="Proposed")
        case.edge("december", "proposed carry-forward", id)
    owners = {"Superintendent": "superintendent", "Board secretary": "secretary",
              "Board president": "president", "Teaching and Learning lead": "teaching",
              "Operations lead": "operations", "Business Office lead": "finance",
              "Student Services lead": "services", "Human Resources lead": "hr",
              "Communications lead": "communications", "Counseling lead": "counseling",
              "Counseling": "counseling"}
    for match in re.finditer(r"^## (W\d+)\n(.*?)(?=^## |\Z)", read(TRACKER), re.M | re.S):
        id, body = match.groups()
        # Subheadings below the last public item contain separate fictional records.
        fields = dict(re.findall(r"^- \*\*([^*]+):\*\* (.+)$", body, re.M))
        status = fields["Status"].split(" **Closed on and evidence:**")[0].rstrip(".")
        next_step = fields["Next step"]
        case.node(id, next_step.split(". ")[0].rstrip("."), "public", "Follow-up", TRACKER,
                  id.lower(), status=status, year="2027",
                  detail=" ".join(plain(fields[key]) for key in ("Owner", "Next step", "Staff due", "Evidence to review", "Status")))
        parents = re.findall(r"SU-\d+", fields["Supports"].split(" · ", 1)[0])
        for parent in parents or ["policy"]:
            case.edge(parent, "evidence or follow-up", id)
        for owner in fields["Owner"].split(" · "):
            case.edge(owners[owner], "owns", id)
        dates = fields["Staff due"].partition("**Proposed Board review:**")[2]
        for month in ("january", "february"):
            if month.title() in dates:
                label = "proposed review"
                if id == "W04" and "if ready" in dates and "Otherwise" in dates:
                    label += " if ready" if month == "january" else " if not ready in January"
                case.edge(id, label, month)

    handoff = "winter-secretary-handoff"
    case.node(handoff, "Record the Board’s response", "public", "Handoff",
              TRACKER, "record-the-boards-response", status="Proposed process", year="2027",
              detail="The Board secretary records the response and links any formal action to the minutes. "
                     "Update the same follow-up with what came back, what stays open, the owner, and the next review date. "
                     "Set a return date for W01 or W02 if unresolved. W03 continues monthly. "
                     "W04 goes to January 25 if ready, otherwise February 22. Both dates are proposed.")
    for month in ("january", "february"):
        case.edge(month, "send the response to be recorded", handoff)
    case.edge("secretary", "records the Board response", handoff)
    case.edge(handoff, "save the public summary in", "public-log")
    for follow_up in ("W01", "W02", "W03", "W04"):
        case.edge(handoff, "update evidence, status and return date", follow_up)

    for code, follow_up in zip("ABCDE", ("W07", "W08", "W09", "W10", "W11"), strict=True):
        case.edge(f"roadmap-{code}", "check starting evidence in", follow_up)
    case.edge("finance-score", "tracks the open finance evidence in", "W04")
    packets = Path("sources/dcg/board_meetings/public_packets")
    for id, goal, follow_up, title, date, filename, status in (
        ("su01-improvement-plan", "SU-01", "W01", "July school improvement plan", "2026-07-16",
         "(DRAFT) DC-G School Improvement Plan (2026-2027)_594789l3gopba1re3sblvzndz4z2gl.pdf", "Draft"),
        ("su01-readiness-plan", "SU-01", "W01", "September readiness plan", "2026-09-28",
         "FINAL 26-27 DCG School Postsecondary Readiness Goals_615430l3gopba1re3sblvzndz4z2gl.pdf",
         "Marked final · separate adoption unverified"),
        ("su01-learning-report", "SU-01", "W02", "November Teaching and Learning report", "2026-11-23",
         "Teaching and Learning Board Report - Nov_631462l3gopba1re3sblvzndz4z2gl.pdf", "Staff report"),
        ("su02-operations-report", "SU-02", "W03", "November Operations report", "2026-11-23",
         "Operations Board Report - Nov_632263l3gopba1re3sblvzndz4z2gl.pdf", "Staff report · bid timing estimated"),
    ):
        case.node(id, title, "public", "Evidence", packets / date / "regular meeting" / filename,
                  status=status, year=date[:4])
        case.edge(goal, "see saved evidence", id)
        case.edge(id, "check what is still open in", follow_up)
    case.edge("W03", "continues monthly · February update proposed", "february")

    previous = "public-log"
    agenda_drafts = (ROOT / CURRENT / "upcoming-agendas").glob("20*/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9].md")
    for path in sorted(agenda_drafts, key=lambda p: p.stem):
        id = "draft-" + path.stem
        case.node(id, f"{path.stem} · Agenda planning", "public", "Agenda example",
                  path.relative_to(ROOT), status="Proposed planning example", year=path.stem[:4])
        case.edge(previous, "planning sequence", id)
        previous = id
        for followup in sorted(set(re.findall(r"open-follow-ups.md#(w\d+)", path.read_text()))):
            if followup.upper() in case.nodes:
                case.edge(id, "check if outstanding", followup.upper())


def add_learning(case):
    vision = GUIDES / "vision-and-annual-goals.md"
    case.node("2051", "Fictional 2051 vision", "practice", "Vision", vision,
              "what-the-board-wants-by-2051", status="Fictional", year="2051")
    for row in rows(read(vision).split("## Match the short vision", 1)[0]):
        if len(row) == 2 and row[0] != "Area" and not row[0].startswith("-"):
            id = "vision-" + slug(row[0])
            case.node(id, row[0], "practice", "Vision area", vision, "what-the-board-wants-by-2051",
                      status="Fictional", year="2051", detail=row[1])
            case.edge("2051", "sets direction for", id)
    subject = GUIDES / "goals-by-subject.md"
    case.node("subjects", "Goals for each subject and teaching role", "practice", "Assignments", subject,
              "see-how-goals-fit-in-every-subject", status="Fictional")
    steps = [
        ("reading-priority", "Pick the reading priority", "Input", "2027"),
        ("DEMO-READ-01", "Write the district reading goal", "Goal", "2027"),
        ("reading-vote", "September Board decision", "Decision", "2027"),
        ("reading-work", "Assign school and class work", "Assignments", "2027"),
        ("reading-miss", "January miss and staff response", "Evidence", "2028"),
        ("reading-june", "June result, vote and handoff", "Decision", "2028"),
    ]
    for title, (id, label, kind, year) in zip(headings(READING, 2)[:len(steps)], steps, strict=True):
        case.node(id, label, "practice", kind, READING, slug(title), status="Fictional", year=year)
    case.node("reading-march", "March 3 · Board reading recheck", "practice", "Progress review",
              GUIDES / "board-secretary-rehearsal.md", "january-to-april-packet-notes",
              status="Fictional", year="2028")
    route = [step[0] for step in steps]
    route.insert(-1, "reading-march")
    for left, right in zip(route, route[1:]):
        case.edge(left, "passes into", right)
    case.edge("2051", "guides", "reading-priority")
    for id in ("students", "families", "community", "siac"):
        case.edge(id, "brings input to", "reading-priority")
    case.edge("board", "votes", "reading-vote")
    case.node("roll-call", "Fictional Board seats 1–7 and vote records", "practice", "Vote record",
              GUIDES / "board-packet-forms.md", "two-filled-packets-ready-to-review",
              status="Fictional")
    case.edge("board", "records practice vote in", "roll-call")
    case.edge("roll-call", "documents", "reading-june")
    case.edge("superintendent", "assigns", "reading-work")
    case.edge("elementary", "supports", "reading-work")
    case.edge("teachers", "checks learning", "reading-miss")
    case.edge("superintendent", "reports results to", "reading-june")
    worked_year = Path("analysis/examples/curriculum-goal-mapping/worked-year.md")
    _, owner, due, evidence = next(row for row in rows(read(worked_year)) if row[0] == "A-ACCESS")
    case.node("A-ACCESS", "Check who can get reading help", "practice", "Follow-up",
              worked_year, "open-and-closed-actions", status="Fictional · Open", year="2028",
              detail=f"{owner} sends the report to the superintendent by {due}. {evidence} "
                     "Next Board meeting date: open.")
    case.edge("reading-june", "requests a follow-up", "A-ACCESS")
    case.edge("teaching", "prepares the access report", "A-ACCESS")
    case.edge("A-ACCESS", "report goes to", "superintendent")
    case.edge("reading-june", "carries forward to next cycle", "reading-priority")
    case.edge("reading-work", "see other subjects", "subjects")
    case.edge("subjects", "includes", "solo")


def add_practice(case):
    case.node("practice-dec", "December workshop · Try seven measures", "practice", "Proposal",
              DEC / "fictional-objectives.md", year="2026", status="Fictional")
    case.edge("december", "rehearsed separately as", "practice-dec")
    owner_ids = {"Teaching and Learning": "teaching", "Student Services": "services",
                 "Human Resources": "hr", "Communications": "communications", "Operations": "operations",
                 "career education": "career", "Business Office": "finance"}
    measures = []
    for row in rows(read(ANNUAL).split("## June scorecards", 1)[0]):
        if row[0].startswith("DEMO-DEC-"):
            id, parent, measure, lead, owner = row
            case.node(id, parent, "practice", "Measure", ANNUAL, status="Fictional proposal",
                      detail=f"{measure} Superintendent: {lead} Evidence: {owner}")
            measures.append(id)
            case.edge("practice-dec", "proposes", id)
            for parent_id in re.findall(r"SU-\d+", parent):
                case.edge(parent_id, "reference goal for practice", id)
            for name, role in owner_ids.items():
                if name in owner:
                    case.edge(role, "brings evidence", id)
    previous = "practice-dec"
    for row in rows(read(ANNUAL)):
        if not re.fullmatch(r"20\d{2}", row[0]):
            continue
        year = row[0]
        id = f"scorecard-{year}"
        labels = ("Reading", "Timely support", "Staff returns", "Family survey", "Portrait", "Spaces", "Finance")
        detail = " · ".join(f"{label}: {plain(value)}" for label, value in zip(labels, row[1:]))
        case.node(id, f"{year} scorecard and monthly reviews", "practice", "Evidence", ANNUAL,
                  f"{year}-monthly-packet-record", status="Fictional", year=year, detail=detail)
        case.edge(previous, "carries results into", id)
        previous = id
        for measure in measures:
            case.edge(measure, "checked in", id)
    sections = re.split(r"^### (20\d{2}) monthly packet record\n", read(ANNUAL), flags=re.M)
    for year, body in zip(sections[1::2], sections[2::2]):
        prior = f"scorecard-{year}"
        for row in rows(body.split("\n## ", 1)[0]):
            if len(row) != 3 or row[0] == "Review" or row[0].startswith("-"):
                continue
            review, evidence, handoff = (plain(item) for item in row)
            id = f"review-{year}-{slug(review)}"
            case.node(id, f"{year} · {review}", "practice", "Progress review", ANNUAL,
                      f"{year}-monthly-packet-record", status="Fictional", year=year,
                      detail=f"Evidence and response: {evidence} Next: {handoff}")
            case.edge(prior, "review and hand off", id)
            prior = id
    case.node("handoff-2036", "November 2036 · Final owner handoff", "practice", "Handoff", ANNUAL,
              "final-owner-handoff--november-24-2036", status="Fictional", year="2036")
    case.edge(previous, "passes open work to", "handoff-2036")
    case.edge("review-2036-november-24-2036", "passes open work to", "handoff-2036")
    case.edge("handoff-2036", "received by", "finance")


def add_actions(case):
    # Separate lanes allow the fictional and public trackers to reuse IDs safely.
    carryovers = (
        ("W01", "Confirm the plan versions", WALK, "what-june-records", "secretary"),
        ("W05", "Confirm the evaluation form and criteria", WALK, "august-23-review--fictional-evaluation-follow-through", "superintendent"),
        ("W07", "Close the July reading evidence request", WALK, "july-19-review--fictional-evidence-and-disposition", "teaching"),
        ("W07-feb", "Close the separate February reading evidence request", TRACKER, "february-22-review--fictional-closeout", "teaching"),
    )
    for original, title, path, anchor, owner in carryovers:
        id = f"practice-{original}"
        case.node(id, title, "practice", "Follow-up", path, anchor, status="Fictional · Closed", year="2027")
        case.edge(original.split("-")[0], "rehearsed separately as", id)
        case.edge(owner, "helps close", id)
    chains = [(TRACKER, 4, 12, 22, "teaching"), (WALK, 2, 23, 48, "finance")]
    for path, level, first, last, owner in chains:
        text = read(path)
        sections = re.split(r"^" + "#" * level + r" (.+)$", text, flags=re.M)
        records = {}
        for title, body in zip(sections[1::2], sections[2::2]):
            for row in rows(body):
                match = re.match(r"(W\d+) · (.+)", plain(row[0]))
                if match and first <= int(match[1][1:]) <= last:
                    status = re.match(r"(Closed|Open)", plain(row[-1]))
                    if status:
                        records[match[1]] = (match[2], title, slug(title), status[1], plain(row[-1]))
            # Early handoffs are written in the sample owner passage.
            for id, summary, status_line in re.findall(r"\*\*(W\d+) · fictional\*\* · ([^\n]+)\n  - ([^\n]+)", body):
                if first <= int(id[1:]) <= min(last, 25) and id not in records:
                    records[id] = (summary.split(". ")[0], title, slug(title),
                                   "Closed" if "**Closed" in status_line else "Open", plain(status_line))
                elif id in {"W23", "W24", "W25"} and "**Closed" in status_line:
                    old = records[id]
                    records[id] = (old[0], title, slug(title), "Closed", plain(status_line))
        previous = None
        for n in sorted(records, key=lambda key: int(key[1:])):
            label, title, anchor, status, detail = records[n]
            id = f"practice-{n}"
            year = re.search(r"20\d{2}", detail)
            if not year:
                year = re.search(r"20\d{2}", title)
            decision = path == WALK and title.startswith("April ")
            case.node(id, label, "practice", "Budget decision and follow-up" if decision else "Follow-up",
                      path, anchor, status=f"Fictional · {status}",
                      year=year[0] if year else "", detail=detail)
            case.edge("superintendent" if n == "W23" else owner, "brings evidence", id)
            if decision:
                case.edge("board", "decides in rehearsal", id)
            if previous:
                case.edge(previous, "leads to next check", id)
            previous = id
        first_id = f"practice-W{first}"
        case.edge("DEMO-DEC-A" if first == 12 else "practice-dec",
                  "separate worked handoff" if first == 12 else "continues the rehearsal", first_id)
    # Finance tracker records the next handoff even after the last meeting in the example.
    previous = "practice-W48"
    titles = {title.split(" · ", 1)[0]: title for title in headings(FINANCE, 3)}
    for row in rows(read(FINANCE)):
        if not re.fullmatch(r"W\d+", row[0]):
            continue
        n, label, due, review, status, handoff = row
        title = titles.get(n, "Final practice owner-page excerpt")
        id = f"practice-{n}"
        kind = "Budget decision and follow-up" if label == "Budget adoption" else "Follow-up"
        year = re.search(r"20\d{2}", review)
        case.node(id, label, "practice", kind, FINANCE, slug(title), status=f"Fictional · {status}",
                  year=year[0] if year else "", detail=f"Staff due: {due}. Board review: {review}. Next: {handoff}.")
        case.edge(previous, "leads to next check", id)
        previous = id
        if kind.startswith("Budget"):
            case.edge("board", "decides in rehearsal", id)
    case.edge("finance", "owns next report", previous)
    handoff = read(ANNUAL).split("## Final owner handoff", 1)[1]
    finance_row = next(row for row in rows(handoff) if row[0] == "DEMO-DEC-F")
    next_id = re.search(r"\bW\d+\b", finance_row[1])
    if not next_id:
        raise ValueError("Final finance handoff needs a follow-up ID")
    case.edge("handoff-2036", "carries forward", f"practice-{next_id[0]}")
    case.edge("practice-W07-feb", "leads to spring check", "practice-W12")
    for id in ("practice-W01", "practice-W05", "practice-W07"):
        case.edge(id, "informs first fall report", "practice-W23")


def add_workflow(case):
    sections = re.split(r"^## (WF-\d+ .+)$", read(WORKFLOW), flags=re.M)
    required = ("Trigger", "Lead", "Decision authority", "Input", "Output", "Next")
    transitions = {}
    for title, body in zip(sections[1::2], sections[2::2], strict=True):
        id, label = title.split(" ", 1)
        fields = dict(rows(body.split("\n## ", 1)[0]))
        if any(not fields.get(field) for field in required):
            raise ValueError(f"Incomplete workflow step: {id}")
        detail = " ".join(f"{field}: {plain(fields[field])}" for field in required[:-1])
        case.node(id, label, "workflow", "Workflow step", WORKFLOW, slug(title), detail=detail)
        transitions[id] = fields["Next"]
    if not transitions:
        raise ValueError("No workflow steps found")
    for id, next_steps in transitions.items():
        for step in next_steps.split("<br>"):
            target, separator, label = step.partition(" · ")
            if not separator or not label:
                raise ValueError(f"Missing workflow transition label: {id}")
            case.edge(id, label, target)

    practice = Path("examples/new-district-starter/solo-small-district-cycle.md")
    case.node("MC-R-01", "Small-district reading practice", "practice", "Worked example", practice,
              status="Fictional")
    practice_tracker = "one-decision-and-follow-up-record--mc-r-01"
    for row in rows(read(practice)):
        if len(row) != 6 or not row[0].startswith("MC-R-01-"):
            continue
        name, owner, due, evidence, recipient, status = map(plain, row)
        id, label = name.split(" · ", 1)
        case.node(id, label, "practice", "Follow-up", practice, practice_tracker,
                  status="Fictional", detail=f"Owner: {owner}. Due: {due}. "
                  f"Evidence: {evidence}. Recipient: {recipient}. {status}")
        case.edge("MC-R-01", "tracks", id)
    case.edge("WF-07", "See the closed makeup check", "MC-R-01-A")
    case.edge("WF-08", "See the open fall pilot", "MC-R-01-C")
    case.edge("MC-R-01-C", "check the proposed measure", "WF-02")
    for step, record, label in (
        ("data", "WF-02", "checks starting numbers and counting rules"),
        ("data", "WF-05", "provides verified results and missing counts"),
        ("WF-03", "approval", "See DCG’s recorded approval"),
        ("WF-05", "finance-score", "See the SU-03 evidence check"),
        ("WF-06", "evaluator", "See designated evaluator"),
        ("WF-07", "W04", "See DCG’s open forecast check"),
        ("WF-08", "MC-R-01", "See the fictional fall handoff"),
        ("MC-R-01", "WF-03", "Start the worked route"),
    ):
        case.edge(step, label, record)


def add_handoff_records(case):
    starter = Path("examples/new-district-starter")
    reading = starter / "solo-small-district-cycle.md"
    reading_score = ("Fictional MC-R-01 scorecard", reading, "one-scorecard--mc-r-01")
    reading_tracker = ("Fictional MC-R-01 decision and tracker", reading, "one-decision-and-follow-up-record--mc-r-01")
    work = ("Blank work and support plan", starter / "02-work-and-support.md", "")
    progress = ("Blank progress report", starter / "03-progress-report.md", "")
    decision = ("Blank decision and follow-up form", starter / "04-decision-and-follow-up.md", "")
    finance_score = ("SU-03 finance scorecard", Path("analysis/research/dcg-finance-scorecard.md"), "")
    w04 = ("W04 evidence, owner and dates", TRACKER, "w04")
    response = ("Record the Board’s response", TRACKER, "record-the-boards-response")
    records = {
        ("board", "sets goals and checks progress", "superintendent"): (
            ("Blank goal card", starter / "01-goal-card.md", ""), reading_tracker,
            ("Approved superintendent goals", GOALS, "")),
        ("superintendent", "reports district results and next steps to", "board"): (
            progress, reading_score, finance_score),
        ("secretary", "shares recorded decisions and return dates with", "superintendent"): (
            decision, reading_tracker, response, w04),
        ("data", "provides checked starting numbers and progress summaries to", "teaching"): (progress, reading_score),
        ("data", "provides verified group evidence and flags gaps for", "superintendent"): (progress, reading_score),
        ("finance", "reports forecasts, budget options and service effects to", "superintendent"): (
            finance_score, w04),
        ("winter-secretary-handoff", "update evidence, status and return date", "W04"): (response, w04),
        ("W04", "proposed review if ready", "january"): (
            w04, ("Proposed January agenda", CURRENT / "upcoming-agendas/2027-january/2027-01-25.md", "")),
        ("W04", "proposed review if not ready in January", "february"): (
            w04, ("Proposed February agenda", CURRENT / "upcoming-agendas/2027-february/2027-02-22.md", "")),
    }
    for principal in ("elementary", "middle", "high"):
        reading_examples = (reading_score,) if principal == "elementary" else ()
        records.update({
            ("superintendent", "assigns work and support", principal): (work,),
            (principal, "sets school goals and supports", "teachers"): (work,),
            ("teachers", "shares group classroom results with", principal): (progress, *reading_examples),
            (principal, "shares group school results with", "superintendent"): (progress, *reading_examples),
        })
    for edge in case.edges:
        key = (edge["start"], edge["label"], edge["end"])
        if key in records:
            edge["resources"] = [dict(label=label, url=source(path, anchor))
                                 for label, path, anchor in records.pop(key)]
    if records:
        raise ValueError(f"Missing handoff arrows: {', '.join(map(str, records))}")


def build_case():
    case = Case()
    add_roles(case)
    add_public(case)
    add_learning(case)
    add_practice(case)
    add_actions(case)
    add_workflow(case)
    add_handoff_records(case)
    expected = {f"practice-W{n}" for n in range(12, 80)}
    if missing := expected - case.nodes.keys():
        raise ValueError(f"Missing practice follow-ups: {', '.join(sorted(missing))}")
    return case


def dot(case, ids, preview=False, *, vertical=False):
    colors = {"public": "#dceff5", "practice": "#f7e8d3", "roles": "#e1efdf", "workflow": "#e7ebff"}
    quoted = lambda value: json.dumps(value, ensure_ascii=False)
    lines = ["digraph dcg {",
             f'graph [rankdir={"TB" if vertical else "LR"}, bgcolor="#fcfdff", pad="0.25", nodesep="0.2", ranksep="0.6", splines=polyline];',
             'node [shape=box, style="rounded,filled", color="#536b85", fontname="sans-serif", fontsize=11, margin="0.13,0.09"];',
             'edge [color="#8194a8", fontcolor="#364b60", fontname="sans-serif", fontsize=9, arrowsize=0.65];']
    for id, node in case.nodes.items():
        if id not in ids:
            continue
        prefixes = ("SU-", "W", "DEMO-", "practice-W", "MC-")
        title = (id.removeprefix("practice-") + " · " if id.startswith(prefixes) else "") + node["label"]
        label = "\n".join(textwrap.wrap(title, 24 if preview else 30))
        if node["status"]:
            label += "\n" + "\n".join(textwrap.wrap(node["status"], 28))
        lines.append(f'{quoted(id)} [id={quoted("node-"+id)}, label={quoted(label)}, '
                     f'fillcolor={quoted(colors[node["lane"]])}, URL={quoted(node["url"])}, target="_blank"];')
    for edge in case.edges:
        if edge["start"] in ids and edge["end"] in ids:
            lines.append(f'{quoted(edge["start"])} -> {quoted(edge["end"])} '
                         f'[label={quoted(edge["label"])}, constraint={"false" if edge["label"] in {"brings evidence", "check if outstanding", "checked in"} else "true"}];')
    return "\n".join(lines + ["}", ""])


def render(expression):
    return subprocess.run(["dot", "-Tsvg"], input=expression, text=True, check=True,
                          stdout=subprocess.PIPE).stdout


def index(case):
    h = html.escape
    groups = []
    for lane, label in (("public", "Public records"), ("practice", "Fictional practice"), ("roles", "People and partners"),
                        ("workflow", "Workflow steps")):
        items = []
        for node in case.nodes.values():
            if node["lane"] != lane:
                continue
            title = h(f'{node["id"]} · {node["label"]}')
            status = h(node["status"])
            items.append(f'<li><a href="{h(node["url"])}">{title}</a> {status}</li>')
        groups.append(f"<section><h2>{label}</h2><ul>{''.join(items)}</ul></section>")
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" '
            'content="width=device-width,initial-scale=1"><title>DCG case map text index</title>'
            '<link rel="stylesheet" href="map.css"><main><a href="./">Back to the map</a>'
            '<h1>Find a source record</h1>' + "\n".join(groups) + "</main></html>\n")


def outputs(case):
    preview = {"board", "vision", "approval", "SU-01", "SU-02", "SU-03", "december", "december-policy-actions", "W02", "W03", "W04",
               "practice-dec", "DEMO-DEC-A", "scorecard-2036", "handoff-2036", "practice-W79"}
    return {
        "case.json": json.dumps(dict(nodes=list(case.nodes.values()), edges=case.edges), ensure_ascii=False, indent=2) + "\n",
        "case.dot": dot(case, case.nodes),
        "preview.dot": dot(case, preview, preview=True),
        "workflow.dot": dot(case, {id for id, node in case.nodes.items() if node["lane"] == "workflow"},
                            vertical=True),
        "text-index.html": index(case),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check source data and graph links without writing files")
    parser.add_argument("--output", type=Path, default=OUT, help="Directory for rendered assets")
    args = parser.parse_args()
    case = build_case()
    result = outputs(case)
    if args.check:
        for name, value in result.items():
            if (OUT / name).read_text() != value:
                raise ValueError(f"{name} is stale. Run python3 scripts/build_dcg_map.py")
        for name in ("case", "preview", "workflow"):
            svg = render(result[f"{name}.dot"])
            if 'viewBox="' not in svg:
                raise ValueError(f"Missing viewBox in {name}.svg")
        print(f"DCG map: {len(case.nodes)} nodes, {len(case.edges)} links")
        return
    for name in ("case", "preview", "workflow"):
        result[f"{name}.svg"] = render(result[f"{name}.dot"])
    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in result.items():
        output = args.output / name
        if not output.exists() or output.read_text() != value:
            output.write_text(value)
    print(f"DCG map: {len(case.nodes)} nodes, {len(case.edges)} links")


if __name__ == "__main__":
    main()
