---
title: DCG policy workflows
permalink: /dcg-case-study/workflows/
---

**Independent case study.** These diagrams explain procedures in the public records listed below. Each diagram describes what the procedure calls for. Use official district records to check what happened in a specific case.

[Workflow gaps and issues]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})

[Proposed policy impacts]({{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }})

[Duties and task register]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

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

{% for workflow in workflows %}
<section id="{{ workflow.id }}" data-workflow data-category="{{ workflow.category | escape }}" data-roles="{{ workflow.roles | jsonify | escape }}">
  {% for alias in workflow.aliases %}<span id="{{ alias | escape }}"></span>{% endfor %}
  <h2>{{ workflow.title | escape }}</h2>
  <p>{{ workflow.category | escape }} · Reviewed {{ workflow.reviewed | date: "%B %-d, %Y" }}</p>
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
</section>
{% endfor %}

<style>
.dcg-workflow-steps li { margin-block: .5rem; padding: .55rem .8rem; border-inline-start: .24rem solid #28668a; background: #eef4f8; color: #152a3b; }
.dcg-workflow-steps li + li { margin-block-start: 1.35rem; position: relative; }
.dcg-workflow-steps li + li::before { content: "↓"; position: absolute; inset-block-start: -1.32rem; inset-inline-start: .8rem; color: #28668a; }
[data-workflow][hidden] { display: none; }
</style>
<script src="{{ '/dcg-workflows.js' | relative_url }}" defer></script>
