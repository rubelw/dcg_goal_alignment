const weeklyWorkloadSamples = (() => {
  const map = document.querySelector("#dcg-workload-map");
  const specific = document.querySelector("#map-specific");
  const general = document.querySelector("#map-general");
  const summary = document.querySelector("#map-summary");
  const list = document.querySelector("#map-roles");
  const examples = JSON.parse(document.querySelector("#workload-map-examples").textContent);
  const model = JSON.parse(document.querySelector("#workload-map-model").textContent);
  const register = JSON.parse(document.querySelector("#workload-map-register").textContent);
  const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});

  function input(labelText) {
    const label = document.createElement("label");
    const field = document.createElement("input");
    label.textContent = labelText + " ";
    field.type = "number";
    field.min = "0";
    field.step = "any";
    label.append(field);
    return {label, field};
  }

  function read({field}) {
    return field.value !== "" && field.validity.valid && Number.isFinite(field.valueAsNumber)
      ? field.valueAsNumber : null;
  }

  const pilotTiming = new Map(Object.entries(model.teacher_timing)
    .flatMap(([timing, workflows]) => workflows.map(workflow => [workflow, timing])));

  function sampleDutyHours(duties, role) {
    return duties.reduce((hours, duty) => {
      if (duty.stale || (role === "Teacher" && pilotTiming.get(duty.workflow) !== "Event-triggered or assignment-specific")) return hours;
      return hours + (model.hours_per_sample_duty[duty.category] ?? 0);
    }, 0);
  }

  const rows = register.roles.map(role => {
    const hasGeneralDuties = model.general_duty_roles.includes(role);
    const duties = register.duties.filter(duty => duty.roles.includes(role)
      || (role === "High school principal" && duty.roles.includes("Building principal")));
    const savedExample = examples[role];
    const estimates = savedExample && duties.length === Object.keys(savedExample.duties).length
      ? duties.map(duty => {
        const estimate = savedExample.duties[duty.workflow];
        return !duty.stale && estimate?.role === duty.role && estimate.text === duty.task ? estimate : null;
      }) : [];
    const example = estimates.length && estimates.every(Boolean) ? {
      hours: estimates.reduce((total, estimate) => total + estimate.count * estimate.hours, 0),
      capacity: savedExample.capacity,
      note: savedExample.capacity_note,
    } : null;
    const proposed = [...register.tasks, ...register.gaps].filter(task => task.roles.includes(role));
    const item = document.createElement("li");
    const title = document.createElement("h3");
    title.textContent = role;
    const result = document.createElement("p");
    result.className = "dcg-load-result";
    const track = document.createElement("div");
    track.className = "dcg-load-chart";
    track.setAttribute("aria-hidden", "true");
    track.innerHTML = `<svg width="100%" height="26" viewBox="0 0 200 26" preserveAspectRatio="none">
      <rect width="200" height="26" rx="2" fill="#e2e8ef"></rect>
      <rect width="0" height="26" fill="#4d6075"></rect>
      <path d="M100 0V26" stroke="#172438" stroke-width="2" vector-effect="non-scaling-stroke"></path>
    </svg>`;
    const bar = track.querySelector("rect:nth-child(2)");
    const details = document.createElement("details");
    const toggle = document.createElement("summary");
    toggle.textContent = "Edit hours";
    const controls = document.createElement("div");
    controls.className = "dcg-load-inputs";
    const capacity = input("Hours available for the selected duties per year");
    const position = input("Position-specific hours per year");
    const employee = input("General employee hours per year");
    const dutyHours = example?.hours ?? sampleDutyHours(duties, role);
    const additionalHours = proposed.length * model.hours_per_additional_task_check;
    const generalDuties = register.duties.filter(duty => duty.roles.includes("Employee")
      && (role === "Employee" || !duties.includes(duty)));
    position.field.defaultValue = dutyHours + additionalHours;
    if (hasGeneralDuties) {
      employee.field.defaultValue = sampleDutyHours(generalDuties, "Employee") + (role === "Employee" ? additionalHours : 0);
    }
    if (example) {
      const note = document.createElement("p");
      note.textContent = `Saved example for the mapped duties before additional task checks. ${example.note}`;
      details.append(note);
    }
    if (role === "Employee") position.label.hidden = true;
    if (!hasGeneralDuties) employee.label.hidden = true;
    controls.append(capacity.label, position.label, employee.label);
    details.append(toggle, controls);
    const inventory = document.createElement("p");
    inventory.textContent = `${duties.length} mapped duty entries · ${proposed.length} rollout or gap task entries. Check which apply before entering hours.`;
    details.append(inventory);
    const assumptions = document.createElement("p");
    assumptions.textContent = `${numbers.format(dutyHours)} sample position-duty hours + ${numbers.format(additionalHours)} hours to review additional tasks. Completion hours for rollout and gap work need a separate estimate.`;
    if (role !== "Employee") details.append(assumptions);
    if (role === "Teacher") {
      const audit = document.createElement("ul");
      for (const duty of duties) {
        const entry = document.createElement("li");
        const timing = !duty.stale && pilotTiming.get(duty.workflow);
        entry.textContent = `${timing || "Timing needs review"} · ${duty.task}`;
        audit.append(entry);
      }
      details.append(audit);
    }
    item.append(title, result, track, details);
    list.append(item);
    return {role, item, result, bar, capacity, position, employee, hasGeneralDuties, duties, proposed, example, dutyHours, additionalHours};
  });

  const editedBudgets = new Set();

  function update() {
    let over = 0;
    let spare = 0;
    let pending = 0;
    let atCapacity = 0;
    for (const row of rows) {
      const usesPosition = specific.checked && row.role !== "Employee";
      const usesGeneral = row.hasGeneralDuties && (general.checked || (specific.checked && row.role === "Employee"));
      const groups = [];
      if (usesPosition) groups.push(read(row.position));
      if (usesGeneral) {
        groups.push(read(row.employee));
      }
      const known = groups.filter(hours => hours !== null);
      const hours = known.reduce((sum, value) => sum + value, 0);
      const complete = groups.length > 0 && known.length === groups.length;
      const automaticBudget = !editedBudgets.has(row.capacity.field);
      if (automaticBudget) row.capacity.field.value = complete ? Math.ceil(hours) : "";
      const budget = read(row.capacity);
      const capacity = automaticBudget ? null : budget;
      const measured = capacity !== null && known.length > 0;
      const above = measured && hours > capacity;
      const below = measured && complete && hours < capacity;
      const state = above ? "over" : below ? "spare" : measured && complete ? "at" : "open";
      row.item.dataset.state = state;
      const percent = budget === null || !known.length ? 0
        : budget === 0 ? (hours > 0 ? 200 : 0) : hours / budget * 100;
      row.bar.setAttribute("width", Math.min(percent, 200));
      row.bar.setAttribute("fill", above ? "#a52b22" : below ? "#165b8d" : "#4d6075");
      let label = "Estimate needed";
      if (!groups.length) label = "No applicable duty group selected";
      else if (above) label = `Over capacity by ${numbers.format(hours - capacity)} hours`;
      else if (below) label = `${numbers.format(capacity - hours)} hours of possible spare capacity`;
      else if (measured && complete) label = "At capacity";
      else if (!complete) label = "More estimates needed";
      if (known.length && capacity === null) label = `${numbers.format(hours)} estimated hours · Available time unverified`;
      if (measured) label += ` · ${numbers.format(hours)} of ${numbers.format(capacity)} annual hours`;
      if (automaticBudget && budget !== null) {
        label = `${numbers.format(hours)} sample hours · ${numbers.format(budget)} hours suggested for planning · Available time unverified`;
      }
      if (known.length && !complete) label += " · Partial estimate";
      if (usesPosition && !row.duties.length && row.proposed.length) label += " · Only rollout or gap tasks mapped";
      row.result.textContent = label;
      if (above) over += 1;
      if (below) spare += 1;
      if (state === "open") pending += 1;
      if (state === "at") atCapacity += 1;
    }
    const compared = over + spare + atCapacity;
    summary.textContent = compared
      ? `${compared} of ${rows.length} roles assessed · ${over} over capacity · ${atCapacity} at capacity · ${spare} with possible spare capacity · ${pending} need inputs`
      : `Capacity unverified for all ${rows.length} roles. The gray bars show sample work. Enter available hours to compare capacity.`;
  }

  map.addEventListener("input", event => {
    if (event.target === specific || event.target === general) {
      editedBudgets.clear();
    } else if (rows.some(row => row.capacity.field === event.target)) {
      editedBudgets.add(event.target);
    }
    update();
  });
  map.querySelector("#map-reset").addEventListener("click", () => {
    editedBudgets.clear();
    specific.checked = specific.defaultChecked;
    general.checked = general.defaultChecked;
    for (const row of rows) {
      for (const {field} of [row.capacity, row.position, row.employee]) {
        field.value = field.defaultValue;
      }
    }
    update();
  });
  update();
  map.hidden = false;
  document.querySelector("#workload-map-preview").hidden = true;
  return new Map(rows.map(row => [row.role, {
    mapped: row.role === "Employee" ? Number(row.employee.field.defaultValue) - row.additionalHours : row.dutyHours,
    extra: row.additionalHours,
  }]));
})();

