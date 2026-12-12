---
title: DCG annual workload map
description: Compare annual task hours with available time by role in the independent DCG case study.
permalink: /dcg-case-study/workflows/workload-map/
---

**Independent planning tool.** Compare the annual work entered for each role with the time available for that work. The Activities director starts with the task register’s planning example. Actual district workloads and available hours still need evidence.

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

<section id="workload-map-preview" aria-labelledby="workload-map-preview-heading">
  <h2 id="workload-map-preview-heading">Annual hours by role</h2>
  {% if valid_default and matched_duties > 0 and matched_duties == example.duties.size and example.capacity > 0 %}
    {% assign bar_width = default_hours | times: 50.0 | divided_by: example.capacity | at_most: 100 %}
    <h3>Activities director</h3>
    <p><strong>{{ default_hours }} of {{ example.capacity }} hours</strong> in the saved planning example.</p>
    <div class="dcg-load-track" aria-hidden="true"><div style="width: {{ bar_width }}%"></div></div>
    <p>The vertical line marks 100% of available hours.</p>
  {% endif %}
  <p>Other roles need hour estimates. If the interactive chart does not load, use the task register to review their duties.</p>
</section>

<div id="dcg-workload-map" hidden>
  <h2>Annual hours by role</h2>
  <fieldset>
    <legend>Choose which duties to count</legend>
    <label><input type="checkbox" id="map-specific" checked> Position-specific duties</label>
    <label><input type="checkbox" id="map-general"> General employee duties</label>
  </fieldset>
  <p>The vertical line represents <strong>100% of available hours</strong>. Red marks work over the line. Blue marks possible spare hours. If a group has no estimate, the map leaves the result open unless the known hours already exceed capacity.</p>
  <p><label><input type="checkbox" id="map-show-open"> Show all roles, including those that need estimates</label></p>
  <p id="map-summary" role="status"></p>
  <ul id="map-roles" role="list"></ul>
</div>

<script id="workload-map-examples" type="application/json">{{ site.data.dcg_workload_examples | jsonify }}</script>
<script id="workload-map-register" type="application/json">{"roles":{{ site.data.dcg_policy_impacts.roles | jsonify }},"duties":{{ site.data.dcg_policy_impacts.duties | jsonify }}}</script>
<script src="{{ '/dcg-workload-map.js' | relative_url }}" defer></script>
