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
3. **Assign and document the removal-day handoff.** The saved policies establish the Board’s authority after ten consecutive school days and disability safeguards where applicable. The Board secretary-treasurer keeps Board records, and the principal keeps expulsion records. Verify who logs consecutive and cumulative days, flags approaching limits, and records the next placement or return in the student system. [Removal-day evidence review]({{ '/dcg-case-study/student-threat-handoff-review/' | relative_url }}#removal-day-records-and-decision-owners) [Suspension and expulsion evaluation]({{ '/dcg-case-study/process-evaluations/suspension-expulsion/' | relative_url }})
4. **Clarify year-round school meal applications.** The saved DCG regulation refers to a 30-day annual qualification window and also makes the application available throughout the year. The federal rule allows households to file during the school year. The final student handbook gives families an online route and a Nutrition Service Department contact. Verify the current form link, secure paper return instructions, and an issued notice that explains when prior eligibility ends and how families can still apply. [School meal evaluation]({{ '/dcg-case-study/process-evaluations/meal-benefit-application/' | relative_url }}) · [Federal meal application rule](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-A/part-245/section-245.6)

5. **Make the restraint or seclusion contact deadline visible at the point of use.** The fictional 3:10 p.m. first attempt missed a 3 p.m. end-of-day cutoff even though an hour had not elapsed. The checklist now shows the earlier cutoff, and the saved documentation form records each contact attempt and the reason for any missed deadline. Verify who makes the attempt when the primary notifier is unavailable. [Exhibit 503.06-E(1), PDF p. 2](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/pdf/503-06-e-1.pdf#page=2) [Restraint or seclusion replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#restraint-or-seclusion-notice-near-dismissal)

{% assign gaps = site.data.dcg_workflow_gaps.items %}
{% assign urgent = gaps | where: "priority", 1 %}
{% include dcg-process-gap-list.html items=urgent %}

## Priority 2 · Decisions and staff handoffs

1. **Verify workplace injury, leave, and payroll routing.** Policy 503.11 assigns requests for additional physical recovery time to the Board for review when supported by a physician’s note. Confirm the after-hours injury-report backup, issued leave form, who processes the initial leave, and the secure handoff to payroll. Use the approved leave and payroll records to check the fictional partial-day case. [Employee leave evaluation]({{ '/dcg-case-study/process-evaluations/employee-leave/' | relative_url }})

2. **Track both incoming open enrollment notices.** The fictional day-twelve parent delivery and missing sending-district delivery both fail Iowa’s five-day approval rule. Reconcile the saved policy’s fifteen-day parent window. The registrar tracks open enrollment in spreadsheets and Infinite Campus. Verify which record holds proof of each delivery. [Iowa Code § 282.18(2)(b) and (4)(a)](https://www.legis.iowa.gov/docs/code/2026/282.18.pdf#page=1) · [Open enrollment replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#open-enrollment-decision-notices)
3. **Record written confirmation of IEP updates.** The fictional access log passed the access check and left written acknowledgment open. Policy 503.11 names the student’s special education teacher as recipient for a regular education teacher’s confirmation and permits a dated and timed entry in the student information system. Verify the exact field, who checks for missing entries, and who follows up. [Policy 503.11](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/503-11.md) · [IEP handoff replay]({{ '/dcg-case-study/process-evaluations/tabletop/' | relative_url }}#iep-update-after-a-teacher-handoff)

{% assign handoffs = gaps | where: "priority", 2 %}
{% include dcg-process-gap-list.html items=handoffs %}

## Priority 3 · Instructions and catalog coverage

Use the tabletop’s **Open** result when evidence for a step is missing. The 500 open variants deliberately removed one record each. They are practice results. Use the source-backed findings above and the workflow register to identify actual records to verify.

{% assign coverage = gaps | where: "priority", 3 %}
{% include dcg-process-gap-list.html items=coverage %}

[See the complete workflow gap register and source coverage]({{ '/dcg-case-study/workflows/gaps/' | relative_url }})
