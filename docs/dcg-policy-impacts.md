---
title: DCG proposed policy impacts
permalink: /dcg-case-study/workflows/policy-impacts/
---

**Independent case-study review.** See which policies, handbooks, forms and workflows may need changes before a proposal takes effect. A reading or a proposed waiver gives the agenda status. An adoption and effective date need a supporting public decision.

[Back to policy workflows]({{ '/dcg-case-study/workflows/' | relative_url }}) · [Workflow gaps and issues]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})

{% assign impact = site.data.dcg_policy_impacts %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}

[Go to the packet inventory](#packet-inventory)

[Browse rollout tasks by department]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }})

Training dates are candidates from the district calendar. Staff availability and professional development minutes remain unverified. [Calendar sources and feasibility check]({{ source_base }}dcg-current/2026-12-12-policy-rollout-calendar.md)

## Changes to review before use

{% for review in impact.reviews %}
<section id="{{ review.id | escape }}">
  <h3>{{ review.title | escape }}</h3>
  {% assign draft = impact.drafts | where: 'review', review.id | first %}
  <p><strong>{{ draft.stage | escape }}</strong> · {{ draft.date }} · Item {{ draft.item | escape }}</p>
  {% if review.stale %}<p><strong>Recheck needed.</strong> A saved draft changed or is missing. The notes below describe the earlier review.</p>{% endif %}
  <p>{{ review.change | escape }}</p>
  <ul>
    {% for item in review.affected %}<li>{{ item | escape }}</li>{% endfor %}
  </ul>
  <p><strong>Before use.</strong> {{ review.before_use | escape }}</p>
  <h4>Proposed rollout</h4>
  {% assign tasks = impact.tasks | where: 'review', review.id %}
  {% if tasks.size > 0 %}
  <p>Proposed owners and tasks</p>
  <ul>
    {% for task in tasks %}
    <li><a href="{{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }}#{{ task.id | escape }}">{{ task.owner | escape }} · {{ task.task | escape }}</a></li>
    {% endfor %}
  </ul>
  {% endif %}
  <dl>
    <dt>Training</dt><dd>{{ review.training | escape }}</dd>
    <dt>Candidate calendar window</dt><dd>{{ review.calendar_window | escape }}</dd>
    <dt>Feasibility</dt><dd>{{ review.calendar_feasibility | escape }}</dd>
    <dt>Implementation and first check</dt><dd>{{ review.implementation | escape }}</dd>
    <dt>Individual evaluations</dt><dd>{{ review.evaluation | escape }}</dd>
  </dl>
  <p>
    {{ review.outcome_label | escape }}
    {% if review.effective_date_label %} · {{ review.effective_date_label | escape }}{% endif %}
    {% if review.decision %} · <a href="{{ source_base }}{{ review.decision | uri_escape }}">Board decision record</a>{% endif %}
    · <a href="{{ source_base }}{{ review.source | uri_escape }}">Dated record check</a>
  </p>
</section>
{% endfor %}

## Packet inventory

{{ impact.drafts.size }} draft attachments from saved packet indexes. An open impact review means the case study still needs to compare the draft with the related records.

<table>
  <thead><tr><th scope="col">Meeting and item</th><th scope="col">Draft</th><th scope="col">Agenda stage</th><th scope="col">Impact review</th></tr></thead>
  <tbody>
  {% for draft in impact.drafts %}
    <tr>
      <td><a href="{{ source_base }}{{ draft.index | uri_escape }}#policy-readings">{{ draft.date }} · {{ draft.item | escape }}</a></td>
      <td>{% if draft.pdf != '' %}<a href="{{ source_base }}{{ draft.pdf | uri_escape }}">{{ draft.title | escape }}</a>{% else %}{{ draft.title | escape }} · saved draft missing{% endif %}</td>
      <td>{{ draft.stage | escape }}</td>
      <td>{% if draft.review %}<a href="#{{ draft.review | escape }}">{% if draft.review_stale %}Impact review needs recheck{% else %}See impact review{% endif %}</a>{% else %}Impact review open{% endif %}</td>
    </tr>
  {% endfor %}
  </tbody>
</table>
