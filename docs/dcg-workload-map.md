---
title: DCG annual workload map
description: Compare annual task hours with available time by role in the independent DCG case study.
permalink: /dcg-case-study/workflows/workload-map/
---

**Independent planning tool.** Compare the annual work entered for each role with the time available for that work. The Activities director starts with the task register’s planning example. Actual district workloads and available hours still need evidence.

[Open the task register and see the task-by-task assumptions]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

<div id="dcg-workload-map" hidden>
  <fieldset>
    <legend>Choose which duties to count</legend>
    <label><input type="checkbox" id="map-specific" checked> Position-specific duties</label>
    <label><input type="checkbox" id="map-general"> General employee duties</label>
  </fieldset>
  <p>The vertical line represents <strong>100% of available hours</strong>. Red marks work over the line. Blue marks possible spare hours. If a group has no estimate, the map leaves the result open unless the known hours already exceed capacity.</p>
  <p><label><input type="checkbox" id="map-show-open"> Show roles without estimates</label></p>
  <p id="map-summary" role="status"></p>
  <ul id="map-roles" role="list"></ul>
</div>

<noscript><p>The workload map needs JavaScript. The task register lists the duties and planning assumptions.</p></noscript>

<script id="workload-map-examples" type="application/json">{{ site.data.dcg_workload_examples | jsonify }}</script>
<script id="workload-map-register" type="application/json">{"roles":{{ site.data.dcg_policy_impacts.roles | jsonify }},"duties":{{ site.data.dcg_policy_impacts.duties | jsonify }}}</script>
<script src="{{ '/dcg-workload-map.js' | relative_url }}" defer></script>
