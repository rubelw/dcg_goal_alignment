---
title: DCG proposed policy impacts
permalink: /dcg-case-study/workflows/policy-impacts/
---

**Independent case-study review.** Check what each proposal could change, what the Board decided, and what staff would need before rollout.

{% assign impact = site.data.dcg_policy_impacts %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}
{% assign dates = impact.drafts | map: 'date' | uniq %}

<nav class="dcg-reader-links dcg-impact-nav" aria-label="Policy impact sections">
  <a href="#changes-to-review-before-use"><strong>{{ impact.reviews.size }} impact reviews</strong><span>Changes, rollout, and costs</span></a>
  <a href="#packet-inventory"><strong>{{ impact.drafts.size }} packet attachments</strong><span>Browse by meeting and item</span></a>
  <a href="{{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }}"><strong>{{ impact.tasks.size }} proposed rollout tasks</strong><span>Browse by department</span></a>
</nav>

The [December 14 minutes](https://simbli.eboardsolutions.com/SB_Meetings/ViewMeeting.aspx?S=36031143&MID=34087&Tab=Minutes) record the policy votes. See the [December reconciliation]({{ source_base }}dcg-current/agenda-history/2026-december/2026-12-14-record-check.md#december-16-reconciliation) for adopted versions and publication gaps.

[Policy workflows]({{ '/dcg-case-study/workflows/' | relative_url }}) · [Workflow gaps and issues]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})

<details class="dcg-impact-disclosure" markdown="1">
<summary>How to read the rollout and cost estimates</summary>

Training dates are candidates from the district calendar. Early dismissal does not confirm staff availability. Confirm the roles, time needed, free minutes and coverage before scheduling. [Calendar sources and feasibility check]({{ source_base }}dcg-current/2026-12-12-policy-rollout-calendar.md)

Staff hours count the time of everyone involved, including people who attend training. Labor examples show the value of that time. Added spending, such as paid coverage or a vendor bill, needs its own estimate. A new draft starts with cost review open. A changed draft or rollout plan puts the previous estimate back into review.

</details>

## Changes to review before use

{% for review in impact.reviews %}
{% assign draft = impact.drafts | where: 'review', review.id | first %}
<details class="dcg-impact-disclosure dcg-impact-review">
  <summary>
    <strong>{{ review.title | escape }}</strong>
    <span>{{ draft.date | date: "%b %-d, %Y" }} · Item {{ draft.item | escape }}{% if review.stale %} · Recheck needed{% endif %}</span>
  </summary>
  <div class="dcg-impact-content">
  <p id="{{ review.id | escape }}"><strong>{{ draft.stage | escape }}</strong> · {{ draft.date }} · Item {{ draft.item | escape }}</p>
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
    {% if review.training_confirmation %}
    <dt>Confirm before scheduling</dt><dd>{{ review.training_confirmation | escape }}</dd>
    {% endif %}
    <dt>Implementation and first check</dt><dd>{{ review.implementation | escape }}</dd>
    <dt>Individual evaluations</dt><dd>{{ review.evaluation | escape }}</dd>
  </dl>
  <h4 id="{{ review.id | escape }}-cost">Estimated staff time and cost</h4>
  <p><strong>{{ review.cost.status | escape }}.</strong>
    {% if review.cost.staff_hours %}
    {{ review.cost.staff_hours[0] }}–{{ review.cost.staff_hours[1] }} one-time staff hours for the tasks listed above.
    At an example rate of ${{ review.cost.hourly_rate }} per staff hour, that time is worth ${{ review.cost.labor_dollars[0] }}–${{ review.cost.labor_dollars[1] }}.
    The rate is a case-study assumption. District rates, staff counts, and added spending still need confirmation.
    {% elsif review.cost.status == 'Cost estimate needs recheck' %}
    Recheck staff time and costs against the latest draft and rollout steps.
    {% else %}
    Staff hours and costs still need an estimate.
    {% endif %}
  </p>
  {% if review.cost.staff_hours %}
  <dl>
    {% assign cost_types = 'direct,recurring' | split: ',' %}
    {% for kind in cost_types %}
    <dt>{% if kind == 'direct' %}One-time added spending{% else %}Ongoing costs or savings{% endif %}</dt>
    <dd>
      {% assign amount = review.cost.amounts[kind] %}
      {% if amount %}
      Documented estimate per {{ amount.period | escape }} in US dollars, from {{ amount.dollars[0] }} to {{ amount.dollars[1] }}. Negative figures represent savings.
      {% else %}Amount unverified.{% endif %}
      {{ review.cost[kind] | escape }}
      {% if amount %}<a href="{{ source_base }}{{ amount.source | uri_escape }}">Cost source</a>{% endif %}
    </dd>
    {% endfor %}
  </dl>
  <p>See the hour assumptions in each linked task. Compare shared training and rollout work before adding figures across proposals.</p>
  {% endif %}
  <p>
    {{ review.outcome_label | escape }}
    {% if review.effective_date_label %} · {{ review.effective_date_label | escape }}{% endif %}
    {% if review.decision %} · <a href="{{ source_base }}{{ review.decision | uri_escape }}">Board decision record</a>{% endif %}
    · <a href="{{ source_base }}{{ review.source | uri_escape }}">Dated record check</a>
  </p>
  </div>
</details>
{% endfor %}

## Packet inventory

{{ impact.drafts.size }} draft attachments from saved packet indexes. An open impact review means the case study still needs to compare the draft with the related records.

{% for date in dates %}
{% assign meeting_drafts = impact.drafts | where: 'date', date %}
{% assign items = meeting_drafts | map: 'item' | uniq %}
<h3>{{ date | date: "%B %-d, %Y" }}</h3>
{% for item in items %}
{% assign item_drafts = meeting_drafts | where: 'item', item %}
<details class="dcg-impact-disclosure">
  <summary><strong>Item {{ item | escape }}</strong> <span>{{ item_drafts.size }} attachments · {{ item_drafts.first.stage | escape }}</span></summary>
  <div class="dcg-impact-content">
  <ul class="dcg-draft-list">
  {% for draft in item_drafts %}
    <li>
      <h4>{% if draft.pdf != '' %}<a href="{{ source_base }}{{ draft.pdf | uri_escape }}">{{ draft.title | escape }}</a>{% else %}{{ draft.title | escape }} · saved draft missing{% endif %}</h4>
      <p><a href="{{ source_base }}{{ draft.index | uri_escape }}#policy-readings">{{ draft.date }} · {{ draft.item | escape }}</a> · {{ draft.stage | escape }}</p>
      <p>
        {% if draft.review %}
        <a href="#{{ draft.review | escape }}">{% if draft.review_stale %}Impact review needs recheck{% else %}See impact review{% endif %}</a>
        {% assign reviewed = impact.reviews | where: 'id', draft.review | first %}
        · <a href="#{{ draft.review | escape }}-cost">{{ reviewed.cost.status | escape }}</a>
        {% else %}Impact review open · Cost review open{% endif %}
      </p>
    </li>
  {% endfor %}
</ul>
  </div>
</details>
{% endfor %}
{% endfor %}
