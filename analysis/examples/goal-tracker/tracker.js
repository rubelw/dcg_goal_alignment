const goals = [
  {id: "DEMO-READ-01", parent: "", role: "Superintendent", label: "District grade 3 reading", start: 225, size: 300, target: 246, check: 237, result: 231, measure: "District reading", group: "Tested district third graders", action: "Review progress", response: "Move word practice earlier. Check again March 3."},
  {id: "DS-READ", parent: "DEMO-READ-01", role: "Superintendent", label: "Supply common tasks and protect reading time"},
  {id: "TL-READ", parent: "DS-READ", role: "Director of Teaching and Learning", label: "Provide common tasks and scoring support"},
  {id: "SCHOOL-READ-01", parent: "DS-READ", role: "Principal", label: "School grade 3 reading", start: 72, size: 90, target: 77, check: 75, result: 74, measure: "School reading", group: "Tested school third graders"},
  {id: "CLASS-READ-01", parent: "SCHOOL-READ-01", role: "Grade 3 Teacher", label: "Read new words with taught sounds", start: 14, size: 20, target: 16, check: 15, result: 14, measure: "Class word check", group: "Grade 3 class"},
  {id: "PRACTICE-MATH-01", parent: "", role: "Superintendent", label: "District grade 6 math", start: null, size: 100, target: 84, check: 79, result: 80, measure: "Grade 6 math", group: "Tested district sixth graders", action: "Receive update", response: "Keep current practice."},
  {id: "PRACTICE-ACCESS-01", parent: "", role: "Superintendent", label: "Signed work placements", start: null, size: 24, target: 20, check: 16, result: 16, measure: "Signed agreements", group: "Approved placement requests", action: "Consider proposed ride trial", response: "Two requests still need rides."}
];
const january = "2028-01-21";
const march = "2028-03-03";
const nextReport = {"DEMO-READ-01": march, "PRACTICE-MATH-01": "2028-06-16", "PRACTICE-ACCESS-01": "2028-02-18"};
const measures = goals.filter(g => g.measure);
const sourcePath = "../../guides/2027-28-start/board-packet-forms.md#three-priority-practice-packet";
const readingPath = "../../guides/2027-28-start/tutorial-practice-records.md#reading--demo-read-01";

function seed() {
  return Object.fromEntries(measures.map(g => [g.id, {value: g.result, total: g.size,
    source: g.id.includes("READ") ? readingPath : sourcePath,
    reviewed: true, comparable: true, startMissing: g.start == null}]));
}

const phases = Object.fromEntries(measures.map(g => [g.id, [january, nextReport[g.id] || march]]));
const stringFields = ["source", "nextAction"];
const flagFields = ["reviewed", "comparable", "startMissing"];

const siacLog = "../board-calendar/siac-example.md";
const siacExamples = [
  {id: "SIAC-01", received: "Before January 13, 2027. Exact date not supplied.", request: "Protect reading intervention time and report participation.",
    source: siacLog + "#recommendation-log", goal: "February reading case · 77% district target",
    goalSource: "../board-calendar/02-february/README.md", staff: "Added participation to the scorecard.",
    board: "February 12, 2027 · adopted the reading target 7–0; participation remains reporting evidence.",
    owner: "SIAC Liaison", due: "Next SIAC session; exact date not supplied.",
    reply: "Prepared June summary for the next SIAC session. Delivery date not supplied.", sent: "", status: "Addressed in reporting",
    action: "Principal and Teaching and Learning · review participation and student work at the next six-week check.",
    actionSource: siacLog + "#sample-report-back-after-the-june-review", actionStatus: "Open"},
  {id: "SIAC-02", received: "Before February 12, 2027. Exact date not supplied.", request: "Check tested grades and participation before setting math and science targets.",
    source: siacLog + "#recommendation-log", goal: "February case · math and science proposals",
    goalSource: "../board-calendar/02-february/README.md", staff: "Prepare comparable starting numbers and measure definitions.",
    board: "February 12, 2027 · requested proposals after assessment and SIAC review. No new target vote in June.",
    owner: "SIAC Liaison", due: "Next SIAC session; exact date not supplied.",
    reply: "Bring the pending status and measure definitions to the committee.", sent: "", status: "Open",
    action: "Teaching and Learning · bring tested grades, participation definitions and source reports before the next SIAC agenda closes.",
    actionSource: siacLog + "#sample-report-back-after-the-june-review", actionStatus: "Open"},
  {id: "REC-SCI-01", received: "Before September 16, 2027. Exact date not supplied.", request: "Report science participation alongside proficiency and offer makeups.",
    source: siacLog + "#recurring-science-case--rec-sci-01", goal: "Recurring science case · 84% spring target",
    goalSource: "../board-calendar/09-september/early-approval-example.md", staff: "Added participation and makeup access to the reporting plan.",
    board: "September 16, 2027 · adopted the science goal and requested participation and makeup reports, 7–0.",
    owner: "SIAC Liaison", due: "October 2028 report back; exact date not supplied.",
    reply: "October 2028: 35 makeup offers, 20 completions, 15 remained untested. Closed at the November review.", sent: "October 2028",
    status: "Closed", action: "SCI-04 · Teaching and Learning and Principal trial a second makeup window. Report at June 2029 review.",
    actionSource: "../board-calendar/06-june/README.md#june-2029-makeup-review--sci-04", actionStatus: "Open at November 2028 review"}
];
const siacFields = ["reply", "sent", "status", "actionStatus"];

