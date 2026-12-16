(() => {
  const filters = document.querySelector("#workflow-filters");
  const category = document.querySelector("#workflow-category");
  const role = document.querySelector("#workflow-role");
  const count = document.querySelector("#workflow-count");
  const workflows = [...document.querySelectorAll("[data-workflow]")].map((element) => ({
    element,
    category: element.dataset.category,
    roles: JSON.parse(element.dataset.roles),
  }));
  const groups = [...document.querySelectorAll("[data-workflow-group]")];
  const categories = [...category.options];
  const roles = [...role.options];

  function populate(select, options, available) {
    const selected = select.value;
    select.replaceChildren(...options.filter((option) => !option.value || available.has(option.value)));
    select.value = available.has(selected) ? selected : "";
  }

  function showMatches() {
    // Drop an incompatible selection restored by the browser before building either menu.
    if (category.value && role.value
        && !workflows.some((item) => item.category === category.value && item.roles.includes(role.value))) {
      category.value = "";
    }
    populate(category, categories, new Set(workflows
      .filter((item) => !role.value || item.roles.includes(role.value))
      .map((item) => item.category)));
    populate(role, roles, new Set(workflows
      .filter((item) => !category.value || item.category === category.value)
      .flatMap((item) => item.roles)));
    let visible = 0;
    for (const workflow of workflows) {
      const matches = (!category.value || workflow.category === category.value)
        && (!role.value || workflow.roles.includes(role.value));
      workflow.element.hidden = !matches;
      if (matches) visible += 1;
    }
    for (const group of groups) {
      const matches = group.querySelectorAll("[data-workflow]:not([hidden])").length;
      group.hidden = matches === 0;
      group.querySelector("[data-workflow-group-count]").textContent = `(${matches})`;
    }
    count.textContent = visible
      ? `${visible} ${visible === 1 ? "workflow" : "workflows"}`
      : "No workflows match. Choose another category or role.";
  }

  function openLinkedWorkflow() {
    if (!location.hash) return;
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      return;
    }
    const workflow = document.getElementById(id)?.closest("[data-workflow]");
    if (!workflow) return;
    if (workflow.hidden) {
      category.value = "";
      role.value = "";
      showMatches();
    }
    workflow.closest("[data-workflow-group]").open = true;
    workflow.open = true;
    workflow.scrollIntoView();
  }

  category.addEventListener("change", () => {
    showMatches();
    if (category.value) {
      document.querySelector("[data-workflow-group]:not([hidden])").open = true;
    }
  });
  role.addEventListener("change", showMatches);
  showMatches();
  filters.hidden = false;
  openLinkedWorkflow();
  window.addEventListener("hashchange", openLinkedWorkflow);
})();
