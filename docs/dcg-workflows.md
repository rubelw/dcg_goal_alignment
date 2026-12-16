---
title: DCG policy workflows
permalink: /dcg-case-study/workflows/
---

**Independent case study.** Open a category, then a workflow to see its steps and sources. Use the filters to find workflows by category or role. Use official district records to check what happened in a specific case.

[Workflow gaps and issues]({{ '/dcg-case-study/workflows/gaps/' | relative_url }}) · [Proposed policy impacts]({{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }}) · [Duties and task register]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

{% assign workflows = site.data.dcg_workflows %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}
{% assign categories = workflows | map: 'category' | uniq | sort %}
{% capture role_list %}{% for workflow in workflows %}{% for role in workflow.roles %}{{ role }}|{% endfor %}{% endfor %}{% endcapture %}
{% assign roles = role_list | split: '|' | uniq | sort %}

<div id="workflow-filters" hidden>
  <div><label for="workflow-category">Category</label>
  <select id="workflow-category">
    <option value="">All categories</option>
    {% for category in categories %}<option>{{ category | escape }}</option>{% endfor %}
  </select></div>
  <div><label for="workflow-role">Role</label>
  <select id="workflow-role">
    <option value="">All roles</option>
    {% for role in roles %}<option>{{ role | escape }}</option>{% endfor %}
  </select></div>
  <p id="workflow-count" role="status"></p>
</div>

{% for category in categories %}
{% assign category_workflows = workflows | where: 'category', category %}
<details class="dcg-workflow-category" data-workflow-group>
  <summary><strong>{{ category | escape }}</strong> <span data-workflow-group-count>({{ category_workflows.size }})</span></summary>
  {% for workflow in category_workflows %}
  <details class="dcg-workflow" id="{{ workflow.id }}" data-workflow data-category="{{ workflow.category | escape }}" data-roles="{{ workflow.roles | jsonify | escape }}">
  <summary>{{ workflow.title | escape }}</summary>
  <div class="dcg-workflow-content">
  {% for alias in workflow.aliases %}<span id="{{ alias | escape }}"></span>{% endfor %}
  <p>Reviewed {{ workflow.reviewed | date: "%B %-d, %Y" }}</p>
  {% if workflow.edition %}<p>{{ workflow.edition | escape }}</p>{% endif %}
  <ol class="dcg-workflow-steps">
    {% for step in workflow.steps %}
    <li><strong>{{ step.role | escape }}</strong><br>{{ step.text | escape }}</li>
    {% endfor %}
  </ol>
  {% if workflow.related_workflow %}
    {% assign related = workflows | where: 'id', workflow.related_workflow | first %}
    {% assign related_category = related.category | slugify %}
    {% assign related_route = '/dcg-case-study/process-evaluations/categories/' | append: related_category | append: '/' %}
  <p>Related checklist <a href="{{ related_route | relative_url }}#{{ related.id | escape }}">{{ related.title | escape }}</a></p>
  {% endif %}
  {% assign category_slug = workflow.category | slugify %}
  {% assign evaluation_route = '/dcg-case-study/process-evaluations/categories/' | append: category_slug | append: '/' %}
  <p><a href="{{ evaluation_route | relative_url }}#{{ workflow.id | escape }}">Open the process evaluation checklist</a></p>
  <p>Sources</p>
  <ul>
    {% for source in workflow.sources %}
    <li><a href="{{ source_base }}{{ source.path | uri_escape }}{% if source.anchor %}#{{ source.anchor | escape }}{% endif %}">{{ source.label | escape }}</a></li>
    {% endfor %}
  </ul>
  </div>
  </details>
  {% endfor %}
</details>
{% endfor %}

<style>
.dcg-workflow-category { margin-block: .65rem; border: 1px solid var(--line); border-radius: .35rem; }
.dcg-workflow-category > summary, .dcg-workflow > summary { cursor: pointer; padding: .7rem .85rem; }
.dcg-workflow-category > summary:focus-visible, .dcg-workflow > summary:focus-visible { outline-offset: -3px; }
.dcg-workflow-category > summary span { color: var(--muted); }
.dcg-workflow { margin-inline: .85rem; border-block-start: 1px solid var(--line); }
.dcg-workflow > summary { font-weight: 650; padding-inline: .25rem; }
.dcg-workflow-content { padding: 0 .25rem .75rem; }

.dcg-workflow-steps li { margin-block: .5rem; padding: .55rem .8rem; border-inline-start: .24rem solid #28668a; background: #eef4f8; color: #152a3b; }
.dcg-workflow-steps li + li { margin-block-start: 1.35rem; position: relative; }
.dcg-workflow-steps li + li::before { content: "↓"; position: absolute; inset-block-start: -1.32rem; inset-inline-start: .8rem; color: #28668a; }
[data-workflow-group][hidden], [data-workflow][hidden] { display: none; }
</style>
<script src="{{ '/dcg-workflows.js' | relative_url }}" defer></script>