function initialSiac() {
  return Object.fromEntries(siacExamples.map(e => [e.id, Object.fromEntries(siacFields.map(key => [key, e[key]]))]));
}

function readSiac(data) {
  if (data === undefined) return initialSiac();
  if (!data || typeof data !== "object" || Array.isArray(data)) throw new Error("Invalid SIAC log.");
  const entries = Object.entries(data);
  if (entries.length !== siacExamples.length || entries.some(([id, row]) =>
    !siacExamples.some(e => e.id === id) || !row
    || !siacFields.every(key => typeof row[key] === "string"))) {
    throw new Error("Invalid SIAC log.");
  }
  return Object.fromEntries(entries.map(([id, row]) => [id, Object.fromEntries(siacFields.map(key => [key, row[key]]))]));
}

const readingDecision = {
  goal: "DEMO-READ-01",
  date: "2028-06-23",
  item: "5",
  outcome: "Approved · 7–0. Continue in-school reading practice and request a school-by-school access report.",
  source: "../../examples/curriculum-goal-mapping/worked-year.md#board-progress-report-and-decisions",
  role: "Board Secretary",
  followup: {
    owner: "Teaching and Learning",
    due: "2028-09-15",
    evidence: "Reportable school-by-school reading support access counts and barriers.",
    recipient: "Superintendent"
  }
};

function recordReadingDecision(record) {
  if (record.boardDecision) return record.boardDecision;
  return structuredClone(readingDecision);
}

function readBoardDecision(data) {
  if (data == null) return null;
  if (Object.keys(readingDecision).some(key => key !== "followup" && data[key] !== readingDecision[key])
    || Object.keys(readingDecision.followup).some(key => data.followup?.[key] !== readingDecision.followup[key])) {
    throw new Error("The saved Board decision does not match the fictional meeting record.");
  }
  return structuredClone(readingDecision);
}

const accessReport = {
  id: "A-ACCESS", date: "2028-09-15", boardDate: "2028-09-22",
  source: "Fictional September school access report",
  schools: [{label: "Example school A", eligible: 24, canAttend: 22},
    {label: "Example school B", eligible: 16, canAttend: 16}],
  barrier: "Two students at Example school A need a different support time.",
  next: {id: "A-ACCESS-NEXT", owner: "Principal", due: "2028-10-13",
    evidence: "Check two schedule options and report updated access counts.",
    recipient: "Superintendent"}
};

const octoberAccess = {
  id: accessReport.next.id, date: accessReport.next.due, boardDate: "2028-10-20",
  schools: [{label: "Example school A", eligible: 24, canAttend: 23},
    {label: "Example school B", eligible: 16, canAttend: 16}],
  response: "The Principal checked two support times. An earlier slot helped one student. The other time still conflicts with transportation for one student.",
  next: {id: "A-ACCESS-OCT-NEXT", owner: "Principal", due: "2028-11-10",
    evidence: "Work with Teaching and Learning to offer a time the remaining student can attend and check access again.",
    recipient: "Superintendent"}
};

function readOctoberAccess(value, september) {
  if (value == null) return null;
  if (!september?.reviewed || value.id !== octoberAccess.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved October report needs a reviewed September report and an October review status.");
  }
  return {id: octoberAccess.id, reviewed: value.reviewed};
}

function octoberBoardUpdate() {
  return accessSummary(octoberAccess).replace(" could take part.", " could take part, up from 38 of 40 in September.")
    + " " + octoberAccess.response + " The Principal will bring a new check by November 10, 2028.";
}

const novemberAccess = {
  id: octoberAccess.next.id, date: octoberAccess.next.due, boardDate: "2028-11-17",
  schools: [{label: "Example school A", eligible: 24, canAttend: 24},
    {label: "Example school B", eligible: 16, canAttend: 16}],
  response: "The Principal and Teaching and Learning arranged a support time before the bus left. The school schedules show that all eligible students had a time they could attend."
};

function readNovemberAccess(value, october) {
  if (value == null) return null;
  if (!october?.reviewed || value.id !== novemberAccess.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved November report needs a reviewed October report and a November review status.");
  }
  return {id: novemberAccess.id, reviewed: value.reviewed};
}

function novemberBoardUpdate() {
  return accessSummary(novemberAccess) + " " + novemberAccess.response;
}

const decemberReading = {
  id: "READ-DEC-NEXT", date: "2028-12-08", boardDate: "2028-12-15",
  result: 234, tested: 300, checkpoint: 240,
  source: "Fictional December district grade 3 reading check and item review",
  response: "The Principal and Teaching and Learning found that unfamiliar words with two syllables caused many errors. Grade 3 teachers will add short daily practice reading those words in sentences.",
  next: {owner: "Principal", due: "2029-01-19", recipient: "Superintendent",
    evidence: "Bring a comparable grade 3 reading check and a group summary of which word errors remain."}
};

function readDecemberReading(value, november) {
  if (value == null) return null;
  if (!november?.reviewed || value.id !== decemberReading.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved December reading check needs the reviewed November closeout and a December review status.");
  }
  return {id: decemberReading.id, reviewed: value.reviewed};
}

