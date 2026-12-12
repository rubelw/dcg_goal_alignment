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

  function input(labelText, value) {
    const label = document.createElement("label");
    const field = document.createElement("input");
    label.textContent = labelText + " ";
    field.type = "number";
    field.min = "0";
    field.step = "any";
    field.defaultValue = value ?? "";
    label.append(field);
    return {label, field};
  }

  function read({field}) {
    return field.value !== "" && field.validity.valid && Number.isFinite(field.valueAsNumber)
      ? field.valueAsNumber : null;
  }

  function startingHours(role, example) {
    if (!example) return null;
    const duties = register.duties.filter(duty => duty.roles.includes(role));
    if (!duties.length || duties.length !== Object.keys(example.duties).length) return null;
    let total = 0;
    for (const duty of duties) {
      const estimate = example.duties[duty.workflow];
      if (duty.stale || !estimate || estimate.role !== duty.role || estimate.text !== duty.task) return null;
      total += estimate.count * estimate.hours;
    }
    return total;
  }

  function modeledDuties(role) {
    const roles = [role];
    if (role === "High school principal") roles.push("Building principal");
    const duties = register.duties.filter(duty => roles.some(label => duty.roles.includes(label)));
    const byCategory = new Map();
    let unestimated = 0;
    for (const duty of duties) {
      const assumption = model.categories[duty.category];
      if (duty.stale || !assumption) {
        unestimated += 1;
        continue;
      }
      byCategory.set(duty.category, (byCategory.get(duty.category) ?? 0) + 1);
    }
    const notes = [];
    let total = 0;
    for (const [category, count] of byCategory) {
      const [occurrences, effort] = model.categories[category];
      const hours = count * occurrences * effort;
      total += hours;
      notes.push(`${category} · ${count} duties × ${occurrences} times × ${effort} hours = ${numbers.format(hours)} hours.`);
    }
    if (duties.length) {
      if (unestimated) notes.push(`${unestimated} duties still need source review or assumptions.`);
      return {hours: notes.length > 0 && byCategory.size ? total : null, notes, kind: "documented", partial: unestimated > 0};
    }
    const proposed = [...register.tasks, ...register.gaps].filter(task => task.roles.includes(role));
    for (const task of proposed) {
      const range = task.cost?.hours;
      if (!range) {
        unestimated += 1;
        continue;
      }
      const hours = (range[0] + range[1]) / 2 * model.proposed_share;
      total += hours;
      notes.push(`${task.task ?? task.title} · ${numbers.format(hours)} sample role hours from ${range.join("–")} team hours.`);
    }
    if (unestimated) notes.push(`${unestimated} proposed tasks still need a team estimate.`);
    return {hours: proposed.length > unestimated ? total : null, notes, kind: "proposed", partial: unestimated > 0};
  }

  const generalDefault = modeledDuties("Employee");
  const rows = register.roles.map(role => {
    const example = examples[role];
    const hasGeneralDuties = model.general_duty_roles.includes(role);
    const modeled = modeledDuties(role);
    const detailedHours = startingHours(role, example);
    const defaultHours = detailedHours ?? modeled.hours;
    const exampleCapacity = detailedHours === null ? null : example.capacity;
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
    const position = input("Position-specific hours per year", defaultHours);
    const employee = input("General employee hours per year", hasGeneralDuties ? generalDefault.hours : null);
    if (role === "Employee") position.label.hidden = true;
    if (!hasGeneralDuties) employee.label.hidden = true;
    controls.append(capacity.label, position.label, employee.label);
    details.append(toggle, controls);
    if (example && detailedHours !== null) {
      const defaults = document.createElement("p");
      defaults.textContent = `Register default: ${numbers.format(defaultHours)} of ${numbers.format(example.capacity)} hours. ${example.capacity_note}`;
      details.append(defaults);
    }
    if (detailedHours === null && modeled.notes.length) {
      const basis = document.createElement("p");
      basis.textContent = modeled.kind === "proposed"
        ? "One-time proposed work only. The register has no documented duties for this role."
        : "Sample hours for duties linked to this role in the register.";
      details.append(basis);
      const assumptions = document.createElement("ul");
      for (const note of modeled.notes) {
        const assumption = document.createElement("li");
        assumption.textContent = note;
        assumptions.append(assumption);
      }
      details.append(assumptions);
    }
    item.append(title, result, track, details);
    list.append(item);
    return {role, item, result, bar, capacity, position, employee, hasGeneralDuties, modeled, detailedHours, exampleCapacity};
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
      const sampleCapacity = usesPosition && !usesGeneral ? row.exampleCapacity : null;
      const known = groups.filter(hours => hours !== null);
      const hours = known.reduce((sum, value) => sum + value, 0);
      const partialModel = usesPosition && row.modeled.partial && row.detailedHours === null;
      const complete = groups.length > 0 && known.length === groups.length && !partialModel;
      const suggestedBudget = complete ? Math.ceil(hours) : null;
      const automatic = !editedBudgets.has(row.capacity.field);
      if (automatic) row.capacity.field.value = sampleCapacity ?? suggestedBudget ?? "";
      const budget = read(row.capacity);
      const suggestedOnly = automatic && sampleCapacity === null && budget !== null;
      const capacity = suggestedOnly ? null : budget;
      const measured = capacity !== null && known.length > 0;
      const above = measured && hours > capacity;
      const below = measured && complete && hours < capacity;
      const state = above ? "over" : below ? "spare" : measured && complete ? "at" : "open";
      row.item.dataset.state = state;
      const chartBudget = suggestedOnly ? budget : capacity;
      const percent = chartBudget === null || !known.length ? 0
        : chartBudget === 0 ? (hours > 0 ? 200 : 0) : hours / chartBudget * 100;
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
      if (measured && automatic) label += " · Sample time budget";
      if (suggestedOnly) label += ` · ${numbers.format(budget)} hours suggested for planning`;
      if (known.length && !complete) label += " · Partial estimate";
      if (usesPosition && row.modeled.kind === "proposed") label += " · Includes proposed work";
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
