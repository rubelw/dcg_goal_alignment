(() => {
  const filters = document.querySelector("#dcg-task-filters");
  const role = document.querySelector("#dcg-task-role");
  const employee = document.querySelector("#dcg-task-employee");
  const count = document.querySelector("#dcg-task-count");
  const workload = document.querySelector("#dcg-workload");
  const capacity = document.querySelector("#dcg-workload-capacity");
  const proposals = document.querySelector("#dcg-workload-proposals");
  const result = document.querySelector("#dcg-workload-result");
  const entries = document.querySelector("#dcg-workload-entries");
  const tasks = [...document.querySelectorAll("[data-task-roles]")].map((element) => ({
    element,
    roles: JSON.parse(element.dataset.taskRoles),
  }));
  const groups = [...document.querySelectorAll("[data-task-group]")];
  let rows = [];
  let staleCount = 0;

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

  function calculate() {
    const numbers = new Intl.NumberFormat(undefined, {maximumFractionDigits: 2});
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
      result.textContent = `${total} The tasks entered leave ${numbers.format(balance)} hours of possible capacity for more work.`;
    } else {
      result.textContent = `${total} The tasks entered use all available hours.`;
    }
  }

  function updateWorkload(visible) {
    const previous = new Map(rows.map((row) => [row.element, row]));
    const eligible = visible.filter(({element}) => proposals.checked || !element.hasAttribute("data-workload-proposed"));
    staleCount = eligible.filter(({element}) => !element.hasAttribute("data-workload-label")
      && element.hasAttribute("data-workload-stale")).length;
    rows = eligible.filter(({element}) => element.hasAttribute("data-workload-label")).map(({element}) => {
      if (previous.has(element)) return previous.get(element);
      const line = document.createElement("li");
      const title = document.createElement("p");
      title.textContent = element.dataset.workloadLabel;
      if (element.dataset.teamHours) {
        title.textContent += ` · Planning example for the whole task: ${element.dataset.teamHours} staff hours.`;
      }
      const occurrences = field("Times this year");
      const effort = field("Hours for this role each time");
      line.append(title, occurrences.label, " ", effort.label);
      return {line, element, count: occurrences.input, hours: effort.input};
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
      group.hidden = !group.querySelector("[data-task-roles]:not([hidden])");
      if (group.tagName === "DETAILS" && role.value) group.open = !group.hidden;
    }
    count.textContent = `${visible.length} tasks and duties shown.`;
    workload.hidden = !role.value;
    updateWorkload(role.value ? visible : []);
  }

  function followLink() {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.closest("[hidden]") && role.value) {
      role.value = "";
      showRole();
      target.scrollIntoView();
    }
  }

  role.addEventListener("change", showRole);
  employee.addEventListener("change", showRole);
  proposals.addEventListener("change", showRole);
  entries.addEventListener("input", calculate);
  capacity.addEventListener("input", calculate);
  window.addEventListener("hashchange", followLink);
  showRole();
  followLink();
  filters.hidden = false;
})();
