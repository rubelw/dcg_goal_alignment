(() => {
  const data = JSON.parse(document.querySelector("#workload-map-register").textContent);
  const reviewed = JSON.parse(document.querySelector("#workload-recurring-data").textContent);
  const workloadModel = JSON.parse(document.querySelector("#workload-map-model").textContent);
  const workflowBase = JSON.parse(document.querySelector("#workload-workflow-base").textContent);
  const sourceBase = "https://github.com/rubelw/dcg_goal_alignment/blob/main/sources/dcg/job-descriptions/2026-12-12/";
  const get = id => document.getElementById(id);
  const weekInput = get("recurring-week");
  const roleInput = get("recurring-role");
  const dutyList = get("recurring-duties");
  const scheduledInput = get("recurring-scheduled");
  const availableInput = get("recurring-available");
  const completeInput = get("recurring-complete");
  const chart = get("recurring-chart");
  const showSamples = get("recurring-show-samples");
  const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});
  const dayMs = 86400000;
  const cadences = {
    unknown: "Frequency unverified", workday: "Each scheduled weekday",
    daily: "Every calendar day", weekly: "Weekly", fortnight: "Every two weeks",
    twiceMonthly: "Twice a month", monthly: "Monthly", twoMonths: "Every two months",
    quarterly: "Quarterly", semiannual: "Twice a year", annual: "Annually", event: "Event-triggered",
  };
  const scopes = {unknown: "Overlap unverified", included: "Already in scheduled work", extra: "Outside scheduled work"};
  const monthIntervals = {monthly: 1, twiceMonthly: 1, twoMonths: 2, quarterly: 3, semiannual: 6, annual: 12};
  const planning = new Map();
  const overrides = new Map();
  const dutiesByRole = new Map();

  // These phrases describe recurrence or a trigger, rather than the deadline to respond.
  const cadencePhrases = [
    [/\b(?:each school day|daily attendance|daily pre-trip|every school day)\b/i, "workday"],
    [/\b(?:every other week|every two weeks)\b/i, "fortnight"],
    [/\b(?:twice (?:a|each|per) month)\b/i, "twiceMonthly"],
    [/\b(?:every two months)\b/i, "twoMonths"],
    [/\b(?:monthly (?:payroll|report|meeting)|each month|every month)\b/i, "monthly"],
    [/\b(?:quarterly|each quarter)\b/i, "quarterly"],
    [/\b(?:semiannual(?:ly)?|every six months)\b/i, "semiannual"],
    [/\b(?:annually|yearly|each school year|once a year|each year)\b/i, "annual"],
    [/\b(?:weekly|each week|every week)\b/i, "weekly"],
    [/^(?:if |when |upon )|\b(?:when a .* (?:occurs|comes in|is received)|if a .* occurs)\b/i, "event"],
  ];

  function sourceCadence(duty) {
    if (duty.stale || /\b(?:at least |twice |three times |four times )each (?:school )?year\b/i.test(duty.task)) return "unknown";
    return cadencePhrases.find(([pattern]) => pattern.test(duty.task))?.[1] ?? "unknown";
  }

  function sampleDuration(duty) {
    if (duty.stale || duty.crossReference) return null;
    if (duty.sampleHours != null) return duty.sampleHours;
    if (duty.planned) return workloadModel.hours_per_additional_task_check;
    return workloadModel.hours_per_sample_duty[duty.category] ?? null;
  }

  const key = duty => `${duty.workflow ?? ""}|${duty.task.trim().toLowerCase()}`;
  for (const role of data.roles) {
    roleInput.add(new Option(role, role));
    const duties = new Map();
    for (const duty of data.duties) {
      if (duty.roles.includes(role) || (role === "High school principal" && duty.roles.includes("Building principal"))) {
        duties.set(key(duty), {...duty, cadence: sourceCadence(duty), scope: "unknown"});
      }
    }
    for (const evidence of reviewed.filter(entry => entry.role === role
      || (role === "High school principal" && entry.role === "Building principal"))) {
      const id = key(evidence);
      if (!duties.get(id)?.stale) duties.set(id, {...duties.get(id), ...evidence});
    }
    for (const task of [...data.tasks, ...data.gaps].filter(entry => entry.roles.includes(role))) {
      const duty = {task: task.task ?? task.title, cadence: "event", scope: "unknown",
        timing: task.when ?? "After the proposed evidence check is assigned.",
        ownership: "Rollout or gap entry. Confirm status and each role’s share before counting it.",
        planned: true};
      duties.set(`proposal|${task.id}`, duty);
    }
    dutiesByRole.set(role, duties);
  }

  const iso = value => new Date(value).toISOString().slice(0, 10);
  const mondayOf = value => {
    const day = new Date(value).getUTCDay();
    return value - ((day + 6) % 7) * dayMs;
  };
  const current = new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/Chicago", year: "numeric", month: "2-digit", day: "2-digit",
  }).formatToParts();
  const date = Object.fromEntries(current.map(({type, value}) => [type, value]));
  let selectedWeek = iso(mondayOf(Date.parse(`${date.year}-${date.month}-${date.day}`)));
  weekInput.value = selectedWeek;

  const weekStart = () => Date.parse(selectedWeek);
  const weekKey = role => JSON.stringify([role, iso(weekStart())]);
  const dutyKey = (role, dutyId) => JSON.stringify([role, dutyId]);
  const countKey = (role, dutyId) => JSON.stringify([weekKey(role), dutyId]);
  const valueOf = field => field.validity.valid && field.value !== "" ? field.valueAsNumber : null;

  function occurrenceCount(rule, start, entered) {
    if (entered !== undefined) return entered;
    const anchor = Date.parse(rule.anchor);
    const second = Date.parse(rule.second);
    if (!Number.isFinite(anchor) || ["unknown", "event"].includes(rule.cadence)) return null;
    if (rule.cadence === "twiceMonthly" && !Number.isFinite(second)) return null;
    const end = rule.end ? Date.parse(rule.end) : Infinity;
    let count = 0;
    for (let offset = 0; offset < 7; offset += 1) {
      const time = start + offset * dayMs;
      if (time < anchor || time > end) continue;
      const day = new Date(time);
      const distance = (time - anchor) / dayMs;
      const matches = origin => {
        if (time < origin) return false;
        const first = new Date(origin);
        const months = (day.getUTCFullYear() - first.getUTCFullYear()) * 12 + day.getUTCMonth() - first.getUTCMonth();
        const last = new Date(Date.UTC(day.getUTCFullYear(), day.getUTCMonth() + 1, 0)).getUTCDate();
        return months % monthIntervals[rule.cadence] === 0
          && day.getUTCDate() === Math.min(first.getUTCDate(), last);
      };
      const occurs = rule.cadence === "daily"
        || (rule.cadence === "workday" && day.getUTCDay() >= 1 && day.getUTCDay() <= 5)
        || (rule.cadence === "weekly" && distance % 7 === 0)
        || (rule.cadence === "fortnight" && distance % 14 === 0)
        || (monthIntervals[rule.cadence] && (matches(anchor)
          || (rule.cadence === "twiceMonthly" && matches(second))));
      if (occurs) count += 1;
    }
    return count;
  }

  function stateFor(role) {
    const inputs = planning.get(weekKey(role)) ?? {};
    let extra = 0;
    let missing = 0;
    let hasTimedDuty = false;
    let estimated = 0;
    for (const [id, duty] of dutiesByRole.get(role)) {
      if (duty.crossReference) continue;
      const rule = rules.get(dutyKey(role, id)) ?? duty;
      const count = occurrenceCount(rule, weekStart(), overrides.get(countKey(role, id)));
      if (count === 0 || rule.scope === "included") continue;
      if (count === null || rule.scope !== "extra" || rule.hours == null || rule.estimatedHours) {
        missing += 1;
        const sampleHours = sampleDuration(duty);
        if (count !== null && rule.scope === "extra" && (rule.hours == null || rule.estimatedHours) && sampleHours !== null) {
          estimated += count * (rule.hours ?? sampleHours);
        }
      } else {
        extra += count * rule.hours;
        hasTimedDuty = true;
      }
    }
    const known = (inputs.scheduled ?? 0) + extra;
    const over = inputs.available != null && known > inputs.available;
    const complete = inputs.available != null && inputs.scheduled != null && inputs.complete && !missing;
    const hasHours = inputs.scheduled != null || hasTimedDuty;
    const sample = showSamples.checked && !hasHours && !estimated ? weeklyWorkloadSamples.get(role) : null;
    const reference = sample ? (sample.mapped + sample.extra) / 40 : null;
    return {...inputs, extra, missing, known, hasHours, reference, estimated, status: over ? "over" : complete ? (known === inputs.available ? "at" : "spare") : "open"};
  }

  const rules = new Map();
  function listItem() {
    return document.createElement("li");
  }

  function renderChart() {
    const results = data.roles.map(role => ({role, ...stateFor(role)}));
    const maximum = Math.ceil(Math.max(1, ...results.map(row => Math.max(row.known + row.estimated, row.available ?? 0, row.reference ?? 0))));
    get("recurring-axis").replaceChildren(...[0, maximum / 2, maximum].map(hours => {
      const tick = document.createElement("span");
      tick.textContent = `${numbers.format(hours)} h`;
      return tick;
    }));
    const unverified = results.filter(row => row.status === "open").length;
    get("recurring-summary").textContent = unverified === results.length
      ? `Week of ${iso(weekStart())} · Capacity unverified for all ${results.length} roles`
      : `Week of ${iso(weekStart())} · ${results.filter(row => row.status === "over").length} over capacity · ${results.filter(row => row.status === "spare").length} with possible spare time · ${results.filter(row => row.status === "at").length} at capacity · ${unverified} unverified`;
    chart.replaceChildren(...results.map(row => {
      const entry = listItem();
      entry.dataset.state = row.status;
      const select = document.createElement("button");
      select.type = "button";
      select.textContent = row.role;
      select.addEventListener("click", () => {
        roleInput.value = row.role;
        renderRole();
        roleInput.focus();
      });
      const label = document.createElement("p");
      const status = {
        open: "Capacity unverified", over: `At least ${numbers.format(row.known - row.available)} hours over`,
        spare: `${numbers.format(row.available - row.known)} hours of possible spare time`, at: "At capacity",
      }[row.status];
      const workload = row.hasHours ? `${numbers.format(row.known)} known hours` : "Work hours unverified";
      const missing = row.missing === 1 ? "1 duty needs inputs" : `${row.missing} duties need inputs`;
      const reference = row.reference === null ? "" : ` · ${numbers.format(row.reference)} reference hours`;
      const estimated = row.estimated ? ` · ${numbers.format(row.estimated)} estimated extra hours awaiting confirmation` : "";
      label.textContent = `${status} · ${workload} · ${row.available == null ? "available time unverified" : `${numbers.format(row.available)} available hours`} · ${missing}${reference}${estimated}`;
      const track = document.createElement("div");
      track.className = "recurring-track";
      track.setAttribute("aria-hidden", "true");
      for (const hours of [row.scheduled ?? 0, row.extra]) {
        const bar = document.createElement("span");
        bar.style.width = `${hours / maximum * 100}%`;
        track.append(bar);
      }
      if (row.reference !== null || row.estimated) {
        const referenceBar = document.createElement("span");
        referenceBar.className = "recurring-reference";
        referenceBar.style.width = `${(row.reference ?? row.estimated) / maximum * 100}%`;
        track.append(referenceBar);
      }
      if (row.available != null) {
        const line = document.createElement("i");
        line.style.left = `${row.available / maximum * 100}%`;
        track.append(line);
      }
      entry.append(select, track, label);
      return entry;
    }));
  }

  function field(parent, labelText, type, value, change, options) {
    const label = document.createElement("label");
    label.textContent = labelText + " ";
    const input = document.createElement(options ? "select" : "input");
    if (options) for (const [key, text] of Object.entries(options)) input.add(new Option(text, key));
    if (!options) input.type = type;
    if (type === "number") {
      input.min = "0";
      input.step = "any";
    }
    input.value = value ?? "";
    input.addEventListener(type === "number" ? "input" : "change", () => {
      change(type === "number" ? valueOf(input) : input.value);
      renderChart();
    });
    label.append(input);
    parent.append(label);
    return input;
  }

  const scheduleEvidence = {
    "Building principal": ["principal.pdf#page=1", "The job description lists a 12-month work year and work shares. It does not state weekly hours or time left after regular assignments."],
    "High school principal": ["principal.pdf#page=1", "The general Principal description gives a 12-month work year. Confirm the high school assignment and schedule."],
    "Teacher": ["teacher.pdf#page=1", "The description gives a 10-month work year and daily duties. Use the contract and building schedule to check available time."],
    "Bus driver": ["bus-driver.pdf#page=1", "The job description gives a nine-month work year. The employee handbook leaves actual hours to the assigned route. Compare the selected week with the route assignment and account for extra trips separately."],
    "Activities director": ["director-of-activities.pdf#page=1", "The description gives a 12-month work year. Confirm event coverage and any time off against this week’s schedule."],
    "Transportation director": ["director-of-transportation.pdf#page=1", "The description gives a 12-month work year and shares across duties. Use the role’s actual weekly schedule."],
    "Director of Student Services": ["director-of-student-services.pdf#page=1", "The description gives program responsibilities and some frequencies. A posted duration or available weekly budget is still needed."],
  };

  // These are regular-week planning scenarios. Actual assignments and exceptions need confirmation.
  const scheduleScenarios = new Map([
    ["Building principal", {
      available: 40, scheduled: 40,
      basis: "The example assumes five 8-hour days and uses DCG's published duty shares. Actual weekly hours are unverified.",
    }],
    ["Teacher", {
      available: 38, scheduled: 38,
      basis: "Five regular days × (8 hours less 24 minutes of duty-free lunch).",
    }],
    ["Bus driver", {
      available: 17.5, scheduled: 17.5,
      basis: "The posting gives 3–4 hours a day for a regular route. Five assigned days would be 15–20 hours. This example uses the midpoint and excludes trips, training and other assignments.",
      source: "https://www.applitrack.com/dcg/OnlineApp/JobPostings/view.asp?AppliTrackJobId=2517&AppliTrackLayoutMode=detail&AppliTrackViewPosting=1&all=1%3D&category=Technology%3D",
      sourceLabel: "DCG regular-route posting #2517",
    }],
    ["Substitute", {
      available: 40, scheduled: 40,
      basis: "Full-day classroom substitute example only. The saved 2026–27 handbook (PDF p. 10) gives eight hours on site per full day. This example assumes five accepted full-day assignments and availability for those same blocks. Check the handbook in use and the actual bookings before confirming.",
    }],
    ["Classroom staff", {
      available: 35, scheduled: 35,
      basis: "Iowa comparison for one full-day classroom paraeducator. Davenport posted seven hours per day. This example assumes five assigned days and availability for those blocks. DCG hours are unverified.",
    }],
    ["Facilities staff", {
      available: 40, scheduled: 40,
      basis: "Iowa comparison for one full-time custodian. Davenport posted eight hours per day. This example assumes five assigned shifts and availability for those blocks. Check the DCG shift and any extra coverage.",
    }],
    ["School nutrition staff", {
      available: 30, scheduled: 30,
      basis: "Iowa comparison for one school cook. Clinton posted six hours per day. This example assumes five meal-service shifts and availability for those blocks. DCG hours are unverified.",
    }],
    ["School office staff", {
      available: 40, scheduled: 40,
      basis: "Iowa comparison for one school secretary. Cedar Rapids posted eight hours per day. This example assumes five assigned days and availability for those blocks. Check the DCG office schedule.",
    }],
    ["School nurse", {
      available: 35, scheduled: 35,
      basis: "Iowa comparison for one school nursing assignment. Central Lyon's 2021–22 proposed agreement used 35 on-site hours per week. This example assumes availability for those same hours. Check the DCG contract and building coverage.",
    }],
    ["School counselor", {
      available: 40, scheduled: 40,
      basis: "Iowa comparison for one full-time elementary counseling assignment. Bettendorf posted eight hours per day for a long-term guest counselor. This example assumes five assigned days and availability for those blocks. DCG hours are unverified.",
    }],
    ["Business Office", {
      available: 40, scheduled: 40,
      basis: "Iowa comparison for one accounts payable and inventory clerk. Ankeny posted 40 hours per week. This example assumes availability for those same hours. Use the same one-person scope for the DCG comparison.",
    }],
    ["School health staff", {
      available: 35, scheduled: 35,
      basis: "Iowa comparison for one health paraeducator. Davenport's agreement packet describes a seven-hour day. This example assumes five assigned days and availability for those blocks. Check DCG coverage and training separately.",
    }],
    ["Transportation staff", {
      available: 40, scheduled: 40,
      basis: "Iowa comparison for one full-time fleet maintenance specialist. Ballard posted 40 hours per week. This example assumes availability for those same hours. Check the actual DCG assignment and any extra coverage.",
    }],
    ["Activities director", {
      available: 15, scheduled: 15, exampleScope: "part-time athletics",
      basis: "Tri-State Christian School in Iowa posted about 15 hours per week for part-time athletic direction in 2024–25. This example covers only that kind of assignment. DCG's wider activities role and evening or weekend coverage need their own schedule.",
    }],
    ["Transportation director", {
      available: 40, scheduled: 40,
      basis: "Pekin's May 2020 hiring recommendation specified eight hours per day, five days per week. This Iowa comparison assumes availability for those same blocks. Check DCG route coverage, on-call duties and time off separately.",
    }],
    ["Activities office", {
      available: 40, scheduled: 40, exampleScope: "shared office support",
      basis: "Carroll's approved personnel report described one assistant shared by the activities director and assistant high school principal, at eight hours a day. This assumes five shifts across both assignments. Enter only the DCG share if comparing activities office duties alone.",
    }],
    ["Teacher-librarian", {
      available: 20, scheduled: 20, exampleScope: "single-site library",
      basis: "The 2021–22 Iowa School Library Study reports average hours by enrollment group ranging from 9.7 to 26.5 per site each week. This example uses a rounded 20-hour block at one site. Include other schools or teaching duties only if they belong in the same comparison.",
    }],
    ["Director of Student Services", {
      available: 40, scheduled: 40,
      basis: "Lansing School District in Michigan posted 40 hours per week for a senior director of student services. This example assumes those hours are available for the same assignment. Check the local schedule and caseload.",
    }],
    ["Payroll lead", {
      available: 40, scheduled: 40,
      basis: "San Diego Unified in California posted 40 hours per week for a lead payroll specialist. This example assumes availability for the same work block. Check the DCG assignment and any extra payroll deadlines.",
    }],
    ["Substitute coordinator", {
      available: 37.5, scheduled: 37.5,
      basis: "Burleson Independent School District in Texas lists 37.5 hours per week for a dedicated coordinator. Check how much of the DCG assignment is available for substitute coordination if the role is shared.",
    }],
    ["Truancy officer", {
      available: 34, scheduled: 34,
      basis: "Governor Wentworth Regional School District in New Hampshire posted 34 hours per week when school is in session. This example assumes a dedicated officer. Check whether DCG assigns these duties within another role's schedule.",
    }],
    ["Volunteer coordinator", {
      available: 15, scheduled: 15, exampleScope: "volunteer coordination",
      basis: "Osseo Area Schools in Minnesota posted three hours per day for volunteer coordination plus separate clerical time. This example uses five coordination blocks and availability for those blocks. Check DCG's actual assignment.",
    }],
    ["Alternative Education Team", {
      available: 6, scheduled: 6, exampleScope: "one credit recovery coordinator",
      basis: "North St. Paul–Maplewood–Oakdale schools in Minnesota posted four 90-minute after-school sessions for one site coordinator. Count this block for one person. Add separately scheduled planning or other staff time only if it belongs in the comparison.",
    }],
    ["Board secretary", {
      available: 25, scheduled: 25,
      basis: "Poudre School District in Colorado posted a 20–30-hour average week for its board secretary. This uses the midpoint. Confirm the week's agenda, meeting and minutes work and any duties shared with another position.",
    }],
    ["Camp director", {
      available: 40, scheduled: 40, exampleScope: "active summer camp week",
      basis: "Plaistow, New Hampshire, lists 40 hours per week during its school-age summer day camp. Use this comparison for one active camp week. Planning and training before camp need their own schedule.",
    }],
    ["Director of Human Resources", {
      available: 40, scheduled: 40,
      basis: "Lexington Public Schools in Massachusetts posted a 40-hour week for the Human Resources director. Check DCG staffing, meeting coverage and time off.",
    }],
    ["Director of Teaching and Learning", {
      available: 40, scheduled: 40,
      basis: "Northampton Public Schools in Massachusetts posted a 40-hour Monday–Friday week for its Director of Teaching and Learning. Check the equivalent assignment and any evening commitments at DCG.",
    }],
    ["District assessment coordinator", {
      available: 40, scheduled: 40,
      basis: "Wenatchee Public Schools in Washington posted an eight-hour day for its district assessment coordinator. This example assumes five assigned days. Confirm whether DCG assigns this work as part of another job and check peak testing weeks.",
    }],
    ["District records staff", {
      available: 40, scheduled: 40, exampleScope: "one student registrar",
      basis: "West Ottawa Public Schools in Michigan posted a 40-hour week for one middle school registrar handling student records and attendance. Compare the same one-person scope at DCG.",
    }],
    ["Event supervisor", {
      available: 3.5, scheduled: 3.5, exampleScope: "one event",
      basis: "New Berlin School District 16 in Illinois guarantees pay for 3.5 hours for an event supervisor. This example assumes one booked event and uses that size of time block. Confirm actual setup, coverage and closeout hours.",
    }],
    ["High school principal", {
      available: 40, scheduled: 40,
      basis: "Sanborn Regional School District in New Hampshire lists a 40-hour minimum for administrators, including principals. This example assumes a 40-hour block and availability for it. Check DCG's assigned schedule, including evening events.",
    }],
    ["Program staff", {
      available: 17.5, scheduled: 17.5, exampleScope: "one after-school assistant",
      basis: "The Metro Elementary aftercare posting lists five 3.5-hour after-school shifts for one assistant. Check DCG's operating days and assignment before confirming.",
    }],
    ["Superintendent’s office", {
      available: 40, scheduled: 40, exampleScope: "one administrative assistant",
      basis: "Monroe-Gregg School District in Indiana lists 40 hours per week for one administrative assistant to the superintendent. Confirm the same one-person scope and any extra board meeting work at DCG.",
    }],
    ["Technology director", {
      available: 40, scheduled: 40, exampleScope: "instructional technology director",
      basis: "Gwinnett County Public Schools in Georgia lists 40 standard hours for its Director of Instructional Technology Solutions. This sample covers a comparable leadership assignment. Check DCG infrastructure and on-call coverage separately.",
    }],
    ["Administrator", {
      available: 40, scheduled: 40, exampleScope: "one full-time administrator",
      basis: "Sanborn Regional School District in New Hampshire lists a 40-hour minimum workweek for administrators. This example uses that minimum for one person. Confirm DCG's assignment and any hours outside that block.",
    }],
    ["Associate Superintendent", {
      available: 40, scheduled: 40,
      basis: "The Archdiocese of Omaha in Nebraska posted 40 hours per week for an Associate Superintendent of Career and Technical Education. This compares one instructional leadership assignment. Check DCG's work blocks and evening commitments.",
    }],
    ["Board member", {
      available: 6, scheduled: 6, exampleScope: "one member’s Board service",
      basis: "Tukwila School District in Washington estimates six hours per week for one Board member. This example assumes the member sets aside that time. Confirm the week's meetings, preparation and other commitments.",
    }],
    ["Classified employee", {
      available: 10, scheduled: 10, exampleScope: "part-time lunch and recess monitor",
      basis: "Litchfield Community Schools in Michigan posted two hours a day, five days a week, for one lunch and recess monitor. Use only for a comparable assignment. Check the actual DCG shift and other assigned duties.",
    }],
    ["Coach", {
      available: 12, scheduled: 12, exampleScope: "in-season cross-country",
      basis: "Oak Park and River Forest High School District in Illinois posted at least two hours a day, six days a week, for a cross-country head coach in season. This example uses the starting block. Check meets, travel and preparation separately where they fall outside it.",
    }],
    ["District office", {
      available: 40, scheduled: 40, exampleScope: "one central-office assistant",
      basis: "Sioux City Community School District's employee handbook describes a normal 40-hour week for central-office administrative assistants assigned full days and a full week. Compare one person's DCG assignment.",
    }],
    ["Human Resources", {
      available: 40, scheduled: 40, exampleScope: "one benefits specialist",
      basis: "Catalina Foothills School District in Arizona posted 40 hours per week for one Human Resources benefits specialist. Confirm the same work scope and time budget at DCG.",
    }],
    ["School Business Official", {
      available: 40, scheduled: 40,
      basis: "Weber School District in Utah posted a 40-hour workweek for its district business administrator. Check the DCG contract and extra Board or budget work before confirming.",
    }],
    ["Superintendent", {
      available: 40, scheduled: 40, exampleScope: "base work block",
      basis: "Spreckels Union School District in California published a superintendent agreement that anticipates work beyond 40 hours. This example uses 40 hours as a base block only. Enter any additional planned or required hours separately.",
    }],
    ["Therapy dog handler", {
      available: 1, scheduled: 1, exampleScope: "one school visit",
      basis: "Evesham Township School District in New Jersey reports about one hour per week on site for its volunteer therapy dog handlers. Confirm the DCG visit and account for setup or travel if it belongs in the comparison.",
    }],
    ["Volunteer", {
      available: 1, scheduled: 1, exampleScope: "one reading session",
      basis: "Hillsboro School District in Oregon lists one hour per week for its reading volunteers. This example assumes one accepted school reading slot and availability for that slot.",
    }],
    ["Architect", {
      available: 40, scheduled: 40, exampleScope: "one district architect’s base block",
      basis: "Granite School District in Utah says its assistant district architect may need to work beyond 40 hours per week. This is a base block for one in-house architect. Use the project agreement for DCG consultant hours.",
    }],
    ["Board president", {
      available: 2, scheduled: 2, exampleScope: "one meeting as presiding officer",
      basis: "Brewster Central School District in New York aims to finish public Board meetings within two hours. This example covers chairing one meeting. Check preparation and follow-up separately.",
    }],
    ["Board treasurer", {
      available: 40, scheduled: 40, exampleScope: "one dedicated district treasurer",
      basis: "Indian River Central School District in New York posted eight hours per day for a treasurer reporting to its Board. This assumes five assigned days for a separate treasurer position. If DCG shares the assignment, enter only the time for treasurer duties.",
    }],
    ["Board vice president", {
      available: 2, scheduled: 2, exampleScope: "one meeting as acting president",
      basis: "This uses Brewster Central School District's two-hour meeting target for a week when the vice president is expected to preside. Count that meeting once for the person, including if it already appears in Board member hours.",
    }],
    ["Committee chair", {
      available: 1, scheduled: 1, exampleScope: "one advisory committee meeting",
      basis: "Colo-NESCO in Iowa scheduled one hour for its school improvement advisory committee. This example covers chairing the meeting. Confirm preparation and training separately.",
    }],
    ["Committee secretary", {
      available: 1, scheduled: 1, exampleScope: "one advisory committee meeting",
      basis: "Colo-NESCO in Iowa scheduled one hour for its school improvement advisory committee. This example covers attendance and note-taking during the meeting. Check time needed to finish and send the minutes separately.",
    }],
    ["Community group", {
      available: 2, scheduled: 2, exampleScope: "one gym reservation",
      basis: "Midlothian Independent School District in Texas publishes a two-hour weekday evening slot for elementary gyms. This example covers one reservation in elapsed hours. Check setup, cleanup and any separate staffing.",
    }],
    ["Community member", {
      available: 2, scheduled: 2, exampleScope: "one public Board meeting",
      basis: "Brewster Central School District in New York aims to finish public Board meetings within two hours. This example assumes one person plans to attend the whole meeting. Check the local agenda and time for travel separately.",
    }],
    ["Equity coordinator", {
      available: 16, scheduled: 16, exampleScope: "part-time equity assignment",
      basis: "Cloquet Public Schools in Minnesota posted a 0.4 full-time-equivalent equity coordinator. This example assumes a full-time week of 40 hours. Check the hours and scope of DCG's assigned duties.",
    }],
    ["Individualized Education Program team", {
      available: 1, scheduled: 1, exampleScope: "one IEP meeting",
      basis: "Bedford Public Schools in Massachusetts plans about one hour per team meeting. This is elapsed meeting time. For a staff workload comparison, count the hour once for each person attending and check any preparation separately.",
    }],
    ["Investigator", {
      available: 40, scheduled: 40, exampleScope: "one dedicated compliance investigator",
      basis: "Bellevue School District in Washington posted a 40-hour week for one compliance investigator covering staff and student matters. Use the actual assignment and case schedule if DCG shares this work or assigns it case by case.",
    }],
    ["Records custodian", {
      available: 20, scheduled: 20, exampleScope: "one combined records and staffing assignment",
      basis: "Blaine School District in Washington posted four hours a day, five days a week, for a person handling public records, volunteers and substitutes. Enter a smaller share if comparing records work alone.",
    }],
    ["School Board", {
      available: 2, scheduled: 2, exampleScope: "one Board meeting, elapsed time",
      basis: "Brewster Central School District in New York aims to finish public Board meetings within two hours. This example uses the meeting clock for the Board as a group. Use the Board member example for one person's workload.",
    }],
    ["Student or family", {
      available: 0.25, scheduled: 0.25, exampleScope: "one family conference",
      basis: "Sioux Central Community School District in Iowa schedules 15 minutes for one secondary parent–teacher conference. Check the actual appointment and include other meetings only if they are part of this week's comparison.",
    }],
    ["Supervisor", {
      available: 2, scheduled: 2, exampleScope: "one facility supervision shift",
      basis: "Midlothian Independent School District in Texas publishes a two-hour elementary gym rental window with an administrator on duty. Compare one assigned supervision shift. Check the DCG booking, opening and closing work.",
    }],
    ["Complainant", {
      available: 1, scheduled: 1, exampleScope: "one scheduled grievance hearing",
      basis: "Plaquemines Parish School Board in Louisiana uses a one-hour grievance hearing block unless extended. This example assumes the complainant is available for the full block. Use the actual notice and count preparation separately.",
    }],
    ["District staff", {
      available: 2, scheduled: 2, exampleScope: "one staff safety training",
      basis: "Broadalbin-Perth Central School District in New York describes a two-hour safety training for district staff. This example covers one person's attendance. Check the selected DCG week and avoid adding it twice if already in that person's schedule.",
    }],
    ["Either party", {
      available: 0.5, scheduled: 0.5, exampleScope: "one party’s appeal presentation",
      basis: "The Solano County Board of Education in California allotted 30 minutes per party to present in a documented school expulsion appeal. This covers presentation time only. Confirm the hearing notice and include waiting, attendance and preparation where applicable.",
    }],
    ["Employee", {
      available: 2, scheduled: 2, exampleScope: "one assigned staff training",
      basis: "Kosciusko School District in Mississippi scheduled a two-hour student support training block for staff. This covers attendance at one assigned session. Check whether it already falls within paid work time.",
    }],
    ["Hearing officer", {
      available: 1, scheduled: 1, exampleScope: "one grievance hearing",
      basis: "Plaquemines Parish School Board in Louisiana uses a one-hour grievance hearing block unless extended. This example covers the hearing officer's time in the session. Review and decision writing need separate time.",
    }],
    ["Review panel", {
      available: 1, scheduled: 1, exampleScope: "one appeal’s presentation block",
      basis: "In a documented Solano County school expulsion appeal, two parties were allotted 30 minutes each to present. This example uses one hour of elapsed presentation time. Questions, deliberation and preparation need separate time.",
    }],
    ["School official", {
      available: 0.25, scheduled: 0.25, exampleScope: "one attendance follow-up",
      basis: "Communities In Schools of North Carolina describes a 15–20 minute weekly attendance check-in and record update for one student. This example uses 15 minutes. Check the DCG assignment and whether the work is already scheduled.",
    }],
    ["School staff", {
      available: 1.25, scheduled: 1.25, exampleScope: "one student’s daily attendance checks",
      basis: "Communities In Schools of North Carolina describes a 5–15 minute daily attendance check, with a family contact if needed and a quick record update. This example allows 15 minutes on five days. Check the selected week and count any separate meetings once.",
    }],
    ["Title IX coordinator", {
      available: 40, scheduled: 40, exampleScope: "one combined full-time compliance assignment",
      basis: "Berkeley Unified School District in California lists eight hours per day for a combined compliance officer and Title IX coordinator, with hours subject to assignment. This example assumes five days in that combined role. Enter the actual DCG share if coordination is part of another job.",
    }],
    ["Affirmative action coordinator", {
      available: 3, scheduled: 3, exampleScope: "one discrimination-response training",
      basis: "New Jersey's LEGAL ONE certificate catalog lists a three-hour session on identifying and responding to discrimination in schools. This example covers one booked training block. Complaint handling and other duties need their own times.",
    }],
    ["Case-study maintainer", {
      available: 1.5, scheduled: 1.5, exampleScope: "routine website upkeep",
      basis: "Thornhill Elementary's parent group in Oakland, California, estimates one to two hours a week for routine website upkeep. This uses the midpoint for independent case-study site updates. Research, analysis and major releases need separate blocks.",
    }],
    ["Decision-maker", {
      available: 5, scheduled: 5, exampleScope: "one decision-maker training block",
      basis: "Hartland Consolidated Schools in Michigan logged five hours of Title IX training for its assigned roles, including the decision-maker. Use this only for a week with comparable training. Case review and writing a decision need separate times.",
    }],
    ["Jersey Retirement Committee", {
      available: 2, scheduled: 2, exampleScope: "one athletics recognition meeting",
      basis: "Linden Public Schools in New Jersey booked a two-hour Athletic Hall of Fame Committee meeting. This comparison uses elapsed time for one recognition meeting. It does not include DCG nomination review outside the meeting or ceremony work.",
    }],
    ["Lead administrator", {
      available: 0.5, scheduled: 0.5, exampleScope: "one scheduled case briefing",
      basis: "San Luis Obispo County's sample school threat advisory agenda allows up to 30 minutes for a district case manager to brief the team. This uses the full briefing block. It does not estimate the investigation, urgent response or family contact.",
    }],
    ["Researcher", {
      available: 0.5, scheduled: 0.5, exampleScope: "one school research interview",
      basis: "A Columbus State University sample research application plans a 30-minute interview at a school. This covers one interview after the needed approvals and consent. Preparation, consent work and analysis need separate times.",
    }],
  ]);

  const loadScheduleExample = get("recurring-load-schedule-example");

  function activeScheduleScenario(role, hours) {
    return hours.exampleLoaded ? scheduleScenarios.get(role) : undefined;
  }

  function renderScheduleStatus(role, hours) {
    const scenario = activeScheduleScenario(role, hours);
    const status = get("recurring-schedule-status");
    const example = scheduleScenarios.get(role);
    loadScheduleExample.hidden = !example
      || hours.exampleLoaded === true || hours.availableEdited === true || hours.scheduledEdited === true;
    if (example) {
      const scope = example.exampleScope ? ` (${example.exampleScope})` : "";
      loadScheduleExample.textContent = `Load ${example.available}-hour planning example${scope}`;
    }
    const pending = ["available", "scheduled"].filter(name => hours[name] == null
      && !hours[`${name}Edited`]);
    status.textContent = scenario && pending.length
      ? `Planning example only: ${pending.map(name => `${scenario[name]} ${name === "available" ? "available" : "scheduled"} hours`).join(" and ")}. ${scenario.basis} Replace or confirm each value for the selected week before it counts.`
      : loadScheduleExample.hidden
        ? "The capacity chart uses only hours entered or confirmed for this role and week."
        : "Load the example to see sample hours. Check each value against the selected week before confirming it.";
    if (scenario?.source && pending.length) {
      const link = document.createElement("a");
      link.href = scenario.source;
      link.textContent = scenario.sourceLabel;
      status.append(" ", link);
    }
    for (const [name, input] of [["available", availableInput], ["scheduled", scheduledInput]]) {
      const button = get(`recurring-confirm-${name}`);
      button.hidden = !scenario || !pending.includes(name);
      input.setAttribute("aria-describedby", "recurring-schedule-status");
    }
  }

  function renderRole() {
    const role = roleInput.value;
    const hours = planning.get(weekKey(role)) ?? {};
    const context = get("recurring-schedule-evidence");
    const evidence = scheduleEvidence[role];
    context.textContent = evidence?.[1] ?? "Use the schedule for this assigned role or group to verify weekly hours.";
    if (evidence) {
      const link = document.createElement("a");
      link.href = sourceBase + evidence[0];
      link.textContent = "Saved job description";
      context.append(" ", link);
    }
    const scenario = activeScheduleScenario(role, hours);
    scheduledInput.value = hours.scheduled ?? (hours.scheduledEdited ? "" : scenario?.scheduled ?? "");
    availableInput.value = hours.available ?? (hours.availableEdited ? "" : scenario?.available ?? "");
    renderScheduleStatus(role, hours);
    completeInput.checked = hours.complete ?? false;
    const entries = [];
    for (const [id, duty] of dutiesByRole.get(role)) {
      const entry = listItem();
      const details = document.createElement("details");
      const title = document.createElement("summary");
      title.textContent = duty.task;
      details.append(title);
      const note = document.createElement("p");
      note.textContent = [duty.stale ? "Source version needs review." : "", duty.timing, duty.ownership, duty.duration].filter(Boolean).join(" ") || "Confirm due window, role share, and duration.";
      details.append(note);
      const links = [[duty.workflow && workflowBase + "#" + duty.workflow, "Policy and handbook workflow"],
        [duty.source && sourceBase + duty.source, "Saved job description"]];
      for (const [href, text] of links) {
        if (!href) continue;
        const link = document.createElement("a");
        link.href = href;
        link.textContent = text;
        const paragraph = document.createElement("p");
        paragraph.append(link);
        details.append(paragraph);
      }
      if (duty.crossReference) {
        const notice = document.createElement("p");
        notice.textContent = "Cross-reference only. Record effort on the applicable suspension duty.";
        const link = document.createElement("a");
        link.href = workflowBase + "#suspension-expulsion";
        link.textContent = "Suspension and expulsion workflow";
        notice.append(" ", link);
        details.append(notice);
        entry.append(details);
        entries.push(entry);
        continue;
      }
      const idForRule = dutyKey(role, id);
      const rule = rules.get(idForRule) ?? {...duty};
      const group = document.createElement("div");
      group.className = "dcg-load-inputs";
      const updateRule = (name, value) => {
        rule[name] = value;
        rules.set(idForRule, rule);
        refreshCount();
      };
      const refreshCount = () => {
        const count = occurrenceCount(rule, weekStart(), overrides.get(countKey(role, id)));
        estimate.textContent = count === null ? "Occurrences this week unverified" : `${count} occurrences this week`;
      };
      field(group, "Frequency", "", rule.cadence, value => updateRule("cadence", value), cadences);
      field(group, "First date", "date", rule.anchor, value => updateRule("anchor", value));
      field(group, "Second date for twice a month", "date", rule.second, value => updateRule("second", value));
      field(group, "Last date, if applicable", "date", rule.end, value => updateRule("end", value));
      field(group, "Overlap with schedule", "", rule.scope, value => updateRule("scope", value), scopes);
      const suggested = sampleDuration(duty);
      const duration = field(group, "Hours per occurrence for this role", "number", rule.hours ?? suggested, value => updateRule("hours", value));
      if (suggested !== null) {
        const durationStatus = document.createElement("p");
        const showDurationStatus = () => {
          durationStatus.textContent = rule.hours == null || rule.estimatedHours
            ? "Prefilled planning estimate. Excluded from confirmed work hours."
            : "Entered duration for this occurrence.";
        };
        showDurationStatus();
        const useEstimate = document.createElement("button");
        useEstimate.type = "button";
        useEstimate.textContent = `Use ${numbers.format(suggested)} hours for planning`;
        useEstimate.addEventListener("click", () => {
          duration.value = suggested;
          updateRule("hours", suggested);
          updateRule("estimatedHours", true);
          showDurationStatus();
          renderChart();
        });
        duration.addEventListener("input", () => {
          updateRule("estimatedHours", false);
          showDurationStatus();
          renderChart();
        });
        const basis = document.createElement("p");
        basis.textContent = duty.sampleHours == null
          ? (duty.planned ? "Planning allowance for initial review only. Completion hours and assignment need evidence."
            : "The placeholder uses the existing topic-level planning assumption. Confirm effort for this duty.")
          : `Planning example for ${duty.estimateFor.toLowerCase()}. Confirm effort for this case.`;
        details.append(basis, durationStatus, useEstimate);
      }
      const manualKey = countKey(role, id);
      field(group, "Override occurrences for this week", "number", overrides.get(manualKey), value => {
        if (value === null) overrides.delete(manualKey);
        else overrides.set(manualKey, value);
        refreshCount();
      }).step = "1";
      const estimate = document.createElement("p");
      refreshCount();
      details.append(group, estimate);
      entry.append(details);
      entries.push(entry);
    }
    if (!entries.length) {
      const empty = listItem();
      empty.textContent = "No duties are mapped for this role. The full schedule and assignments still need evidence.";
      entries.push(empty);
    }
    dutyList.replaceChildren(...entries);
  }

  weekInput.addEventListener("change", () => {
    if (weekInput.value) selectedWeek = iso(mondayOf(Date.parse(weekInput.value)));
    weekInput.value = selectedWeek;
    renderRole();
    renderChart();
  });
  roleInput.addEventListener("change", renderRole);
  showSamples.addEventListener("change", renderChart);
  loadScheduleExample.addEventListener("click", () => {
    const key = weekKey(roleInput.value);
    planning.set(key, {...planning.get(key), exampleLoaded: true});
    renderRole();
    availableInput.focus();
  });
  function recordScheduleField(name, value) {
    const role = roleInput.value;
    const key = weekKey(role);
    const hours = planning.get(key) ?? {};
    hours[name] = value;
    if (name !== "complete") hours[`${name}Edited`] = true;
    planning.set(key, hours);
    renderScheduleStatus(role, hours);
    renderChart();
  }
  for (const [name, input] of [["available", availableInput], ["scheduled", scheduledInput]]) {
    input.addEventListener("input", () => recordScheduleField(name, valueOf(input)));
    get(`recurring-confirm-${name}`).addEventListener("click", () => recordScheduleField(name, valueOf(input)));
  }
  completeInput.addEventListener("input", () => recordScheduleField("complete", completeInput.checked));
  get("recurring-workload-controls").hidden = false;
  renderRole();
  renderChart();
})();
