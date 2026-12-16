---
title: DCG annual workload map
description: Compare annual task hours with available time by role in the independent DCG case study.
permalink: /dcg-case-study/workflows/workload-map/
---

**Independent planning tool.** This map shows duties found in the register. Start with the sample hours and replace them with figures for your situation. Full workloads and available time need a role’s schedule and actual duty records.

[Open the task register and source links]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

[Annual chart](#annual-hours-by-role) · [Recurring duties and weekly capacity](#recurring-workload) · [Manual weekly comparison](#weekly-workload) · [Teacher pilot](#teacher-workload-pilot)

<details class="dcg-workload-section" id="teacher-workload-pilot" markdown="1">
<summary><h2>Teacher workload pilot</h2></summary>

### Scheduled teaching and regular work

The Board approved the negotiated master agreement on April 27. The saved agreement lists 193 contract days, including in-service days and holidays (PDF p. 11). It describes a workday of up to eight consecutive hours under Article 8, with at least 24 minutes of duty-free lunch, and planning during contract hours on regular days (PDF pp. 17–18). These figures leave annual classroom hours unverified.

### Duties within that time

Daily attendance, curriculum delivery, planning, assessment and student supports can take time already in the schedule. Use the actual school timetable to assign minutes once. The Teacher row lists all mapped entries and their starting timing categories.

### Extra or after-hours work

The agreement allows up to four required evening meetings of up to three hours each. That is a ceiling of 12 meeting hours before any early departures or schedule adjustments. The agreement also specifies pay for curriculum or staff development outside the regular contract. Actual hours need meeting records or additional assignments.

### Event-triggered and assignment-specific work

Threat reports, classroom removals, field trips, performances and similar duties depend on what happens and who is assigned. Annual counts, time per event and overlap with the scheduled day still need evidence.

The Board approved the 2026–27 district calendar in January. The December packet contains a proposed amendment. The saved employee handbook gives building attendance windows and refers conflicts to the applicable contract or policy. Its exact approved edition remains unresolved. Policy 601.02 describes the student day. A teacher’s classroom assignment still needs their building timetable and assignment. [April 27 agreement vote]({{ '/board-portal/2026-04-27.html' | relative_url }}) · [January 26 calendar vote]({{ '/board-portal/2026-01-26.html' | relative_url }}) · [December packet]({{ '/board-portal/2026-12-14.html' | relative_url }}) · [Saved handbook review](https://github.com/rubelw/dcg_goal_alignment/blob/main/dcg-current/2026-12-12-handbook-workflow-review.md#employee) · [Policy 601.02](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/601-02.md).

</details>

<details class="dcg-workload-section" id="annual-hours-by-role">
<summary><h2>Annual hours by role</h2></summary>

<p id="workload-map-preview">The chart uses JavaScript. The task register lists the duties and source links.</p>

<div id="dcg-workload-map" hidden>
  <fieldset>
    <legend>Choose which duties to count</legend>
    <label><input type="checkbox" id="map-specific" checked> Position-specific duties</label>
    <label><input type="checkbox" id="map-general"> General employee duties</label>
  </fieldset>
  <p>Enter hours for work outside time already counted. Add regular work, such as classroom teaching, to a separate schedule first. Use the same duty scope for the hours needed and the hours available. Changing duty groups resets the suggested time budget for that selection. A gray bar shows the planning scenario. Enter available time to check for a shortfall or spare time.</p>
  <p>Red shows a shortfall. Blue shows possible spare time for the selected work. A blank bar means the comparison has no hours to display.</p>
  <button type="button" id="map-reset">Reset hours</button>
  <p id="map-summary" role="status"></p>
  <p><a href="#weekly-workload">Check a typical or peak week</a></p>
  <div class="dcg-load-scale" aria-hidden="true"><span>0%</span><span>100% · Available hours</span><span>200%</span></div>
  <ul id="map-roles" role="list" aria-label="Annual workload chart by role"></ul>
</div>

<h3 id="how-the-chart-handles-every-role">How the chart handles every role</h3>

<p>Each role starts with a planning scenario. For most roles it allows one occurrence per mapped duty, using a sample time by topic. Three roles use their saved task-by-task examples for mapped duties. The Teacher scenario skips regular work already counted in the schedule and uses one occurrence for each mapped event or assignment. The one-occurrence assumption does not establish annual frequency.</p>

<p>The starting values allow 30 minutes per assigned rollout or gap task to review the work. They leave completion effort and staff shares open. General employee duties are a separate group. When selected, the model adds one sample occurrence per mapped general duty without repeating an entry already mapped to that position. Suggested budgets round the selected hours up to a whole hour. Actual annual workload and available time remain unverified.</p>
</details>

<details class="dcg-workload-section" id="recurring-workload">
  <summary><h2 id="recurring-workload-heading">Recurring duties and selected-week capacity</h2></summary>
  <p>Choose a week to see all {{ site.data.dcg_policy_impacts.roles.size }} roles. Open <a href="#recurring-role-heading">Role details</a> to load a planning example for one role and check its duties and sources. Each value counts in the chart only after you confirm it for that week.</p>
  <p>Enter scheduled work once. Add only duties outside that work block. For shared work, enter the hours for this role’s part. Changes are planning inputs and stay on this page until it reloads.</p>
  <p><a href="{{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }}">Open the task register</a> · <a href="https://github.com/rubelw/dcg_goal_alignment/blob/main/sources/dcg/job-descriptions/2026-12-12/duties-crosswalk.md">Check the job-description crosswalk</a></p>
  <noscript><p>Enable JavaScript to use the recurring-duty chart.</p></noscript>
  <div id="recurring-workload-controls" hidden>
    <label>Week starting <input id="recurring-week" type="date"></label>
    <p id="recurring-summary" role="status"></p>
    <details class="dcg-workload-section" id="recurring-chart-section">
      <summary>Selected-week chart by role</summary>
    <p><label><input type="checkbox" id="recurring-show-samples" checked> Show mapped-work reference bars where hours are missing</label></p>
    <p>Bars share a scale in hours. Blue shows scheduled work, purple shows timed duties outside it, and the dark line marks entered available hours. Gray shows either mapped-work reference hours or estimated extra hours awaiting confirmation. Gray hours stay out of the capacity calculation.</p>
    <div id="recurring-axis" class="weekly-sample-axis" aria-hidden="true"></div>
    <ul id="recurring-chart" role="list" aria-label="Selected-week hours by role"></ul>
    </details>
    <h3 id="recurring-role-heading" tabindex="-1">Role details</h3>
    <label for="recurring-role">Role</label> <select id="recurring-role"></select>
    <p id="recurring-schedule-evidence"></p>
    <p><a href="https://github.com/rubelw/dcg_goal_alignment/blob/main/sources/dcg/job-descriptions/2026-12-12/weekly-schedule-review.md">See the role schedule evidence</a>.</p>
    <button type="button" id="recurring-load-schedule-example" hidden aria-controls="recurring-available recurring-scheduled">Load planning example</button>
    <div class="dcg-load-inputs">
      <label>Available hours this week <input id="recurring-available" type="number" min="0" step="any"></label>
      <label>Work already in the schedule, in hours <input id="recurring-scheduled" type="number" min="0" step="any"></label>
    </div>
    <p id="recurring-schedule-status" role="status"></p>
    <p><a href="#teacher-workload-pilot">See the Teacher contract and handbook evidence behind the regular-week example</a>.</p>
    <button type="button" id="recurring-confirm-available" hidden>Confirm available hours for this week</button>
    <button type="button" id="recurring-confirm-scheduled" hidden>Confirm scheduled work hours for this week</button>
    <p><label><input id="recurring-complete" type="checkbox"> I have accounted for major duties this week</label></p>
    <p>Set a start date for a repeating rule. Each scheduled weekday starts with Monday through Friday. Use the actual school or work calendar to correct the count for breaks or days off. Enter the actual occurrence count if there is a holiday, a changed due date, or an event. Use zero only when you know the duty does not apply this week. Duration defaults are planning estimates. Confirm the occurrence, time, and overlap before entering a figure for the capacity check.</p>
    <ul id="recurring-duties"></ul>
  </div>
</details>

<details class="dcg-workload-section" id="weekly-workload">
  <summary><h2 id="weekly-workload-heading">Weekly workload by role</h2></summary>
  <p><a href="#recurring-workload">See the recurring-duty register and selected-week chart</a></p>
  <p>Use this view for any role in the register. Enter the hours available for the same person, position or team whose duties you count. Use their schedule for that week, with leave and time off accounted for. Count regular work, outside events and additional tasks once.</p>
  <p>Check typical and peak weeks. A repeated shortfall, work outside the schedule or work deferred can help identify where coverage needs a closer look. Use role-level figures and keep personal details out. Entries stay on this page until it reloads.</p>
  <noscript><p>Enable JavaScript to enter and compare weekly workloads.</p></noscript>
  <details class="dcg-workload-section" id="weekly-workload-samples" hidden>
    <summary><h3 id="weekly-sample-heading">Mapped-work sample</h3></summary>
    <label>Weeks to spread the mapped-work sample across <input id="weekly-sample-weeks" type="number" min="1" max="53" step="1" value="40" required></label>
    <p><strong>Regular weekly hours are unverified for all roles.</strong> The bars show only the work in the annual sample, averaged over 40 weeks. They leave out regular work outside that sample and do not show when events actually fall. The view opens to the current week in Central time.</p>
    <p>Use the <a href="https://github.com/rubelw/dcg_goal_alignment/blob/main/sources/dcg/job-descriptions/2026-12-12/duties-crosswalk.md">job description and policy crosswalk</a> to identify assigned work. Confirm the schedule and how long each duty takes before estimating a full week. For a role or group without a matching job description, use its applicable assignment or schedule.</p>
    <p><a href="#weekly-workload-form">Enter or edit a dated week</a></p>
    <p class="weekly-sample-key"><span>Mapped duties</span><span>Additional task review</span></p>
    <div class="weekly-sample-axis" id="weekly-sample-axis" aria-hidden="true"></div>
    <ul id="weekly-sample-roles" role="list" aria-label="Weekly sample workload by role"></ul>
  </details>
  <form id="weekly-workload-form" hidden>
    <div class="dcg-load-inputs">
      <label>Role or group <select name="role" required></select></label>
      <label>Week starting <input name="week" type="date" required></label>
      <label>Available hours <input name="available" type="number" min="0" step="any"></label>
      <label>Regular or mapped duty hours <input name="regular" type="number" min="0" step="any"></label>
      <label>Event and additional duty hours <input name="extra" type="number" min="0" step="any"></label>
      <label>Hours worked outside the schedule <input name="outside" type="number" min="0" step="any"></label>
      <label>Work deferred <input name="deferred" type="text" maxlength="160"></label>
    </div>
    <p id="weekly-sample-summary" role="status"></p>
    <button type="button" id="weekly-use-sample">Load mapped-work sample</button>
    <button type="button" id="weekly-enter-regular">Clear sample and enter full-week duties</button>
    <p>New entries start with the mapped sample. Clear it to enter the full week. Saved sample weeks are counted separately. Enter zero when there are no hours in a duty group. Leave the field blank when hours are unknown. Outside hours describe work already done. They do not add to the required hours.</p>
    <button type="submit">Save or update week</button>
    <button type="button" id="weekly-workload-remove">Remove selected week</button>
    <p id="weekly-workload-summary" role="status"></p>
    <p>The line on each bar marks that week’s available hours. Red shows a shortfall and blue shows time left over.</p>
    <ul id="weekly-workload-weeks"></ul>
    <h3>Roles with saved weeks on this page</h3>
    <ul id="weekly-workload-overview"></ul>
  </form>
</details>

<style>
.dcg-workload-section {
  border: 1px solid var(--line);
  border-radius: .35rem;
  margin-block: .7rem;
}
.dcg-workload-section > summary {
  cursor: pointer;
  padding: .7rem .85rem;
}
.dcg-workload-section > summary h2, .dcg-workload-section > summary h3 {
  display: inline;
  margin: 0;
  font-size: 1.1rem;
}
.dcg-workload-section > summary:focus-visible { outline-offset: -3px; }
.dcg-workload-section[open] > summary { border-block-end: 1px solid var(--line); }
.dcg-workload-section > :not(summary) { margin-inline: .85rem; }
.dcg-workload-section[hidden] { display: none; }
</style>

<script id="workload-map-examples" type="application/json">{{ site.data.dcg_workload_examples | jsonify }}</script>
<script id="workload-map-model" type="application/json">{{ site.data.dcg_workload_model | jsonify }}</script>
<script id="workload-map-register" type="application/json">{"roles":{{ site.data.dcg_policy_impacts.roles | jsonify }},"duties":{{ site.data.dcg_policy_impacts.duties | jsonify }},"tasks":{{ site.data.dcg_policy_impacts.tasks | jsonify }},"gaps":{{ site.data.dcg_policy_impacts.gap_tasks | jsonify }}}</script>
{% assign workload_revision = site.github.build_revision | default: 'recurring-schedule-v16' %}
<script src="{{ '/dcg-workload-map.js' | relative_url }}?v={{ workload_revision }}" defer></script>

<script id="workload-recurring-data" type="application/json">{{ site.data.dcg_recurring_duties | jsonify }}</script>
<script id="workload-workflow-base" type="application/json">{{ '/dcg-case-study/workflows/' | relative_url | jsonify }}</script>
<script src="{{ '/dcg-recurring-workload.js' | relative_url }}?v={{ workload_revision }}-school-week-examples-8" defer></script>


<script>
document.addEventListener("DOMContentLoaded", () => {
  function openWorkloadSection() {
    if (!location.hash) return;
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      return;
    }
    const target = document.getElementById(id);
    const section = target?.closest(".dcg-workload-section");
    if (!section) return;
    section.open = true;
    const parent = section.parentElement.closest(".dcg-workload-section");
    if (parent) parent.open = true;
    target.scrollIntoView();
  }
  window.addEventListener("hashchange", openWorkloadSection);
  openWorkloadSection();
});
</script>
