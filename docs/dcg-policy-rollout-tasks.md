---
title: DCG duties and task register
permalink: /dcg-case-study/workflows/policy-impacts/tasks/
---

[Compare roles on the annual workload map]({{ '/dcg-case-study/workflows/workload-map/' | relative_url }})

**Independent case-study task register.** Find duties from reviewed policies and handbooks, proposed rollout work, and steps to resolve gaps. The documented duties are a guide to the saved sources. Some apply only when an event occurs. Use the role filter to narrow the lists, then open a group to see its entries.

Roles for rollout work and gap checks are proposed. Verified adoption makes rollout work active for follow-up in the case study. Staff assignments, availability and completion need district evidence.

Use the [process evidence notes]({{ '/dcg-case-study/process-evaluations/gaps/' | relative_url }}) to check pending decisions, missing forms, and the state guidance cited for sensitive handoffs.

[Proposed policy impacts]({{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }}) · [Workflow gaps]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})

{% assign register = site.data.dcg_policy_impacts %}
{% assign tasks = register.tasks %}
{% assign departments = tasks | group_by: 'department' | sort: 'name' %}
{% assign duty_categories = register.duties | group_by: 'category' | sort: 'name' %}
{% assign draft_items = register.draft_reviews | group_by: 'item' | sort: 'name' %}
{% assign gap_priorities = register.gap_tasks | group_by: 'priority' | sort: 'name' %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}
{% assign workflow_base = '/dcg-case-study/workflows/' | relative_url %}
{% assign impact_base = '/dcg-case-study/workflows/policy-impacts/' | relative_url %}

<div id="dcg-task-filters" hidden>
  <label for="dcg-task-role">Role</label>
  <select id="dcg-task-role">
    <option value="">All roles</option>
    {% for role in register.roles %}<option>{{ role | escape }}</option>{% endfor %}
  </select>
  <label><input id="dcg-task-employee" type="checkbox"> Include general employee duties</label>
  <p id="dcg-task-count" role="status"></p>
</div>

