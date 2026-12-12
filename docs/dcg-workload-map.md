---
title: DCG annual workload map
description: Compare annual task hours with available time by role in the independent DCG case study.
permalink: /dcg-case-study/workflows/workload-map/
---

**Independent planning tool.** Compare the annual work entered for each role with the time available for that work. Every role starts with editable sample hours for the work listed in the register. Actual district workloads and available hours still need evidence.

[Open the task register and see the task-by-task assumptions]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

{% assign example = site.data.dcg_workload_examples["Activities director"] %}
{% assign default_hours = 0 %}
{% assign matched_duties = 0 %}
{% assign valid_default = true %}
{% for duty in site.data.dcg_policy_impacts.duties %}
  {% if duty.roles contains "Activities director" %}
    {% assign estimate = example.duties[duty.workflow] %}
    {% if duty.stale or estimate.role != duty.role or estimate.text != duty.task %}
      {% assign valid_default = false %}
    {% else %}
      {% assign hours = estimate.count | times: estimate.hours %}
      {% assign default_hours = default_hours | plus: hours %}
      {% assign matched_duties = matched_duties | plus: 1 %}
    {% endif %}
  {% endif %}
{% endfor %}

<h2>Annual hours by role</h2>

<section id="workload-map-preview" aria-label="Saved workload example">
  {% if valid_default and matched_duties > 0 and matched_duties == example.duties.size and example.capacity > 0 %}
    {% assign bar_width = default_hours | times: 50.0 | divided_by: example.capacity | at_most: 100 %}
    <h3>Activities director</h3>
    <p><strong>{{ default_hours }} of {{ example.capacity }} hours</strong> in the saved planning example.</p>
    <svg class="dcg-load-chart" width="100%" height="26" viewBox="0 0 200 26" preserveAspectRatio="none" aria-hidden="true">
      <rect width="200" height="26" rx="2" fill="#e2e8ef"></rect>
      <rect width="{{ bar_width | times: 2 }}" height="26" fill="#165b8d"></rect>
      <path d="M100 0V26" stroke="#172438" stroke-width="2" vector-effect="non-scaling-stroke"></path>
    </svg>
    <p>The vertical line marks 100% of available hours.</p>
  {% endif %}
  <p>The interactive chart shows the other roles’ estimated task hours. Use the task register to review their duties if the chart does not load.</p>
</section>

<div id="dcg-workload-map" hidden>
  <fieldset>
    <legend>Choose which duties to count</legend>
    <label><input type="checkbox" id="map-specific" checked> Position-specific duties</label>
    <label><input type="checkbox" id="map-general"> General employee duties</label>
  </fieldset>
  <p>The vertical line represents <strong>100% of available hours</strong>. Red marks work over the line. Blue marks possible spare hours. If a group has no estimate, the map leaves the result open unless the known hours already exceed capacity.</p>
  <p>A 40-hour week over 52 weeks gives 2,080 scheduled hours before leave and other work. Replace the suggested budget with the annual hours available for the duties you selected. Changing the duty selection resets the budget for the new scope.</p>
  <p>Open <strong>Edit hours</strong> to see each role’s assumptions. A gray bar shows estimated work against a suggested budget. The suggestion rounds the estimated hours up to a whole hour. Enter available hours to check capacity.</p>
  <button type="button" id="map-reset">Reset to sample hours</button>
  <p id="map-summary" role="status"></p>
  <div class="dcg-load-scale" aria-hidden="true"><span>0%</span><span>100% · Available hours</span><span>200%</span></div>
  <ul id="map-roles" role="list" aria-label="Annual workload chart by role"></ul>
</div>

### How the starting hours were estimated

Three roles use task-by-task examples from the register. Other roles use sample counts and time per duty by topic. The three detailed examples include sample time budgets for their listed position duties. Those budgets apply only when those duties are shown on their own. The other roles start with a suggested budget based on their task estimates. Actual available time remains unverified until you supply a figure for comparison.

For roles with only proposed rollout or gap work, the chart shows a one-time planning scenario. It uses one-quarter of the midpoint of each saved team estimate as a sample role share. These are proposed tasks, with no confirmed staff assignments. Where general employee duties apply, the chart can add their separate sample hours.

<script id="workload-map-examples" type="application/json">{{ site.data.dcg_workload_examples | jsonify }}</script>
<script id="workload-map-model" type="application/json">{{ site.data.dcg_workload_model | jsonify }}</script>
<script id="workload-map-register" type="application/json">{"roles":{{ site.data.dcg_policy_impacts.roles | jsonify }},"duties":{{ site.data.dcg_policy_impacts.duties | jsonify }},"tasks":{{ site.data.dcg_policy_impacts.tasks | jsonify }},"gaps":{{ site.data.dcg_policy_impacts.gap_tasks | jsonify }}}</script>
{% assign workload_revision = site.github.build_revision | default: 'planning-budget-v4' %}
<script src="{{ '/dcg-workload-map.js' | relative_url }}?v={{ workload_revision }}" defer></script>