function decemberReadingSummary() {
  const {result, tested, checkpoint, response, next} = decemberReading;
  return result + " of " + tested + " tested third graders met the reading mark. The checkpoint was "
    + checkpoint + " of " + tested + ", a gap of " + (checkpoint - result) + " students. "
    + response + " The Principal reports back by " + next.due + ".";
}

const januaryReading = {
  id: "READ-JAN-NEXT", date: decemberReading.next.due, boardDate: "2029-01-26",
  result: 242, tested: 300, errorsBefore: 112, errorsAfter: 86, wordAttempts: 600,
  source: "Fictional comparable grade 3 reading checks and two word items per tested student",
  response: "Keep the daily word practice. Give students who still miss unfamiliar two-syllable words extra practice in a small group.",
  next: {owner: "Principal", due: "2029-02-23", recipient: "Superintendent",
    evidence: "Bring another comparable reading check and a group tally of errors on the two word items."}
};

function readJanuaryReading(value, december) {
  if (value == null) return null;
  if (!december?.reviewed || value.id !== januaryReading.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved January check needs the reviewed December check and a January review status.");
  }
  return {id: januaryReading.id, reviewed: value.reviewed};
}

function januaryReadingSummary() {
  const {result, tested, errorsBefore, errorsAfter, wordAttempts, response, next} = januaryReading;
  return result + " of " + tested + " met the reading mark, up from " + decemberReading.result + " of "
    + tested + " and above the " + decemberReading.checkpoint + " of " + tested + " checkpoint. "
    + "Word errors fell from " + errorsBefore + " to " + errorsAfter + " out of " + wordAttempts
    + " attempts per check. " + response + " The Principal reports back by " + next.due + ".";
}

const februaryReading = {
  date: januaryReading.next.due, boardDate: "2029-03-02",
  result: 244, wordErrors: 81,
  source: "Fictional comparable grade 3 reading check and two word items per tested student",
  response: "The Principal and Teaching and Learning will keep daily word practice. Teachers will use the remaining errors to plan small-group help.",
  nextReport: "2029-04-20"
};

function readFebruaryReading(value, januaryCheck) {
  if (value == null) return null;
  if (!januaryCheck?.reviewed || value.id !== januaryReading.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved February check needs the reviewed January check and a February review status.");
  }
  return {id: januaryReading.id, reviewed: value.reviewed};
}

function februaryReadingSummary() {
  const {result, wordErrors, response, nextReport} = februaryReading;
  const {tested, wordAttempts} = januaryReading;
  return result + " of " + tested + " met the reading mark, up from " + januaryReading.result + " of " + tested
    + " in January. Word errors fell from " + januaryReading.errorsAfter + " to " + wordErrors
    + " out of " + wordAttempts + " attempts per check. " + response
    + " The Principal brings the next regular reading check to the Superintendent by " + nextReport + ".";
}

const readingYear = {
  april: "April 20, 2029: 246 of 300 met the reading mark and word errors fell to 78 of 600, from 244 of 300 and 81 of 600 in February. The Principal and Teaching and Learning kept daily practice and used the remaining errors to adjust small-group lessons.",
  june: "June 15, 2029: 247 of 300 met the mark. The fictional 2028–29 target was 246 of 300, carried forward from the earlier example as a practice assumption. Word errors fell to 75 of 600 on comparable items. Staff will continue small-group help for students who still struggle.",
  motion: "I move to continue grade 3 reading as a priority for 2029–30, set a target of 252 of 300 tested third graders by June 14, 2030, and direct the Superintendent to report the first progress check by October 19, 2029.",
  vote: "June 22, 2029 · Item 5 · Director 1 moved, Director 2 seconded. Directors 1, 2, 3, 4, 5, 6 and 7 voted yes. Motion carried 7–0.",
  next: {owner: "Superintendent", due: "2029-10-19", recipient: "Board",
    evidence: "Bring the fall starting number, comparable reading results and a summary of small-group support."}
};

const readingYearStages = ["april", "june-draft", "june-reviewed", "decision"];

function readReadingYear(value, february) {
  if (value == null) return null;
  if (!february?.reviewed || !readingYearStages.includes(value)) {
    throw new Error("The year-end reading record needs the reviewed February check and a valid stage.");
  }
  return value;
}

function readingYearSummary() {
  return [
    "2028–29 reading year-end summary · DEMO-READ-01 · FICTIONAL PRACTICE",
    readingYear.april, readingYear.june,
    "Separate November access result: " + accessSummary(novemberAccess),
    "June 22 Board choice: Continue reading as a priority and set a higher target, or keep the current target and ask for another check.",
    "Proposed motion: " + readingYear.motion
  ].join("\n");
}

const fallReading = {
  start: 229, total: 300, nextCheck: "2030-01-18",
  assignments: [
    "September 20 · Superintendent confirms the new group's starting number and shares the June decision with Teaching and Learning and principals. Evidence: district grade 3 fall reading report.",
    "September 27 · Teaching and Learning shares a short word-practice routine and a common scoring guide directly with grade 3 teachers and principals. Evidence: lesson and scoring guide.",
    "October 4 · Principal checks that teachers have time and materials for small groups and reviews group results with them. Evidence: support schedule and group summary.",
    "October 11 · Grade 3 teachers try daily practice, use errors to plan small groups and share group totals with the principal. Evidence: class tally and lesson notes."
  ]
};

