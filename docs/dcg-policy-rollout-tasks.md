---
title: DCG policy rollout tasks
permalink: /dcg-case-study/workflows/policy-impacts/tasks/
---

**Independent case-study task register.** The roles and timing below are proposed. A verified policy adoption makes related tasks **active for follow-up in this register**. It does not assign the tasks on the Board's behalf or confirm that training can fit the staff calendar. Completion requires public evidence.

[Back to proposed policy impacts]({{ '/dcg-case-study/workflows/policy-impacts/' | relative_url }})

{% assign tasks = site.data.dcg_policy_impacts.tasks %}
{% assign departments = tasks | group_by: 'department' | sort: 'name' %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}

## Departments

<ul>
{% for department in departments %}
  <li><a href="#{{ department.name | slugify }}">{{ department.name | escape }} ({{ department.size }})</a></li>
{% endfor %}
</ul>

{% for department in departments %}
<section id="{{ department.name | slugify }}">
  <h2>{{ department.name | escape }}</h2>
  {% for task in department.items %}
  <article id="{{ task.id | escape }}">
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
</section>
{% endfor %}
