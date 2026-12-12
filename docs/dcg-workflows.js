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

  function showMatches() {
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