function readFallReading(value, year) {
  if (value == null) return null;
  if (year !== "decision" || !["draft", "reviewed"].includes(value)) {
    throw new Error("The saved October check needs the recorded June decision and a valid review status.");
  }
  return value;
}

function fallReadingSummary() {
  return "New grade 3 group: " + fallReading.start + " of " + fallReading.total
    + " met the mark on the September 13 fall check. The prior year's June result was 247 of 300. "
    + "The new June target is 252 of 300. Staff started daily practice with unfamiliar two-syllable words "
    + "and set aside time for small groups. The Superintendent brings the next district check by " + fallReading.nextCheck + ".";
}

const scienceCountCheck = {
  goal: "PRACTICE-SCI-FALL", id: "SCI-FALL-COUNT", met: 72, tested: 103, eligible: 105,
  due: "2030-01-23", boardDate: "2030-01-25",
  source: "Fictional January 18 common-task score tally and grade 5 participation roster, reconciled on January 23"
};

function readScienceCountStatus(value) {
  if (value == null) return null;
  if (!["missing", "supplied", "reviewed"].includes(value)) {
    throw new Error("Invalid saved science count review status.");
  }
  return value;
}

function scienceCountFollowup(record) {
  const {goal, id, due, boardDate} = scienceCountCheck;
  if (record.scienceCountStatus === "missing") return [{goal, kind: id + " · Find the count tested",
    owner: "Data Lead", due, evidence: "Reconcile the January task roster with the score tally.", recipient: "Principal and Superintendent"}];
  if (record.scienceCountStatus === "supplied") return [{goal, kind: id + " · Check the source",
    owner: "Superintendent", due: boardDate, evidence: "Check the reconciled roster and score tally before reporting."}];
  return [];
}

function scienceCountSummary() {
  const {met, tested, eligible} = scienceCountCheck;
  return met + " of " + tested + " tested students met the science mark. "
    + tested + " of " + eligible + " eligible students took the task.";
}

function scienceCountBoardUpdate(status) {
  const {goal, id, boardDate, source} = scienceCountCheck;
  const heading = "January science count check · " + goal + " · FICTIONAL PRACTICE";
  if (status !== "reviewed") return [heading,
    "Waiting for review. Staff are checking how many students took the task.",
    "The Superintendent will report back by " + boardDate + ". No vote requested."].join("\n");
  return [heading, scienceCountSummary(), "Checked source: " + source + ".",
    id + ": Complete. The Principal will offer makeup time to the two students who missed the task.",
    "Board request: Receive the update. No vote requested."].join("\n");
}

const levyDecision = {
  id: "LEVY-2028-NEXT", goal: "FISCAL-LEVY", date: "2028-04-10", due: "2028-11-30",
  motion: "I move to use the hold scenario for the 2028–29 budget recommendation and request a November 30 update on recurring coverage, certified levy components, enrollment stress tests and safeguards for services and reserves before beginning any phased change.",
  vote: "Member E moved. Member F seconded. President and Members A, B, C, D, E and F voted yes. Carried 7–0.",
  evidence: "Bring certified levy components, evidence of recurring funding at entry and full implementation, and enrollment tests showing protected services and reserves of at least $6 million."
};

const levyNovember = {
  id: "LEVY-2029-APR", due: "2029-04-09",
  motion: "I move to continue the hold and request an updated recurring-coverage and reserve analysis by April 9, 2029, before any phase is scheduled.",
  evidence: "Bring updated recurring coverage and reserves under all three enrollment cases. Show whether student services can stay in place."
};

function levyNovemberUpdate(status) {
  const aprilReceived = status === "april-received";
  const recorded = status === "november-recorded" || aprilReceived;
  return [
    "November 30, 2028 levy review · FICTIONAL PRACTICE",
    "Finance added $500,000 in annual net energy savings. The base gaps fell to $300,000 at entry and $2.3 million at full implementation.",
    "Year-three phase reserves: low $3.3 million, base $5.1 million, high $6.3 million. The low and base cases fall below the $6 million floor. The high case still has a $1.9 million annual funding gap at full implementation.",
    levyDecision.id + ": Complete. Finance delivered the November analysis.",
    (recorded ? "Recorded motion: " : "Proposed motion: ") + levyNovember.motion,
    recorded ? levyDecision.vote + " " + levyNovember.id + (aprilReceived ? " · Complete."
      : " · Superintendent · " + levyNovember.due + ". " + levyNovember.evidence) : "November vote pending.",
    ...(aprilReceived ? [
      "April 9, 2029 finance report · FICTIONAL PRACTICE",
      "Finance reported no further supported recurring offsets. The November hold remains in effect.",
      "The Superintendent delivered the report. " + levyNovember.id + " is closed. April records receipt of the report. See the June 29 meeting record for the next vote."
    ] : [])
  ].join("\n");
}

function readLevyStatus(value) {
  if (value == null) return null;
  if (!["draft", "recorded", "november-draft", "november-recorded", "april-received"].includes(value)) throw new Error("Invalid saved levy decision status.");
  return value;
}

