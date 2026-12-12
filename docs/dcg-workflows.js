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
    count.textContent = visible
      ? `${visible} ${visible === 1 ? "workflow" : "workflows"}`
      : "No workflows match. Choose another category or role.";
  }

  category.addEventListener("change", showMatches);
  role.addEventListener("change", showMatches);
  showMatches();
  filters.hidden = false;
})();
