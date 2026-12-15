---
title: DCG process tabletop results
description: See the fictional replay across the DCG workflow catalog and the specific handoffs that need attention.
permalink: /dcg-case-study/process-evaluations/tabletop/
---

[Back to process evaluations]({{ '/dcg-case-study/process-evaluations/' | relative_url }}) · [Process gaps and what to fix first]({{ '/dcg-case-study/process-evaluations/gaps/' | relative_url }})

{% assign run = site.data.dcg_process_tabletop %}

## What the full replay checked

The December 15 replay covered **{{ run.total.workflows }} workflows and all {{ run.total.steps }} mapped steps**. Each workflow had a fictional record with evidence for every applicable step. The replay then changed one step at a time: first the record showed it had been skipped, then the record gave no evidence about it. The other steps stayed complete in each variant.

- **{{ run.total.pass }} passed** with evidence supplied for every applicable step.
- **{{ run.total.fail }} failed** when the fictional record confirmed a missed step.
- **{{ run.total.open }} stayed open** when a step lacked evidence.

These counts describe the fictional evidence checks. The full replay uses the catalog’s mapped steps. It does not decide whether a different role is authorized, whether an exception applies, or whether staff performed the procedure in an actual case. The cases below test specific rules and handoffs from the cited records.

## Focused cases and findings

### Bullying notice over a weekend

A school official receives a covered report Friday at 3 p.m. The fictional guardian notice goes out Monday at 9 a.m., 66 hours later. **Fail:** it misses the 24-hour deadline in Iowa Code § 280.28(3)(f). **Open:** the saved district regulation still says 24 business hours. Verify the issued weekend coverage instructions and reconcile the wording. [Bullying evaluation]({{ '/dcg-case-study/process-evaluations/bullying-report/' | relative_url }}) · [Iowa Code § 280.28](https://www.legis.iowa.gov/docs/code/2026/280.28.pdf#page=2)

### Restraint or seclusion notice near dismissal

In a fictional notice check, an incident occurs at 2:40 p.m., the situation is under control by 2:45 p.m., and the school day ends at 3 p.m. **Pass:** an emergency-contact attempt at 2:47 p.m. is logged. **Fail:** a first attempt at 3:10 p.m. misses the earlier cutoff. The overview workflow points to the timing rules but leaves the earlier-of calculation implicit. **Open:** verify who makes the attempt when the responsible staff member is unavailable and where the time and any explanation for delay are recorded. [Evaluation checklist]({{ '/dcg-case-study/process-evaluations/categories/student-safety-and-discipline/' | relative_url }}#restraint-follow-up) · [DCG Regulation 503.06-R(1)](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/503-06-r-1.md) · [Iowa rule 281—103.7](https://www.legis.iowa.gov/docs/iac/chapter/08-19-2026.281.103.pdf#page=3)

### Open enrollment decision notices

A receiving Board acts on an incoming request. The sending district has no notice after six days that count toward its deadline, and the parent received notice on day twelve of the applicable window. **Fail** for the sending-district notice under its five-day limit. **Pass** for the parent notice under its fifteen-day limit. The workflow diagram currently names only the sending-district notice. **Open:** verify the issued templates, how staff count days, and where both notices are logged. [Open enrollment evaluation]({{ '/dcg-case-study/process-evaluations/open-enrollment/' | relative_url }}) · [DCG Policy 501.15](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/501-15.md)

### School meal application after registration

A household asks for an application in February after its income changes. **Pass:** give the household a way to apply and send the request for review. **Fail:** refuse intake because registration has closed. **Open:** reconcile the saved district regulation’s 30-day wording with year-round filing and confirm what the current application and family notice say. [Meal benefit evaluation]({{ '/dcg-case-study/process-evaluations/meal-benefit-application/' | relative_url }}) · [7 CFR § 245.6](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-A/part-245/section-245.6)

### IEP update after a teacher handoff

A responsible teacher has access to the student’s updated Individualized Education Program (IEP). The access log shows that the teacher opened it, with no written confirmation of review. **Pass** for access. **Open** for written confirmation. **Fail** if the reviewer closes the update based on access alone. The diagram describes access and assigned supports but leaves the written update confirmation implicit. **Open:** verify who requests, receives, and tracks the confirmation. [IEP handoff evaluation]({{ '/dcg-case-study/process-evaluations/teacher-iep-handoff/' | relative_url }}) · [DCG Policy 603.03](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/603-03.md)

### Injury report followed by a leave request

A workplace injury occurs Monday at 10 a.m. The employee gets emergency help, but the report is completed Tuesday at 11 a.m. The teacher later submits a family and medical leave form. **Fail:** the report took 25 hours. **Open:** the form alone leaves physical recovery leave approval and the payroll handoff unverified. [Employee leave evaluation]({{ '/dcg-case-study/process-evaluations/employee-leave/' | relative_url }})

### Mentor hours by semester

A mentor logs 12 hours in fall and eight in spring. **Pass** for fall. **Fail** for spring, which is two hours short of the saved job description’s ten-hour semester minimum. The 20-hour total leaves the spring result unchanged. **Open:** verify the issued log and who reviews it by semester. [Mentor Teacher evaluation]({{ '/dcg-case-study/process-evaluations/teacher-mentoring/' | relative_url }})

### Payment when receiving evidence is missing

The Business Office has the invoice and signed purchase order for a routine purchase. The packing slip is missing and no exception is claimed. **Pass:** hold payment pending the match. **Fail:** pay before receiving evidence is in the file. **Open:** confirm who chases the missing slip and where staff record the resolution. [Purchase-to-payment evaluation]({{ '/dcg-case-study/process-evaluations/purchase-to-payment/' | relative_url }})