function levyFollowup(record) {
  const {goal, id, due, evidence} = levyDecision;
  if (record.levyStatus === "november-recorded") return [{goal, kind: levyNovember.id + " · Update funding and reserves",
    owner: "Superintendent", due: levyNovember.due, evidence: levyNovember.evidence, recipient: "Board"}];
  return record.levyStatus === "recorded"
    ? [{goal, kind: id + " · Check whether a phase is ready", owner: "Superintendent", due, evidence, recipient: "Board"}]
    : [];
}

function levyBoardUpdate(status) {
  const november = status.startsWith("november-") || status === "april-received";
  const recorded = status !== "draft";
  return [
    "April 10, 2028 levy and funding review · FICTIONAL PRACTICE",
    "Base case: Holding leaves $8 million in reserve. Starting in phases leaves $7.2 million after year one, with a recurring $800,000 gap at entry and $2.8 million at full implementation.",
    "Low enrollment: Repeating the entry phase for a second year leaves $5.2 million, below the $6 million floor and putting reading help and high school pathways at risk.",
    (recorded ? "Recorded motion: " : "Proposed motion: ") + levyDecision.motion,
    recorded ? levyDecision.vote + " " + levyDecision.id + (november ? " · Complete." : " · Superintendent · " + levyDecision.due + ". " + levyDecision.evidence)
      : "Vote pending.",
    ...(november ? [levyNovemberUpdate(status)] : [])
  ].join("\n");
}

function readAccessReport(value, decision) {
  if (value == null) return null;
  if (!decision || value.id !== accessReport.id || typeof value.reviewed !== "boolean") {
    throw new Error("The saved access report needs its June decision and review status.");
  }
  return {id: accessReport.id, reviewed: value.reviewed};
}

function accessSummary(report = accessReport) {
  const eligible = report.schools.reduce((sum, school) => sum + school.eligible, 0);
  const canAttend = report.schools.reduce((sum, school) => sum + school.canAttend, 0);
  return canAttend + " of " + eligible + " eligible students could take part.";
}

function decisionFollowup(record) {
  if (!record.boardDecision) return [];
  const {goal, item, date, followup} = record.boardDecision;
  if (record.fallReading === "reviewed") return [];
  if (record.readingYear === "decision") return [{goal, kind: "READ-2029-NEXT · First check of new priority", ...readingYear.next}];
  if (record.februaryReading?.reviewed) return [];
  if (record.februaryReading) return [{goal, kind: januaryReading.id + " · Review February evidence",
    owner: "Superintendent", due: februaryReading.boardDate,
    evidence: "Check the comparable reading result, word error tally and staff plan."}];
  if (record.januaryReading?.reviewed) return [{goal, kind: januaryReading.id + " · Check whether gains last", ...januaryReading.next}];
  if (record.januaryReading) return [{goal, kind: decemberReading.id + " · Review January evidence", owner: "Superintendent",
    due: januaryReading.boardDate, evidence: "Check comparable reading scores, the word error tally, and the next step."}];
  if (record.decemberReading?.reviewed) return [{goal, kind: decemberReading.id + " · Reading instruction", ...decemberReading.next}];
  if (record.decemberReading) return [{goal, kind: "Review December reading evidence", owner: "Superintendent",
    due: decemberReading.boardDate, evidence: "Check the district result, checkpoint, and planned response."}];
  if (record.novemberAccess?.reviewed) return [];
  if (record.novemberAccess) return [{goal, kind: novemberAccess.id + " · Review November evidence",
    owner: "Superintendent", due: novemberAccess.boardDate,
    evidence: "Check eligibility and available support times against the school schedules."}];
  if (record.octoberAccess?.reviewed) {
    const {id, ...work} = octoberAccess.next;
    return [{goal, kind: id + " · Remaining access barrier", ...work}];
  }
  if (record.octoberAccess) return [{goal, kind: octoberAccess.id + " · Review October evidence",
    owner: "Superintendent", due: octoberAccess.boardDate,
    evidence: "Check the school counts, the remaining barrier and the Principal’s next step."}];
  if (record.accessReport?.reviewed) {
    const {id, ...work} = accessReport.next;
    return [{goal, kind: id + " · Schedule barrier", ...work}];
  }
  if (record.accessReport) return [{goal, kind: "A-ACCESS · Review evidence", owner: "Superintendent",
    due: accessReport.date, evidence: "Check eligibility, access counts and the remaining schedule barrier."}];
  return [{goal, kind: "Board follow-up · " + date + " item " + item, ...followup}];
}

function practiceRecord() {
  const initial = seed();
  return {version: 1, asOf: january, selected: "DEMO-READ-01", checkpoint: january, siac: initialSiac(), boardDecision: null, accessReport: null, octoberAccess: null, novemberAccess: null, decemberReading: null, januaryReading: null, februaryReading: null, readingYear: null, fallReading: null, scienceCountStatus: null, levyStatus: null, mobilityReviewed: false,
    history: measures.map(g => ({goal: g.id, role: g.role, date: january, ...initial[g.id], nextAction: ""}))};
}