(() => {
  const form = document.querySelector("#weekly-workload-form");
  const fields = form.elements;
  const weeks = document.querySelector("#weekly-workload-weeks");
  const overview = document.querySelector("#weekly-workload-overview");
  const summary = document.querySelector("#weekly-workload-summary");
  const remove = document.querySelector("#weekly-workload-remove");
  const sampleWeeks = document.querySelector("#weekly-sample-weeks");
  const sampleSummary = document.querySelector("#weekly-sample-summary");
  const sampleList = document.querySelector("#weekly-sample-roles");
  const sampleAxis = document.querySelector("#weekly-sample-axis");
  const sampleHeading = document.querySelector("#weekly-sample-heading");
  let usingSample = false;
  const {roles} = JSON.parse(document.querySelector("#workload-map-register").textContent);
  const records = new Map(roles.map(role => [role, new Map()]));
  const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});
  const inputNames = ["available", "regular", "extra", "outside", "deferred"];

  for (const role of roles) {
    fields.role.add(new Option(role, role));
  }

  function item(text) {
    const entry = document.createElement("li");
    entry.textContent = text;
    return entry;
  }

  function hours(name) {
    const field = fields.namedItem(name);
    return field.value === "" ? null : field.valueAsNumber;
  }

  function difference(record) {
    const {available, regular, extra} = record;
    return [available, regular, extra].some(value => value === null)
      ? null : regular + extra - available;
  }

  function counts(roleWeeks) {
    const entries = [...roleWeeks.values()];
    const entered = entries.filter(record => !record.sample);
    const samples = entries.length - entered.length;
    const values = entered.map(difference);
    return `${entered.length} weeks with entered duties · ${values.filter(value => value > 0).length} over available hours · ${values.filter(value => value === null).length} need inputs · ${samples} sample weeks`;
  }

  function sampleFor(role) {
    if (!sampleWeeks.validity.valid || !sampleWeeks.value) return null;
    const sample = weeklyWorkloadSamples.get(role);
    const perWeek = value => Number((value / sampleWeeks.valueAsNumber).toFixed(4));
    return {regular: perWeek(sample.mapped), extra: perWeek(sample.extra)};
  }

  function renderSamples() {
    sampleHeading.textContent = fields.week.value
      ? `Mapped-work sample for the week of ${fields.week.value}` : "Mapped-work sample";
    function label(role) {
      const sample = sampleFor(role);
      if (!sample) return "Enter a number of planning weeks.";
      return `${numbers.format(sample.regular + sample.extra)} mapped sample hours per week · ${numbers.format(sample.regular)} mapped duty hours + ${numbers.format(sample.extra)} task-review hours`;
    }
    sampleSummary.textContent = label(fields.role.value);
    const samples = roles.flatMap(role => {
      const sample = sampleFor(role);
      return sample ? [{role, ...sample}] : [];
    });
    const maximum = Math.max(0, ...samples.map(({regular, extra}) => regular + extra));
    const step = maximum <= 3 ? 0.5 : maximum <= 12 ? 2 : 10;
    const limit = Math.max(step, Math.ceil(maximum / step) * step);
    sampleAxis.replaceChildren();
    if (samples.length) {
      for (const value of [0, limit / 2, limit]) {
        const tick = document.createElement("span");
        tick.textContent = `${numbers.format(value)} h`;
        sampleAxis.append(tick);
      }
    }
    sampleList.replaceChildren(...samples.map(({role, regular, extra}) => {
      const entry = document.createElement("li");
      const name = document.createElement("strong");
      name.textContent = role;
      const total = document.createElement("p");
      total.textContent = `${label(role)} · Regular weekly hours unverified`;
      const track = document.createElement("div");
      track.className = "weekly-sample-track";
      track.setAttribute("aria-hidden", "true");
      const mappedBar = document.createElement("span");
      const reviewBar = document.createElement("span");
      mappedBar.style.width = `${regular / limit * 100}%`;
      reviewBar.style.width = `${extra / limit * 100}%`;
      track.append(mappedBar, reviewBar);
      entry.append(name, track, total);
      return entry;
    }));
  }

  function render() {
    const roleWeeks = records.get(fields.role.value);
    daysToList(roleWeeks);
    summary.textContent = counts(roleWeeks);
    overview.replaceChildren(...[...records]
      .filter(([, saved]) => saved.size)
      .map(([role, saved]) => item(`${role} · ${counts(saved)}`)));
    remove.disabled = !roleWeeks.has(fields.week.value);
  }

  function daysToList(roleWeeks) {
    weeks.replaceChildren(...[...roleWeeks].sort(([first], [second]) => second.localeCompare(first))
      .map(([week, record]) => {
        const gap = difference(record);
        const entry = item(gap === null ? `${week} · Capacity unverified`
          : `${week} · ${numbers.format(record.regular + record.extra)} of ${numbers.format(record.available)} hours · ${gap > 0
            ? `${numbers.format(gap)} hours over`
            : gap < 0 ? `${numbers.format(-gap)} hours available` : "At scheduled hours"}`);
        if (record.sample) entry.append(" · Mapped-work sample only");
        if (gap !== null) {
          const track = document.createElement("div");
          track.className = "dcg-load-chart";
          track.setAttribute("aria-hidden", "true");
          track.innerHTML = '<svg width="100%" height="18" viewBox="0 0 200 18" preserveAspectRatio="none"><rect width="200" height="18" fill="#e2e8ef"></rect><rect height="18"></rect><path d="M100 0V18" stroke="#172438" stroke-width="2" vector-effect="non-scaling-stroke"></path></svg>';
          const bar = track.querySelector("rect:nth-child(2)");
          const required = record.regular + record.extra;
          const width = record.available === 0 ? (required > 0 ? 200 : 0) : required / record.available * 100;
          bar.setAttribute("width", Math.min(width, 200));
          bar.setAttribute("fill", gap > 0 ? "#a52b22" : gap < 0 ? "#165b8d" : "#4d6075");
          entry.append(track);
        }
        const note = document.createElement("p");
        const outside = record.outside === null ? "Outside hours unverified"
          : `${numbers.format(record.outside)} hours worked outside the schedule`;
        note.textContent = record.deferred ? `${outside} · Deferred work: ${record.deferred}` : outside;
        entry.append(note);
        return entry;
      }));
  }

  function loadWeek() {
    const saved = records.get(fields.role.value).get(fields.week.value);
    const record = saved ?? sampleFor(fields.role.value);
    usingSample = saved ? saved.sample : record !== null;
    for (const name of inputNames) {
      fields.namedItem(name).value = record?.[name] ?? "";
    }
    renderSamples();
    render();
  }

  fields.role.addEventListener("change", loadWeek);
  fields.week.addEventListener("change", loadWeek);
  sampleWeeks.addEventListener("input", renderSamples);
  document.querySelector("#weekly-use-sample").addEventListener("click", () => {
    const sample = sampleFor(fields.role.value);
    if (!sample) return;
    fields.regular.value = sample.regular;
    fields.extra.value = sample.extra;
    usingSample = true;
  });
  document.querySelector("#weekly-enter-regular").addEventListener("click", () => {
    fields.regular.value = "";
    fields.extra.value = "";
    usingSample = false;
    fields.regular.focus();
  });
  form.addEventListener("submit", event => {
    event.preventDefault();
    records.get(fields.role.value).set(fields.week.value, {
      available: hours("available"),
      regular: hours("regular"),
      extra: hours("extra"),
      outside: hours("outside"),
      deferred: fields.deferred.value.trim(),
      sample: usingSample,
    });
    render();
  });
  remove.addEventListener("click", () => {
    records.get(fields.role.value).delete(fields.week.value);
    loadWeek();
  });
  const centralDate = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/Chicago", year: "numeric", month: "numeric", day: "numeric",
  }).formatToParts();
  const calendar = Object.fromEntries(centralDate.map(({type, value}) => [type, Number(value)]));
  const monday = new Date(Date.UTC(calendar.year, calendar.month - 1, calendar.day));
  monday.setUTCDate(monday.getUTCDate() - (monday.getUTCDay() + 6) % 7);
  fields.week.value = monday.toISOString().slice(0, 10);
  form.hidden = false;
  document.querySelector("#weekly-workload-samples").hidden = false;
  loadWeek();
})();
