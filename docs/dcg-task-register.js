(() => {
  const filters = document.querySelector("#dcg-task-filters");
  const role = document.querySelector("#dcg-task-role");
  const employee = document.querySelector("#dcg-task-employee");
  const count = document.querySelector("#dcg-task-count");
  const workload = document.querySelector("#dcg-workload");
  const capacity = document.querySelector("#dcg-workload-capacity");
  const exampleNote = document.querySelector("#dcg-workload-example");
  const recompute = document.querySelector("#dcg-workload-recompute");
  const examples = JSON.parse(document.querySelector("#dcg-workload-examples").textContent);
  const proposals = document.querySelector("#dcg-workload-proposals");
  const result = document.querySelector("#dcg-workload-result");
  const entries = document.querySelector("#dcg-workload-entries");
  const label = document.querySelector("#dcg-workload-label");
  const add = document.querySelector("#dcg-workload-add");
  const comparison = document.querySelector("#dcg-workload-comparison");
  const threshold = document.querySelector("#dcg-workload-threshold");
  const comparisonStatus = document.querySelector("#dcg-workload-comparison-status");
  const scenarioTable = document.querySelector("#dcg-workload-scenarios");
  const scenarios = new Map();
  const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});
  const tasks = [...document.querySelectorAll("[data-task-roles]")].map((element) => ({
    element,
    roles: JSON.parse(element.dataset.taskRoles),
  }));
  const groups = [...document.querySelectorAll("[data-task-group]")];
  let rows = [];
  let staleCount = 0;
  const roleRows = new Map();

  function field(text) {
    const label = document.createElement("label");
    const input = document.createElement("input");
    input.type = "number";
    input.min = "0";
    input.step = "any";
    label.append(text + " ", input);
    return {label, input};
  }

  function validNumber(input) {
    return input.value !== "" && input.validity.valid && Number.isFinite(input.valueAsNumber);
  }

  function workloadTotals() {
    let annualHours = 0;
    let missing = staleCount;
    for (const {hours, count} of rows) {
      if (validNumber(count) && count.valueAsNumber === 0) continue;
      if (validNumber(count) && validNumber(hours)) {
        annualHours += count.valueAsNumber * hours.valueAsNumber;
      } else {
        missing += 1;
      }
    }
    return {annualHours, missing};
  }

  function calculate() {
    const {annualHours, missing} = workloadTotals();
    add.disabled = !role.value || (!rows.length && !staleCount) || !validNumber(capacity);
    const total = `${numbers.format(annualHours)} staff hours per year entered.`;
    const pending = missing ? ` ${missing} ${missing === 1 ? "task still needs" : "tasks still need"} inputs or source review.` : "";
    if (!validNumber(capacity)) {
      result.textContent = `${total}${pending} Enter available staff hours to compare capacity.`;
      return;
    }
    const balance = capacity.valueAsNumber - annualHours;
    if (balance < 0) {
      result.textContent = `${total}${pending} High workload risk. The hours entered already exceed capacity by ${numbers.format(-balance)}. Review staffing, deadlines, and which tasks can be shared.`;
    } else if (missing) {
      result.textContent = `${total}${pending} Available capacity remains unverified.`;
    } else if (rows.length === 0) {
      result.textContent = "No tasks are included in this estimate. Check the register scope before estimating spare capacity.";
    } else if (balance > 0) {
      result.textContent = `${total} Within entered capacity. The tasks entered leave ${numbers.format(balance)} hours of possible capacity for more work.`;
    } else {
      result.textContent = `${total} The tasks entered use all available hours.`;
    }
  }

  function classify({annualHours, available, missing}, percent) {
    const balance = available - annualHours;
    const cutoff = available * percent / 100;
    if (balance < 0 && -balance >= cutoff) {
      return {rank: 0, label: missing ? "Significantly over capacity with partial inputs" : "Significantly over capacity"};
    }
    if (balance < 0) return {rank: 1, label: missing ? "Over capacity with partial inputs" : "Over capacity"};
    if (missing) return {rank: 2, label: "Needs more inputs"};
    if (balance > 0 && balance >= cutoff) return {rank: 3, label: "Significant possible spare capacity"};
    if (balance > 0) return {rank: 4, label: "Possible spare capacity"};
    return {rank: 5, label: "At capacity"};
  }

  function renderComparison() {
    comparison.hidden = scenarios.size === 0;
    if (!validNumber(threshold)) {
      comparisonStatus.textContent = "Enter a whole percentage from 1 to 100 to classify scenarios.";
      scenarioTable.replaceChildren();
      return;
    }
    const ranked = [...scenarios].map(([key, scenario]) => ({
      key, scenario, rating: classify(scenario, threshold.valueAsNumber),
    })).sort((a, b) => a.rating.rank - b.rating.rank);
    const scenarioRows = ranked.map(({key, scenario, rating}) => {
      const row = document.createElement("tr");
      const name = document.createElement("th");
      name.scope = "row";
      name.textContent = scenario.label ? `${scenario.label} · ${scenario.role}` : scenario.role;
      const hours = document.createElement("td");
      hours.textContent = `${numbers.format(scenario.annualHours)} of ${numbers.format(scenario.available)} hours`;
      if (scenario.missing) hours.textContent += ` · ${scenario.missing} incomplete`;
      const status = document.createElement("td");
      const flag = document.createElement("strong");
      flag.textContent = rating.label;
      status.append(flag);
      const actions = document.createElement("td");
      const remove = document.createElement("button");
      remove.type = "button";
      remove.textContent = "Remove";
      remove.setAttribute("aria-label", `Remove ${name.textContent}`);
      remove.addEventListener("click", () => {
        scenarios.delete(key);
        renderComparison();
      });
      actions.append(remove);
      row.append(name, hours, status, actions);
      return row;
    });
    scenarioTable.replaceChildren(...scenarioRows);
    const above = ranked.filter(({rating}) => rating.rank === 0).length;
    const below = ranked.filter(({rating}) => rating.rank === 3).length;
    comparisonStatus.textContent = `${above} significantly over capacity · ${below} with significant possible spare capacity`;
  }

  add.addEventListener("click", () => {
    if (add.disabled) return;
    const name = label.value.trim();
    const scope = [employee.checked ? "with general employee duties" : "",
      proposals.checked ? "with proposed work" : ""].filter(Boolean);
    const roleLabel = [role.value, ...scope].join(" · ");
    scenarios.set(JSON.stringify([name, roleLabel]), {
      ...workloadTotals(), label: name, role: roleLabel, available: capacity.valueAsNumber,
    });
    renderComparison();
  });
  threshold.addEventListener("input", renderComparison);

  function updateWorkload(visible) {
    const example = examples[role.value];
    const eligible = visible.filter(({element}) => proposals.checked || !element.hasAttribute("data-workload-proposed"));
    staleCount = eligible.filter(({element}) => !element.hasAttribute("data-workload-label")
      && element.hasAttribute("data-workload-stale")).length;
    rows = eligible.filter(({element}) => element.hasAttribute("data-workload-label")).map(({element}) => {
      if (roleRows.has(element)) return roleRows.get(element);
      const line = document.createElement("li");
      const title = document.createElement("p");
      title.textContent = element.dataset.workloadLabel;
      if (element.dataset.teamHours) {
        title.textContent += ` · Planning example for the whole task: ${element.dataset.teamHours} staff hours.`;
      }
      const occurrences = field("Times this year");
      const effort = field("Hours for this role each time");
      const duty = example?.duties[element.dataset.duty];
      const oneTime = example?.one_time?.[element.id];
      let starting = null;
      if (duty && duty.role === element.dataset.dutyRole && duty.text === element.dataset.dutyText) {
        starting = duty;
      } else if (oneTime && oneTime.team_hours === element.dataset.teamHours
          && oneTime.text === element.dataset.workloadLabel) {
        starting = oneTime;
      }
      if (starting) {
        occurrences.input.value = starting.count;
        effort.input.value = starting.hours;
        title.textContent += ` · Example assumption: ${starting.note}`;
      }
      line.append(title, occurrences.label, " ", effort.label);
      const row = {line, element, count: occurrences.input, hours: effort.input};
      roleRows.set(element, row);
      return row;
    });
    entries.replaceChildren(...rows.map(({line}) => line));
    calculate();
  }

  function showRole() {
    const applicable = new Set([role.value]);
    if (["Elementary school principal", "Middle school principal", "High school principal"].includes(role.value)) {
      applicable.add("Building principal");
    }
    if (employee.checked) applicable.add("Employee");
    const visible = tasks.filter((task) => {
      const show = !role.value || task.roles.some((name) => applicable.has(name));
      task.element.hidden = !show;
      return show;
    });
    for (const group of groups) {
      const matches = group.querySelectorAll("[data-task-roles]:not([hidden])").length;
      group.hidden = matches === 0;
      group.querySelector("[data-task-group-count]").textContent = `(${matches})`;
    }
    count.textContent = `${visible.length} tasks and duties shown.`;
    workload.hidden = !role.value;
    updateWorkload(role.value ? visible : []);
  }

  function followLink() {
    if (!location.hash) return;
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      return;
    }
    const target = document.getElementById(id);
    const group = target?.closest("[data-task-group]");
    if (!group) return;
    if (target.closest("[hidden]") && role.value) {
      role.value = "";
      loadRole();
    }
    group.open = true;
    target.scrollIntoView();
  }

  function loadRole() {
    const example = examples[role.value];
    capacity.value = example?.capacity ?? "";
    exampleNote.hidden = !example;
    exampleNote.textContent = example?.capacity_note ?? "";
    label.value = "";
    roleRows.clear();
    showRole();
  }
  role.addEventListener("change", loadRole);
  employee.addEventListener("change", showRole);
  proposals.addEventListener("change", showRole);
  entries.addEventListener("input", calculate);
  capacity.addEventListener("input", calculate);
  recompute.addEventListener("click", calculate);
  window.addEventListener("hashchange", followLink);
  loadRole();
  followLink();
  filters.hidden = false;
})();