function readPracticeRecord(text) {
  const data = JSON.parse(text);
  if (!data || data.version !== 1 || !Array.isArray(data.history)
    || !phases[data.selected]?.includes(data.checkpoint)
    || !validDate(data.asOf)) {
    throw new Error("Choose a valid version 1 practice record.");
  }
  const history = data.history.map(entry => {
    const goal = measures.find(g => g.id === entry?.goal);
    if (!goal || entry.role !== goal.role || !phases[goal.id].includes(entry.date)
      || !["value", "total"].every(key => entry[key] === null || Number.isSafeInteger(entry[key]))
      || !stringFields.every(key => typeof entry[key] === "string")
      || !flagFields.every(key => typeof entry[key] === "boolean")) {
      throw new Error("A saved check has an invalid goal, date or value.");
    }
    return Object.fromEntries(["goal", "role", "date", "value", "total", ...stringFields, ...flagFields]
      .map(key => [key, entry[key]]));
  });
  if (!measures.every(g => history.some(e => e.goal === g.id && e.date === january))) {
    throw new Error("The practice record is missing a starting checkpoint.");
  }
  const boardDecision = readBoardDecision(data.boardDecision);
  const september = readAccessReport(data.accessReport, boardDecision);
  const october = readOctoberAccess(data.octoberAccess, september);
  const november = readNovemberAccess(data.novemberAccess, october);
  const december = readDecemberReading(data.decemberReading, november);
  const januaryCheck = readJanuaryReading(data.januaryReading, december);
  const february = readFebruaryReading(data.februaryReading, januaryCheck);
  const year = readReadingYear(data.readingYear, february);
  return {version: 1, asOf: data.asOf, selected: data.selected, checkpoint: data.checkpoint, history, siac: readSiac(data.siac), packetReview: readPacketReview(data.packetReview), boardDecision, accessReport: september, octoberAccess: october, novemberAccess: november, decemberReading: december, januaryReading: januaryCheck, februaryReading: february, readingYear: year, fallReading: readFallReading(data.fallReading, year), scienceCountStatus: readScienceCountStatus(data.scienceCountStatus), levyStatus: readLevyStatus(data.levyStatus), mobilityReviewed: data.mobilityReviewed === true};
}

function validDate(date) {
  if (typeof date !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(date)) return false;
  const parsed = new Date(date + "T00:00:00Z");
  return Number.isFinite(parsed.valueOf()) && parsed.toISOString().slice(0, 10) === date;
}

function latest(history, goal, date) {
  return history.findLast(entry => entry.goal === goal && entry.date === date);
}

function verifiedResult(update, goal) {
  return Number.isSafeInteger(update.value) && Number.isSafeInteger(update.total)
    && update.value >= 0 && update.value <= update.total && update.total === goal.size
    && update.comparable && update.reviewed && Boolean(update.source?.trim());
}

function viewRecord(record) {
  return Object.fromEntries(measures.map(goal => {
    const [first, second] = phases[goal.id];
    const original = latest(record.history, goal.id, first);
    const followup = second <= record.asOf && latest(record.history, goal.id, second);
    return [goal.id, {...original, followup: followup && verifiedResult(followup, goal) ? followup.source : "",
      pendingFollowup: followup && !verifiedResult(followup, goal) ? followup : null,
      latestVerified: followup && verifiedResult(followup, goal) ? followup : null}];
  }));
}

function runChecks(updates, asOf) {
  const alerts = [];
  const rows = [];
  for (const goal of measures) {
    const update = updates[goal.id] || {};
    const add = (kind, evidence, due, owner = goal.role) =>
      alerts.push({id: goal.id + ":" + kind, goal: goal.id, kind, owner, due, evidence});
    const valid = Number.isInteger(update.value) && Number.isInteger(update.total)
      && update.total > 0 && update.value >= 0 && update.value <= update.total;
    const comparable = update.comparable && update.total === goal.size;
    const verified = verifiedResult(update, goal);
    if (goal.start == null || update.startMissing) add("Starting number needed", "Confirm the starting report and which group it counts.", january, "Data Analyst");
    if (!valid || !update.source?.trim()) add("Result or source needed", "Bring valid group counts and the source reference.", january);
    if (valid && !comparable) add("Check comparability", "Confirm the measure, group and a suitable checkpoint before judging progress.", january, "Data Analyst");
    if (valid && comparable && update.source?.trim() && !update.reviewed) add("Review needed", "Check the submitted result against the source.", january, goal.parent ? "Principal" : "Superintendent");
    const next = nextReport[goal.id] || march;
    if (verified && update.value < goal.check && !update.followup?.trim()) add("Checkpoint missed", "Record the response and bring a comparable result.", next);
    if (goal.id === "CLASS-READ-01" && verified && update.value < goal.check && !update.followup?.trim()) {
      add("Principal handoff", "Arrange time for earlier word practice and review the class follow-up.", march, "Principal");
    }
    if (update.pendingFollowup) add("Follow-up review needed", "Check the next result, source and group before closing the follow-up.", next, goal.parent ? "Principal" : "Superintendent");
    if (asOf > next && !update.followup?.trim()) add("Follow-up overdue", "Bring the next result or record why it is still missing.", next);
    if (!goal.parent) rows.push({goal, verified: Boolean(update.latestVerified) || verified, update: update.latestVerified || update, next});
  }
  return {alerts, rows};
}

function rootFor(goal) {
  return goal.parent ? rootFor(goals.find(g => g.id === goal.parent)) : goal.id;
}

