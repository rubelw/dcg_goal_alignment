---
title: DCG workflow gaps and issues
permalink: /dcg-case-study/workflows/gaps/
---

**Independent case-study review.** These are issues with the records or diagrams on this site. Each entry explains what would resolve it. A coverage gap means the case study still needs to map a procedure.

[Back to policy workflows]({{ '/dcg-case-study/workflows/' | relative_url }}) · [December packet review](https://github.com/rubelw/dcg_goal_alignment/blob/main/dcg-current/agenda-history/2026-december/2026-12-14-record-check.md)

{% assign gaps = site.data.dcg_workflow_gaps %}
{% assign coverage = site.data.dcg_workflow_coverage %}
**Last reviewed {{ gaps.reviewed | date: "%B %-d, %Y" }}.** The local handbook inventory screened {{ gaps.local_handbook_editions_screened }} distinct saved filenames. Some are earlier editions or proposals. Review of the full text of each edition remains open.

## Coverage of the saved policy manual

This table counts source files linked from a workflow. A policy can contain more than one procedure. A linked file may still need further review.

| Policy series | Saved files | Linked from a workflow | Still to map or screen out |
| --- | ---: | ---: | ---: |
{% for row in coverage -%}
| {{ row.series }} | {{ row.saved }} | {{ row.linked }} | {{ row.remaining }} |
{% endfor %}

## Issues and next checks

Start with **priority 1** for safety, rights, or access. **Priority 2** covers decisions or handoffs that could change with the governing edition. **Priority 3** covers missing instructions or catalog coverage.

{% assign ordered_issues = gaps.items | sort: 'priority' %}
{% for item in ordered_issues %}
### {{ item.title }}

**Priority {{ item.priority }} · {{ item.status }}.** {{ item.evidence }}

{{ item.next }}

{% if item.workflow != "" %}[Related workflow]({{ '/dcg-case-study/workflows/' | relative_url }}#{{ item.workflow }}){% endif %}

{% endfor %}
