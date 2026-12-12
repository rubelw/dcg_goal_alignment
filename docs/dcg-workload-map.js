(() => {
  const map = document.querySelector("#dcg-workload-map");
  const specific = document.querySelector("#map-specific");
  const general = document.querySelector("#map-general");
  const showOpen = document.querySelector("#map-show-open");
  const summary = document.querySelector("#map-summary");
  const list = document.querySelector("#map-roles");
  const examples = JSON.parse(document.querySelector("#workload-map-examples").textContent);
  const register = JSON.parse(document.querySelector("#workload-map-register").textContent);
  const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});

  function input(labelText, value) {
    const label = document.createElement("label");
    const field = document.createElement("input");
    label.textContent = labelText + " ";
    field.type = "number";
    field.min = "0";
    field.step = "any";
    field.value = value ?? "";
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

  const rows = register.roles.map(role => {
    const example = examples[role];
    const defaultHours = startingHours(role, example);
    const item = document.createElement("li");
    const title = document.createElement("h2");
    title.textContent = role;
    const result = document.createElement("p");
    const track = document.createElement("div");
    track.className = "dcg-load-track";
    track.setAttribute("aria-hidden", "true");
    const bar = document.createElement("div");
    track.append(bar);
    const details = document.createElement("details");
    const toggle = document.createElement("summary");
    toggle.textContent = "Edit hours";
    const controls = document.createElement("div");
    controls.className = "dcg-load-inputs";
    const capacity = input("Available hours per year", example?.capacity);
    const position = input("Position-specific hours per year", defaultHours);
    const employee = input("General employee hours per year");
    if (role === "Employee") position.label.hidden = true;
    controls.append(capacity.label, position.label, employee.label);
    details.append(toggle, controls);
    if (example && defaultHours !== null) {
      const defaults = document.createElement("p");
      defaults.textContent = `Register default: ${numbers.format(defaultHours)} of ${numbers.format(example.capacity)} hours. ${example.capacity_note}`;
      details.append(defaults);
    }
    item.append(title, result, track, details);
    list.append(item);
    return {role, item, result, track, bar, capacity, position, employee, example};
  });

  function update() {
    let over = 0;
    let spare = 0;
    let pending = 0;
    for (const row of rows) {
      const groups = [];
      if (specific.checked && row.role !== "Employee") groups.push(read(row.position));
      if (general.checked) groups.push(read(row.employee));
      const capacity = read(row.capacity);
      const known = groups.filter(hours => hours !== null);
      const hours = known.reduce((sum, value) => sum + value, 0);
      const complete = groups.length > 0 && known.length === groups.length;
      const measured = capacity !== null && known.length > 0;
      const above = measured && hours > capacity;
      const below = measured && complete && hours < capacity;
      const state = above ? "over" : below ? "spare" : measured && complete ? "at" : "open";
      row.item.dataset.state = state;
      row.item.hidden = !row.example && !showOpen.checked
        && [row.capacity, row.position, row.employee].every(value => value.field.value === "");
      row.track.hidden = !measured;
      if (measured) {
        const percent = capacity === 0 ? (hours > 0 ? 200 : 0) : hours / capacity * 100;
        row.bar.style.width = `${Math.min(percent, 200) / 2}%`;
      }
      let label = "Estimate needed";
      if (!groups.length) label = "No applicable duty group selected";
      else if (above) label = `Over capacity by ${numbers.format(hours - capacity)} hours`;
      else if (below) label = `${numbers.format(capacity - hours)} hours of possible spare capacity`;
      else if (measured && complete) label = "At capacity";
      else if (!complete) label = "More estimates needed";
      if (measured) label += ` · ${numbers.format(hours)} of ${numbers.format(capacity)} annual hours`;
      if (known.length && !complete) label += " · Partial estimate";
      row.result.textContent = label;
      if (above) over += 1;
      if (below) spare += 1;
      if (state === "open") pending += 1;
    }
    summary.textContent = `${over} over capacity · ${spare} with possible spare capacity · ${pending} awaiting a comparison`;
  }

  map.addEventListener("input", update);
  update();
  map.hidden = false;
  document.querySelector("#workload-map-preview").hidden = true;
})();
