(() => {
  const data = JSON.parse(document.querySelector("#workload-map-register").textContent);
  const reviewed = JSON.parse(document.querySelector("#workload-recurring-data").textContent);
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

  const key = duty => `${duty.workflow ?? ""}|${duty.task.trim().toLowerCase()}`;
  for (const role of data.roles) {
    roleInput.add(new Option(role, role));
    const duties = new Map();
    for (const duty of data.duties) {
      if (duty.roles.includes(role) || (role === "High school principal" && duty.roles.includes("Building principal"))) {
        duties.set(key(duty), {...duty, cadence: "unknown", scope: "unknown"});
      }
    }
    for (const evidence of reviewed.filter(entry => entry.role === role)) {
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
    for (const [id, duty] of dutiesByRole.get(role)) {
      const rule = rules.get(dutyKey(role, id)) ?? duty;
      const count = occurrenceCount(rule, weekStart(), overrides.get(countKey(role, id)));
      if (count === 0 || rule.scope === "included") continue;
      if (count === null || rule.scope !== "extra" || rule.hours == null) {
        missing += 1;
      } else {
        extra += count * rule.hours;
        hasTimedDuty = true;
      }
    }
    const known = (inputs.scheduled ?? 0) + extra;
    const over = inputs.available != null && known > inputs.available;
    const complete = inputs.available != null && inputs.scheduled != null && inputs.complete && !missing;
    const hasHours = inputs.scheduled != null || hasTimedDuty;
    const sample = showSamples.checked && !hasHours ? weeklyWorkloadSamples.get(role) : null;
    const reference = sample ? (sample.mapped + sample.extra) / 40 : null;
    return {...inputs, extra, missing, known, hasHours, reference, status: over ? "over" : complete ? (known === inputs.available ? "at" : "spare") : "open"};
  }

  const rules = new Map();
  function listItem() {
    return document.createElement("li");
  }

  function renderChart() {
    const results = data.roles.map(role => ({role, ...stateFor(role)}));
    const maximum = Math.ceil(Math.max(1, ...results.map(row => Math.max(row.known, row.available ?? 0, row.reference ?? 0))));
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
      label.textContent = `${status} · ${workload} · ${row.available == null ? "available time unverified" : `${numbers.format(row.available)} available hours`} · ${missing}${reference}`;
      const track = document.createElement("div");
      track.className = "recurring-track";
      track.setAttribute("aria-hidden", "true");
      for (const hours of [row.scheduled ?? 0, row.extra]) {
        const bar = document.createElement("span");
        bar.style.width = `${hours / maximum * 100}%`;
        track.append(bar);
      }
      if (row.reference !== null) {
        const referenceBar = document.createElement("span");
        referenceBar.className = "recurring-reference";
        referenceBar.style.width = `${row.reference / maximum * 100}%`;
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

  function renderRole() {
    const role = roleInput.value;
    const hours = planning.get(weekKey(role)) ?? {};
    scheduledInput.value = hours.scheduled ?? "";
    availableInput.value = hours.available ?? "";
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
      field(group, "Hours per occurrence for this role", "number", rule.hours, value => updateRule("hours", value));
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
  for (const control of [scheduledInput, availableInput, completeInput]) {
    control.addEventListener("input", () => {
      if (!weekInput.value) return;
      planning.set(weekKey(roleInput.value), {
        scheduled: valueOf(scheduledInput), available: valueOf(availableInput), complete: completeInput.checked,
      });
      renderChart();
    });
  }
  get("recurring-workload-controls").hidden = false;
  renderRole();
  renderChart();
})();
