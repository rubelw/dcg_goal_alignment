---
title: DCG annual workload map
description: Compare annual task hours with available time by role in the independent DCG case study.
permalink: /dcg-case-study/workflows/workload-map/
---

**Independent planning tool.** This map shows duties found in the register. Enter only work hours that need a separate time budget. Full workloads and available time need a role’s schedule and actual duty records.

[Open the task register and source links]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

## Teacher workload pilot

| Work | What the saved records support |
| --- | --- |
| Scheduled teaching and regular work | The Board approved the negotiated master agreement on April 27. The saved agreement lists 193 contract days, including in-service days and holidays (PDF p. 11). It describes a workday of up to eight consecutive hours under Article 8, with at least 24 minutes of duty-free lunch, and planning during contract hours on regular days (PDF pp. 17–18). These figures leave annual classroom hours unverified. |
| Duties within that time | Daily attendance, curriculum delivery, planning, assessment and student supports can take time already in the schedule. Use the actual school timetable to assign minutes once. The Teacher row lists all mapped entries and their starting timing categories. |
| Extra or after-hours work | The agreement allows up to four required evening meetings of up to three hours each. That is a ceiling of 12 meeting hours before any early departures or schedule adjustments. The agreement also specifies pay for curriculum or staff development outside the regular contract. Actual hours need meeting records or additional assignments. |
| Event-triggered and assignment-specific work | Threat reports, classroom removals, field trips, performances and similar duties depend on what happens and who is assigned. Annual counts, time per event and overlap with the scheduled day still need evidence. |

The Board approved the 2026–27 district calendar in January. The December packet contains a proposed amendment. The saved employee handbook gives building attendance windows and refers conflicts to the applicable contract or policy. Its exact approved edition remains unresolved. Policy 601.02 describes the student day. A teacher’s classroom assignment still needs their building timetable and assignment. [April 27 agreement vote]({{ '/board-portal/2026-04-27.html' | relative_url }}) · [January 26 calendar vote]({{ '/board-portal/2026-01-26.html' | relative_url }}) · [December packet]({{ '/board-portal/2026-12-14.html' | relative_url }}) · [Saved handbook review](https://github.com/rubelw/dcg_goal_alignment/blob/main/dcg-current/2026-12-12-handbook-workflow-review.md#employee) · [Policy 601.02](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/601-02.md).

<h2>Annual hours by role</h2>

<p id="workload-map-preview">The chart uses JavaScript. The task register lists the duties and source links.</p>

<div id="dcg-workload-map" hidden>
  <fieldset>
    <legend>Choose which duties to count</legend>
    <label><input type="checkbox" id="map-specific" checked> Position-specific duties</label>
    <label><input type="checkbox" id="map-general"> General employee duties</label>
  </fieldset>
  <p>Enter hours for work outside time already counted. Add regular work, such as classroom teaching, to a separate schedule first. Use the same duty scope for the hours needed and the hours available. Changing duty groups clears the available-hours input.</p>
  <p>Red shows a shortfall. Blue shows possible spare time for the selected work. A blank bar means the comparison needs inputs.</p>
  <button type="button" id="map-reset">Clear entered hours</button>
  <p id="map-summary" role="status"></p>
  <div class="dcg-load-scale" aria-hidden="true"><span>0%</span><span>100% · Available hours</span><span>200%</span></div>
  <ul id="map-roles" role="list" aria-label="Annual workload chart by role"></ul>
</div>

### How the chart handles every role

Each row uses the register to identify mapped duties and rollout or gap tasks. Shared work needs a role’s own share. A proposed task with a team estimate still needs an individual time estimate. The chart leaves hours open until you enter them. Where general employee duties apply, enter only the work that is separate from the position hours already entered.

<script id="workload-map-model" type="application/json">{{ site.data.dcg_workload_model | jsonify }}</script>
<script id="workload-map-register" type="application/json">{"roles":{{ site.data.dcg_policy_impacts.roles | jsonify }},"duties":{{ site.data.dcg_policy_impacts.duties | jsonify }},"tasks":{{ site.data.dcg_policy_impacts.tasks | jsonify }},"gaps":{{ site.data.dcg_policy_impacts.gap_tasks | jsonify }}}</script>
{% assign workload_revision = site.github.build_revision | default: 'evidence-scope-v5' %}
<script src="{{ '/dcg-workload-map.js' | relative_url }}?v={{ workload_revision }}" defer></script>