const mobilityExample = [
  "Roster changes · PRACTICE-MOBILITY · Separate fictional group",
  "Spring result: 13 of 17 tested met the mark. All 17 eligible students took the check.",
  "Same students: 11 of 15 met the mark in fall and 13 of 15 in spring.",
  "Roster: 20 in fall, 5 left, 2 joined, and 0 of the 17 remaining students lacked a spring score. The two new students had no fall score for this group.",
  "Next: Give new students an entry check and use the results to plan support."
].join("\n");

function boardPacketDraft(record) {
  const {rows} = runChecks(viewRecord(record), record.asOf);
  const guide = "https://github.com/rubelw/dcg_goal_alignment/blob/main/analysis/guides/2027-28-start/";
  const forms = guide + "board-packet-forms.md";
  const calendar = "https://github.com/rubelw/dcg_goal_alignment/blob/main/analysis/examples/board-calendar/";
  const sections = rows.map(({goal, verified, update, next}) => {
    const result = verified
      ? update.value + " of " + update.total + " (" + update.date + ")" +
        (update.date === january ? " against a checkpoint of " + goal.check + " of " + goal.size : "")
      : "Pending verification";
    const lines = [
      goal.id + " · " + goal.label,
      "June target: " + goal.target + " of " + goal.size + ".",
      "District result: " + result + ".",
      "Recorded staff response: " + goal.response,
      "Board request: " + goal.action + ". Next report: Superintendent · " + next + "."
    ];
    if (verified) {
      const originalSource = goal.id === "DEMO-READ-01" ? readingPath : sourcePath;
      const originalResult = update.date === january && update.value === goal.result && update.source === originalSource;
      lines.push(originalResult ? "Practice source: " + (goal.id === "DEMO-READ-01"
        ? guide + "tutorial-practice-records.md#reading--demo-read-01"
        : forms + "#three-priority-practice-packet") : "Checked source reference: see the saved practice record.");
    }
    if (verified && update.date === january && update.value < goal.check) {
      lines.push("Sample progress attachment: " + forms + "#january-21-2028--progress-packet");
    }
    if (goal.id === "PRACTICE-ACCESS-01") {
      lines.push("Proposed action. Vote pending.", "Decision sheet: " + forms + "#decision-sheet-for-the-ride-trial");
    }
    return lines.join("\n");
  });
  const science = record.siac["REC-SCI-01"];
  const completed = science.actionStatus === "Completed in June 2029";
  return [
    "BOARD PACKET DRAFT · FICTIONAL PRACTICE",
    "Check date: " + record.asOf + ". Superintendent review before sharing.",
    ...sections,
    ...(record.accessReport?.reviewed ? [[
      "September access update · DEMO-READ-01 · " + accessReport.boardDate,
      accessSummary() + " " + accessReport.barrier,
      "A-ACCESS: Completed after Superintendent review of the September 15 report.",
      (record.octoberAccess?.reviewed ? "The October update below records the result of the next check."
        : "September handoff: " + accessReport.next.owner + " brings updated access counts by " + accessReport.next.due + "."),
      "Board request: Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.octoberAccess?.reviewed ? [[
      "October access update · DEMO-READ-01 · " + octoberAccess.boardDate,
      octoberBoardUpdate(),
      "A-ACCESS-NEXT: Completed after Superintendent review of the October 13 report.",
      (record.novemberAccess?.reviewed ? "See the November closeout below." : "Staff follow-up: " + octoberAccess.next.id + "."),
      "Board request: Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.novemberAccess?.reviewed ? [[
      "November access update · DEMO-READ-01 · " + novemberAccess.boardDate,
      novemberBoardUpdate(),
      novemberAccess.id + ": Completed after Superintendent review of the November 10 report. No open action in this access series.",
      "Board request: Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.decemberReading?.reviewed ? [[
      "December reading checkpoint · DEMO-READ-01 · " + decemberReading.boardDate,
      decemberReadingSummary(),
      "Evidence: " + decemberReading.source + " (" + decemberReading.date + ").",
      "November access: " + accessSummary(novemberAccess) + " Access action closed.",
      (record.januaryReading?.reviewed ? "See the January closeout below." : "Reading follow-up: " + decemberReading.id + "."),
      "Board request: Ask what changed and receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.januaryReading?.reviewed ? [[
      "January reading update · DEMO-READ-01 · " + januaryReading.boardDate,
      januaryReadingSummary(),
      "Evidence: " + januaryReading.source + " (" + januaryReading.date + ").",
      decemberReading.id + ": Complete. " + (record.februaryReading?.reviewed
        ? "See the February closeout below." : "Open reading action: " + januaryReading.id + "."),
      "Board question: How will we know the gains last? Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.februaryReading?.reviewed ? [[
      "February reading closeout · DEMO-READ-01 · " + februaryReading.boardDate,
      februaryReadingSummary(),
      "Evidence: " + februaryReading.source + " (" + februaryReading.date + ").",
      "November access: " + accessSummary(novemberAccess),
      januaryReading.id + ": Complete. Next check is part of regular reporting.",
      "Board request: Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(readingYearStages.indexOf(record.readingYear) >= 2 ? [[
      readingYearSummary(),
      ...(record.readingYear === "decision"
        ? ["Recorded motion: " + readingYear.motion, readingYear.vote, "READ-2029-NEXT · Superintendent · " + readingYear.next.due + " · " + readingYear.next.evidence + (record.fallReading === "reviewed" ? " · Complete" : "")]
        : ["Vote pending."])
    ].join("\n")] : []),
    ...(record.fallReading === "reviewed" ? [[
      "October 19, 2029 reading update · DEMO-READ-01 · FICTIONAL PRACTICE",
      fallReadingSummary(),
      "READ-2029-NEXT: Complete. January is the next regular report.",
      "Board request: Receive the update. No vote requested."
    ].join("\n")] : []),
    ...(record.scienceCountStatus ? [scienceCountBoardUpdate(record.scienceCountStatus)] : []),
    ...(record.levyStatus ? [levyBoardUpdate(record.levyStatus)] : []),
    ...(record.mobilityReviewed ? [mobilityExample] : []),
    [
      "SIAC context · Separate fictional science case",
      "REC-SCI-01: Staff added participation and makeup access to the reporting plan. The Board requested both reports in the recorded 7–0 decision. The recommendation closed after the committee report-back.",
      "SCI-04: Separate trial. " + (completed ? "Completed in June 2029." : "Open at the November 2028 checkpoint. The June disposition is in the linked record."),
      "Recommendation and report-back: " + calendar + "siac-example.md#recurring-science-case--rec-sci-01",
      "Trial record: " + calendar + "06-june/README.md#june-2029-makeup-review--sci-04"
    ].join("\n")
  ].join("\n\n");
}

