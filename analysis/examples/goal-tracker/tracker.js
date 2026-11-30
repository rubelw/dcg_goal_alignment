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

function practiceRecord() {
  const initial = seed();
  return {version: 1, asOf: january, selected: "DEMO-READ-01", checkpoint: january,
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
  return {version: 1, asOf: data.asOf, selected: data.selected, checkpoint: data.checkpoint, history};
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

if (typeof module !== "undefined") module.exports = {goals, seed, runChecks, rootFor, practiceRecord, readPracticeRecord, viewRecord, latest, phases};
