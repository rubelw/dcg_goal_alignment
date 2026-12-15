---
title: DCG process evaluations
description: Find checklists and fictional practice cases by DCG workflow category.
permalink: /dcg-case-study/process-evaluations/
---

{% assign workflows = site.data.dcg_workflows %}
{% assign categories = workflows | map: "category" | uniq | sort %}

[Process gaps and what to fix first]({{ '/dcg-case-study/process-evaluations/gaps/' | relative_url }}) · [Full tabletop results]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }})

Choose a category to find a checklist for any of the {{ workflows.size }} procedures in the DCG workflow catalog. Each checklist shows who acts, what evidence to look for, and how to mark a fictional case **Pass**, **Fail**, or **Open**. Some procedures also have a detailed tabletop.

<h2 id="browse-categories">Browse by category</h2>
<ul class="dcg-process-categories">
{% for category in categories %}
  {% assign items = workflows | where: "category", category %}
  {% assign slug = category | slugify %}
  {% assign route = '/dcg-case-study/process-evaluations/categories/' | append: slug | append: '/' %}
  <li><a href="{{ route | relative_url }}">{{ category | escape }}</a> <span>{{ items.size }}{% if items.size == 1 %} process{% else %} processes{% endif %}</span></li>
{% endfor %}
</ul>

<p><a href="{{ '/dcg-case-study/workflows/' | relative_url }}">Find a workflow by role</a> · <a href="{{ '/dcg-case-study/workflows/gaps/' | relative_url }}">See open workflow gaps</a></p>

<details class="dcg-index-previous">
  <summary>Find an earlier index heading</summary>
  <ul>
    <li id="student-safety-and-support"><a href="{{ '/dcg-case-study/process-evaluations/categories/student-safety-and-discipline/' | relative_url }}">Student safety and support</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/student-support-and-access/' | relative_url }}">Student support and access</a></li>
    <li id="employee-support"><a href="{{ '/dcg-case-study/process-evaluations/employee-leave/' | relative_url }}">Workplace injury and employee leave</a></li>
    <li id="school-improvement-and-board-oversight"><a href="{{ '/dcg-case-study/process-evaluations/categories/instruction-and-curriculum/' | relative_url }}">School improvement</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/board-governance/' | relative_url }}">Board oversight</a></li>
    <li id="more-process-checklists"><a href="#browse-categories">All process categories</a></li>
    <li id="teacher-practice-and-support"><a href="{{ '/dcg-case-study/process-evaluations/categories/staff-learning-and-evaluation/' | relative_url }}">Staff learning and evaluation</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/staffing-and-personnel/' | relative_url }}">Staffing and personnel</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/instruction-and-curriculum/' | relative_url }}">Instruction and curriculum</a></li>
    <li id="parent-and-family-processes"><a href="{{ '/dcg-case-study/process-evaluations/categories/attendance-and-enrollment/' | relative_url }}">Attendance and enrollment</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/student-support-and-access/' | relative_url }}">Student support and access</a> · <a href="{{ '/dcg-case-study/process-evaluations/categories/student-activities/' | relative_url }}">Student activities</a></li>
  </ul>
</details>

<style>
.dcg-process-categories {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 14rem), 1fr));
  gap: .65rem;
  list-style: none;
  padding: 0;
}
.dcg-process-categories li {
  display: grid;
  gap: .25rem;
  margin: 0;
  padding: .65rem .85rem;
  border: 1px solid #a8b6c2;
  border-radius: .4rem;
}
.dcg-process-categories span { font-size: .9em; }
.dcg-index-previous summary { cursor: pointer; }
</style>

<script>
  function openEarlierHeading() {
    const target = document.getElementById(location.hash.slice(1));
    const earlier = target && target.closest('.dcg-index-previous');
    if (earlier) {
      earlier.open = true;
      target.scrollIntoView();
    }
  }
  openEarlierHeading();
  window.addEventListener('hashchange', openEarlierHeading);
</script>