function readPacketReview(value) {
  if (value == null) return null;
  if (value.role !== "Superintendent" || !validDate(value.date)
    || typeof value.draft !== "string" || typeof value.inputs !== "string") {
    throw new Error("Invalid packet review record.");
  }
  return {role: value.role, date: value.date, draft: value.draft, inputs: value.inputs};
}

function packetInputs(record) {
  const district = new Set(goals.filter(goal => !goal.parent).map(goal => goal.id));
  return JSON.stringify({
    checks: record.history.filter(entry => district.has(entry.goal) && entry.date <= record.asOf)
      .map(entry => Object.fromEntries(["goal", "role", "date", "value", "total", ...stringFields, ...flagFields]
        .map(key => [key, entry[key]]))),
    ...(record.accessReport ? {access: record.accessReport} : {}),
    siac: siacExamples.map(({id}) => siacFields.map(key => record.siac[id][key]))
  });
}

function packetReviewState(record) {
  const review = record.packetReview;
  if (!review) return "Needs review · No review saved";
  const current = packetInputs(record);
  if (review.draft === boardPacketDraft(record) && review.inputs === current) {
    return "Reviewed · " + review.role + " · " + review.date;
  }
  let reason = "Packet text changed";
  if (review.inputs !== current) {
    try {
      const old = JSON.parse(review.inputs);
      const now = JSON.parse(current);
      const changed = goals.filter(g => !g.parent &&
        JSON.stringify(old.checks.filter(e => e.goal === g.id)) !==
        JSON.stringify(now.checks.filter(e => e.goal === g.id))).map(g => g.id);
      siacExamples.forEach(({id}, i) => {
        if (JSON.stringify(old.siac[i]) !== JSON.stringify(now.siac[i])) changed.push(id);
      });
      if (JSON.stringify(old.access) !== JSON.stringify(now.access)) changed.push(accessReport.id);
      if (changed.length) reason = "Changed: " + changed.join(", ");
    } catch {
      reason = "Review evidence changed";
    }
  }
  return "Needs review · " + reason + " · Last review " + review.date;
}

function savePacketReview(record, date, draft) {
  if (!validDate(date) || draft !== boardPacketDraft(record)) {
    throw new Error("Open the current draft and enter a valid review date.");
  }
  return {role: "Superintendent", date, draft, inputs: packetInputs(record)};
}

function packetAttention(record) {
  const {rows, alerts} = runChecks(viewRecord(record), record.asOf);
  const district = new Set(rows.map(({goal}) => goal.id));
  return [
    ...rows.filter(row => !row.verified).map(({goal}) => goal.id + " · Pending verification"),
    ...alerts.filter(a => district.has(a.goal) && ["Result or source needed", "Follow-up review needed",
      "Check comparability"].includes(a.kind)).map(a => a.goal + " · " + a.kind + ". " + a.evidence),
    "PRACTICE-ACCESS-01 · Confirm the proposed ride-trial decision sheet. Use the meeting record for any decision."
  ];
}

function fallClassroomCheck(asOf) {
  if (asOf >= "2027-09-24") return "Class target agreed on. Aim for 16 of the starting 20 by June 16. Principal protects practice time.";
  if (asOf >= "2027-09-22") return "Ready to agree. Starting check: 12 of 20. Teacher and principal meet September 24.";
  if (asOf > "2027-09-17") return "Starting check overdue. Teacher completes the makeup by September 22.";
  return "Pending starting check. Teacher checks the class by September 17.";
}

if (typeof module !== "undefined") module.exports = {fallClassroomCheck, goals, seed, runChecks, rootFor, practiceRecord, readPracticeRecord, viewRecord, latest, phases, siacExamples, boardPacketDraft, packetReviewState, savePacketReview, packetAttention, readingDecision, recordReadingDecision, decisionFollowup, accessReport, accessSummary};
