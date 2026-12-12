(() => {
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
    return {role, item, result, bar, capacity, position, employee, hasGeneralDuties, duties, proposed, example};
  });

  const editedBudgets = new Set();

  function update() {
    let over = 0;
    let spare = 0;
    let pending = 0;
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
    }
    summary.textContent = `${over} over capacity · ${spare} with possible spare capacity · ${pending} awaiting a complete comparison`;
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
})();
