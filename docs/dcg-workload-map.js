(() => {
  const map = document.querySelector("#dcg-workload-map");
  const specific = document.querySelector("#map-specific");
  const general = document.querySelector("#map-general");
  const summary = document.querySelector("#map-summary");
  const list = document.querySelector("#map-roles");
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

  const rows = register.roles.map(role => {
    const hasGeneralDuties = model.general_duty_roles.includes(role);
    const duties = register.duties.filter(duty => duty.roles.includes(role)
      || (role === "High school principal" && duty.roles.includes("Building principal")));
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
    if (role === "Employee") position.label.hidden = true;
    if (!hasGeneralDuties) employee.label.hidden = true;
    controls.append(capacity.label, position.label, employee.label);
    details.append(toggle, controls);
    const inventory = document.createElement("p");
    inventory.textContent = `${duties.length} mapped duty entries · ${proposed.length} rollout or gap task entries. Check which apply before entering hours.`;
    details.append(inventory);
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
    return {role, item, result, bar, capacity, position, employee, hasGeneralDuties, duties, proposed};
  });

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
      const capacity = read(row.capacity);
      const measured = capacity !== null && known.length > 0;
      const above = measured && hours > capacity;
      const below = measured && complete && hours < capacity;
      const state = above ? "over" : below ? "spare" : measured && complete ? "at" : "open";
      row.item.dataset.state = state;
      const percent = !measured ? 0 : capacity === 0 ? (hours > 0 ? 200 : 0) : hours / capacity * 100;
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
      for (const row of rows) row.capacity.field.value = "";
    }
    update();
  });
  map.querySelector("#map-reset").addEventListener("click", () => {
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
