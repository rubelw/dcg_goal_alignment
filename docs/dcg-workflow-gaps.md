---
title: DCG workflow gaps and issues
permalink: /dcg-case-study/workflows/gaps/
---

**Independent case-study review.** These are issues with the records or diagrams on this site. Each entry explains what would resolve it. A coverage gap means the case study still needs to map a procedure.

[Back to policy workflows]({{ '/dcg-case-study/workflows/' | relative_url }}) · [Duties and task register]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }}) · [December packet review](https://github.com/rubelw/dcg_goal_alignment/blob/main/dcg-current/agenda-history/2026-december/2026-12-14-record-check.md)

{% assign gaps = site.data.dcg_workflow_gaps %}
{% assign coverage = site.data.dcg_workflow_coverage %}
**Last reviewed {{ gaps.reviewed | date: "%B %-d, %Y" }}.** The local handbook inventory screened {{ gaps.local_handbook_editions_screened }} distinct saved filenames. Some are earlier editions or proposals. Review of the full text of each edition remains open.

## Coverage of the saved policy manual

This table counts source files linked from a workflow. A policy can contain more than one procedure. A linked file may still need further review. [See every file and its workflow links](#source-by-source-map).

<div class="dcg-table-scroll" role="region" aria-label="Saved policy coverage table" tabindex="0" markdown="1">

| Policy series | Saved files | Linked from a workflow | Reviewed without a workflow | Still to review |
| --- | ---: | ---: | ---: | ---: |
{% for row in coverage -%}
| {{ row.series }} | {{ row.saved }} | {{ row.linked }} | {{ row.screened }} | {{ row.remaining }} |
{% endfor %}

</div>

## Issues and next checks

Start with **priority 1** for safety, rights, or access. **Priority 2** covers decisions or handoffs that could change with the governing edition. **Priority 3** covers missing instructions or catalog coverage.

{% assign ordered_issues = gaps.items | sort: 'priority' %}
{% assign register = site.data.dcg_policy_impacts %}
{% for item in ordered_issues %}
### {{ item.title }}
{: #gap-{{ item.id }} }

**Priority {{ item.priority }} · {{ item.status }}.** {{ item.evidence }}

{{ item.next }}

{% assign task = register.gap_tasks | where: 'id', item.id | first %}
**Proposed owner.** {{ task.owner | escape }}. {% if task.same_work_as %}Count the hours under the linked rollout task. {% elsif task.cost %}The evidence check is estimated at {{ task.cost.hours[0] }}–{{ task.cost.hours[1] }} staff hours, or ${{ task.cost.dollars[0] }}–${{ task.cost.dollars[1] }} at the example rate of ${{ register.illustrative_hourly_rate }}/hour. {% else %}Staff time and cost need review. {% endif %}[Task and estimate assumptions]({{ '/dcg-case-study/workflows/policy-impacts/tasks/' | relative_url }}#gap-{{ item.id }})

{% if item.workflow != "" %}[Related workflow]({{ '/dcg-case-study/workflows/' | relative_url }}#{{ item.workflow }}){% endif %}

{% if item.source_url %}[{{ item.source_label }}]({{ item.source_url }}){% endif %}

{% endfor %}

## Source-by-source map

Open a series to see its saved files. A workflow link shows which diagram uses that file. **Needs procedure review** means the file still needs screening for steps, forms, or a reason to leave it out.

{% assign workflow_base = '/dcg-case-study/workflows/' | relative_url %}
{% assign source_base = 'https://github.com/rubelw/dcg_goal_alignment/blob/main/' %}
{% for row in coverage %}
<details id="series-{{ row.series }}">
  <summary>Series {{ row.series }} · {{ row.remaining }} need procedure review</summary>
  <ul>
    {% for file in row.files %}
    <li><a href="{{ source_base }}{{ file.path | uri_escape }}">{{ file.title | escape }}</a>
      {% if file.screening %} · {{ file.screening | escape }}{% elsif file.workflows.size == 0 %} · Needs procedure review{% else %}
      {% for id in file.workflows %}
        {% assign workflow = site.data.dcg_workflows | where: 'id', id | first %}
        · <a href="{{ workflow_base }}#{{ id }}">{{ workflow.title | escape }}</a>
      {% endfor %}
      {% endif %}
    </li>
    {% endfor %}
  </ul>
</details>
{% endfor %}
