---
title: DCG process gaps and fix priorities
description: See which saved DCG procedures need clarification first and what evidence would close each gap.
permalink: /dcg-case-study/process-evaluations/gaps/
---

[Back to process evaluation categories]({{ '/dcg-case-study/process-evaluations/' | relative_url }}) · [Full tabletop results]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }})

These are findings from the saved records and fictional exercises. A gap stays open until a dated instruction, form, or decision resolves it. Within each priority, the process evaluation findings appear first, followed by related entries from the existing workflow register.

## Priority 1 · Safety, rights, and access

1. **Reconcile the bullying notice deadline.** The saved DCG regulation says 24 business hours. Iowa Code § 280.28(3)(f) says 24 hours after the school official receives the report. The case-study workflow now shows both deadlines. The Friday-to-Monday tabletop still fails the statutory deadline. Verify the district’s issued weekend and backup notice instructions and reconcile the saved regulation with the statute. [Bullying evaluation]({{ '/dcg-case-study/process-evaluations/bullying-report/' | relative_url }}) · [Iowa Code § 280.28](https://www.legis.iowa.gov/docs/code/2026/280.28.pdf#page=2)
2. **Confirm the direct threat-tip and unanswered guardian notice procedures.** The saved threat policy starts an investigation after a credible report and gives a notice deadline when a teacher reports. Verify the office intake form, the backup recipient, and the issued notice and escalation steps for a direct tip or unreachable guardian. [Threat-response evaluation]({{ '/dcg-case-study/process-evaluations/student-threat-response/' | relative_url }})
3. **Assign and document the removal-day handoff.** The saved policies establish the Board’s authority after ten consecutive school days and disability safeguards where applicable. Verify who logs consecutive and cumulative days, flags approaching limits, and routes the decision and placement record. [Suspension and expulsion evaluation]({{ '/dcg-case-study/process-evaluations/suspension-expulsion/' | relative_url }})
4. **Clarify year-round school meal applications.** The saved DCG regulation refers to a 30-day annual qualification window and also makes the application available throughout the year. The federal rule allows households to file during the school year. Verify that registration, office scripts, and decision notices explain the current filing route and carryover separately. [School meal evaluation]({{ '/dcg-case-study/process-evaluations/meal-benefit-application/' | relative_url }}) · [Federal meal application rule](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-A/part-245/section-245.6)

5. **Make the restraint or seclusion contact deadline visible at the point of use.** The fictional 3:10 p.m. first attempt missed a 3 p.m. end-of-day cutoff even though an hour had not elapsed. Verify the backup notifier and time log, then make the earlier cutoff explicit in the checklist. [Restraint or seclusion replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#restraint-or-seclusion-notice-near-dismissal)

{% assign gaps = site.data.dcg_workflow_gaps.items %}
{% assign urgent = gaps | where: "priority", 1 %}
{% include dcg-process-gap-list.html items=urgent %}

## Priority 2 · Decisions and staff handoffs

1. **Verify workplace injury, leave, and payroll routing.** Confirm the after-hours injury-report backup, issued physical recovery leave form and decision maker, and the secure handoff to the applicable leave and payroll procedures. Use the approved leave and payroll records to check the fictional partial-day case. [Employee leave evaluation]({{ '/dcg-case-study/process-evaluations/employee-leave/' | relative_url }})

2. **Track both incoming open enrollment notices.** The fictional parent notice passed while the sending-district notice was overdue. The overview names the sending-district notice. Verify that the tracking record also records the parent notice and its separate deadline. [Open enrollment replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#open-enrollment-decision-notices)
3. **Record written confirmation of IEP updates.** The fictional access log passed the access check and left written acknowledgment open. Verify who receives and tracks confirmation after a teacher handoff. [IEP handoff replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#iep-update-after-a-teacher-handoff)

{% assign handoffs = gaps | where: "priority", 2 %}
{% include dcg-process-gap-list.html items=handoffs %}

## Priority 3 · Instructions and catalog coverage

Use the tabletop’s **Open** result when evidence for a step is missing. The 500 open variants deliberately removed one record each. They are practice results. Use the source-backed findings above and the workflow register to identify actual records to verify.

{% assign coverage = gaps | where: "priority", 3 %}
{% include dcg-process-gap-list.html items=coverage %}

[See the complete workflow gap register and source coverage]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})