[Documented duties](#documented-duties) · [Policy rollout tasks](#departments) · [Drafts awaiting review](#drafts-awaiting-review) · [Workflow gap tasks](#workflow-gap-tasks)

<section id="dcg-workload-comparison" hidden>
  <h2>Compare annual workload scenarios</h2>
  <p>Flag a scenario when its entered hours exceed or fall below available hours by at least the percentage below. A flag describes the hours entered. It takes a complete estimate to show possible spare capacity. Labels and inputs stay in this browser tab and clear on reload.</p>
  <label for="dcg-workload-threshold">Flag a gap of at least this percentage of available hours</label>
  <input id="dcg-workload-threshold" type="number" min="1" max="100" step="1" value="20">
  <p id="dcg-workload-comparison-status" role="status"></p>
  <div class="dcg-table-scroll" role="region" aria-label="Workload comparison table" tabindex="0">
  <table>
    <caption>Workload compared with available hours by scenario</caption>
    <thead><tr><th scope="col">Scenario</th><th scope="col">Entered and available hours</th><th scope="col">Result</th><th scope="col">Remove</th></tr></thead>
    <tbody id="dcg-workload-scenarios"></tbody>
  </table>
  </div>
</section>

<details id="dcg-workload" hidden>
  <summary>Check annual workload for the selected role</summary>
  <p>Select a role above. School-specific principal roles also include Building principal duties. Add general employee duties where they apply. Enter the hours available for this work after other duties, leave, and existing commitments. For shared tasks, enter only this role’s share. Enter 0 occurrences for a task that will not apply this year.</p>
  <p>Where a planning example is available, the calculator fills in editable values and shows a result as soon as you select the role. These values are case-study assumptions. Replace them with your own counts, staff time, and available hours. Fill in any rows left blank.</p>
  <label for="dcg-workload-capacity">Available staff hours per year</label>
  <input id="dcg-workload-capacity" type="number" min="0" step="any">
  <p id="dcg-workload-example" hidden></p>
  <p><label><input id="dcg-workload-proposals" type="checkbox"> Include proposed rollout and gap work</label></p>
  <button id="dcg-workload-recompute" type="button">Recompute workload</button>
  <p id="dcg-workload-result" role="status"></p>
  <p><label>Scenario label <input id="dcg-workload-label" type="text" placeholder="Optional, for example Principal A"></label>
    <button id="dcg-workload-add" type="button">Add to comparison</button></p>
  <p>Use this estimate to discuss workload. A task count alone cannot show burnout or spare capacity. Check peak weeks, coverage, and duties that are outside the catalog before adding work.</p>
  <ol id="dcg-workload-entries"></ol>
</details>

## Documented duties

[Plan recurring duties and compare weekly capacity]({{ '/dcg-case-study/workflows/workload-map/' | relative_url }}#recurring-workload).

[Browse duties in all 55 DCG job descriptions](https://github.com/rubelw/dcg_goal_alignment/blob/main/sources/dcg/job-descriptions/2026-12-12/duties-crosswalk.md). The crosswalk lists job duties, related procedures, and checks for overlap or unclear authority. Its time notes include the Mentor Teacher minimum for a two-semester assignment.

{% for category in duty_categories %}
<details class="dcg-register-group" data-task-group>
  <summary><strong>{{ category.name | escape }}</strong> <span data-task-group-count>({{ category.size }})</span></summary>
  <ul>
  {% for duty in category.items %}
    <li data-task-roles="{{ duty.roles | jsonify | escape }}"{% if duty.stale %} data-workload-stale{% else %} data-workload-label="{{ duty.title | escape }} · {{ duty.task | escape }}" data-duty="{{ duty.workflow | escape }}" data-duty-role="{{ duty.role | escape }}" data-duty-text="{{ duty.task | escape }}"{% endif %}>
      <strong>{{ duty.role | escape }}.</strong>
      {% if duty.stale %}Source changed. Review the current record before relying on the earlier instructions.{% else %}{{ duty.task | escape }}{% endif %}
      <a href="{{ workflow_base }}#{{ duty.workflow | escape }}">{{ duty.title | escape }} and sources</a>
    </li>
  {% endfor %}
  </ul>
</details>
{% endfor %}

<h2 id="departments">Policy rollout tasks by department</h2>

{% for department in departments %}
<details class="dcg-register-group" id="{{ department.name | slugify }}" data-task-group>
  <summary><strong>{{ department.name | escape }}</strong> <span data-task-group-count>({{ department.size }})</span></summary>
  {% for task in department.items %}
  <article id="{{ task.id | escape }}" data-task-roles="{{ task.roles | jsonify | escape }}"
    {% if task.status contains 'Needs review' %}data-workload-stale data-workload-proposed
    {% elsif task.status contains 'Active' or task.status contains 'Proposed' %}
    data-workload-label="{{ task.task | escape }}"{% if task.status contains 'Proposed' %} data-workload-proposed{% endif %}
    {% if task.cost %}data-team-hours="{{ task.cost.hours[0] }}–{{ task.cost.hours[1] }}"{% endif %}
    {% endif %}>
    <h3>{{ task.task | escape }}</h3>
    <p><strong>{{ task.status | escape }}</strong> · Proposed owner: {{ task.owner | escape }}</p>
    <p><strong>When.</strong> {{ task.when | escape }}</p>
    {% if task.cost %}
    <p><strong>Estimated staff time.</strong> {{ task.cost.hours[0] }}–{{ task.cost.hours[1] }} hours in the planning example. {{ task.cost.assumption | escape }}</p>
    {% else %}
    <p><strong>Estimated staff time.</strong> Needs review.</p>
    {% endif %}
    <p><strong>Evidence to close.</strong> {{ task.evidence | escape }}</p>
    <p><a href="{{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }}#{{ task.review | escape }}">{{ task.policy | escape }}</a>
      · <a href="{{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }}#{{ task.review | escape }}-cost">Cost review</a>
      {% if task.decision %} · <a href="{{ source_base }}{{ task.decision | uri_escape }}">Board decision record</a>{% endif %}
      {% if task.effective_date_label %} · {{ task.effective_date_label | escape }}{% endif %}
      {% if task.completion and task.status == 'Complete · public evidence linked' %} · <a href="{{ source_base }}{{ task.completion | uri_escape }}">Completion evidence</a>{% endif %}
    </p>
  </article>
  {% endfor %}
</details>
{% endfor %}

## Drafts awaiting review

{% for item in draft_items %}
<details class="dcg-register-group" data-task-group>
  <summary><strong>Item {{ item.name | escape }}</strong> <span data-task-group-count>({{ item.size }})</span></summary>
  <ul>
  {% for draft in item.items %}
    <li data-task-roles="{{ draft.roles | jsonify | escape }}" data-workload-label="Review {{ draft.title | escape }}" data-workload-proposed>
      <strong>Case-study maintainer.</strong> Compare {{ draft.title | escape }} with the governing policy, handbook, forms and workflows. Record any supported rollout work and what it could cost.
      <a href="{{ source_base }}{{ draft.index | uri_escape }}#policy-readings">{{ draft.date }} · Item {{ draft.item | escape }}</a> · {{ draft.stage | escape }} · Review open
    </li>
  {% endfor %}
  </ul>
</details>
{% endfor %}

## Workflow gap tasks

These are proposed evidence checks. The staff time examples use ${{ register.illustrative_hourly_rate }} per hour. Actual staffing, outside fees and the costs of any later fixes need confirmation. Where a gap overlaps rollout work, check for shared time before adding estimates.

{% for priority in gap_priorities %}
<details class="dcg-register-group" data-task-group>
  <summary><strong>Priority {{ priority.name | escape }}</strong> <span data-task-group-count>({{ priority.size }})</span></summary>
{% for task in priority.items %}
<article id="gap-{{ task.id | escape }}" data-task-roles="{{ task.roles | jsonify | escape }}"
  {% unless task.same_work_as %}
  data-workload-label="{{ task.title | escape }}" data-workload-proposed
  {% if task.cost %}data-team-hours="{{ task.cost.hours[0] }}–{{ task.cost.hours[1] }}"{% endif %}
  {% endunless %}>
  <h3>{{ task.title | escape }}</h3>
  <p><strong>Priority {{ task.priority }} · Proposed owner</strong> {{ task.owner | escape }} · {{ task.status | escape }}</p>
  <p>{{ task.next | escape }}</p>
  {% if task.same_work_as %}
  <p>Count this work once using the <a href="#{{ task.same_work_as | escape }}">shared rollout task</a>.</p>
  {% elsif task.cost %}
  <p><strong>Estimated staff time.</strong> {{ task.cost.hours[0] }}–{{ task.cost.hours[1] }} hours (${{ task.cost.dollars[0] }}–${{ task.cost.dollars[1] }} in the planning example). {{ task.cost.assumption | escape }}</p>
  {% else %}
  <p><strong>Cost review open.</strong> Confirm the owner and update the estimate before relying on it.</p>
  {% endif %}
  <p><a href="{{ workflow_base }}gaps/#gap-{{ task.id | escape }}">Evidence gap</a>
  {% for id in task.related_rollouts %}
    {% assign review = register.reviews | where: 'id', id | first %}
    · <a href="{{ impact_base }}#{{ id | escape }}">{{ review.title | escape }} rollout</a>
  {% endfor %}
  </p>
</article>
{% endfor %}
</details>
{% endfor %}

<style>
.dcg-register-group, #dcg-workload {
  border: 1px solid var(--line);
  border-radius: .35rem;
  margin-block: .65rem;
}
.dcg-register-group > summary, #dcg-workload > summary {
  cursor: pointer;
  padding: .7rem .85rem;
}
.dcg-register-group > summary:focus-visible, #dcg-workload > summary:focus-visible {
  outline-offset: -3px;
}
.dcg-register-group > summary span { color: var(--muted); }
.dcg-register-group > :not(summary), #dcg-workload > :not(summary) { margin-inline: .85rem; }
.dcg-register-group > article { border-block-start: 1px solid var(--line); padding-block: .75rem; }
.dcg-register-group > article h3 { font-size: 1.1rem; margin-block: 0 .45rem; }
.dcg-register-group > article p { margin-block: .35rem; }
[data-task-group][hidden], [data-task-roles][hidden] { display: none; }
</style>

<script id="dcg-workload-examples" type="application/json">{{ site.data.dcg_workload_examples | jsonify }}</script>
<script src="{{ '/dcg-task-register.js' | relative_url }}" defer></script>
