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
  ]);

  function renderScheduleStatus(role, hours) {
    const scenario = scheduleScenarios.get(role);
    const status = get("recurring-schedule-status");
    const pending = ["available", "scheduled"].filter(name => hours[name] == null
      && !hours[`${name}Edited`]);
    status.textContent = scenario && pending.length
      ? `Prefilled for planning only: ${pending.map(name => `${scenario[name]} ${name === "available" ? "available" : "scheduled"} hours`).join(" and ")}. ${scenario.basis} Replace or confirm each value for the selected week before it counts.`
      : "The capacity chart uses only hours entered or confirmed for this role and week.";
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
    const scenario = scheduleScenarios.get(role);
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
