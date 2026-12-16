---
title: DCG process tabletop results
description: See the fictional replay across the DCG workflow catalog and the specific handoffs that need attention.
permalink: /dcg-case-study/process-evaluations/tabletop/
---

[Back to process evaluations]({{ '/dcg-case-study/process-evaluations/' | relative_url }}) · [Process gaps and what to fix first]({{ '/dcg-case-study/process-evaluations/gaps/' | relative_url }})

{% assign run = site.data.dcg_process_tabletop %}

## What the full replay checked

The December 15 replay and duty-register refresh cover **{{ run.total.workflows }} workflows and {{ run.total.steps }} mapped steps**. Each workflow had a fictional record with evidence for every applicable step. The replay then changed one step at a time. First the record showed the step had been skipped. Then the record gave no evidence about it. The other steps stayed complete in each variant. A change to the wording, role, or order of a step requires a new replay.

- **{{ run.total.pass }} passed** with evidence supplied for every applicable step.
- **{{ run.total.fail }} failed** when the fictional record confirmed a missed step.
- **{{ run.total.open }} stayed open** when a step lacked evidence.

These counts describe the fictional evidence checks. The full replay uses the catalog’s mapped steps. It does not decide whether a different role is authorized, whether an exception applies, or whether staff performed the procedure in an actual case. The cases below test specific rules and handoffs from the cited records.

## Focused cases and findings

### Duty-register refresh

- **Chronic absence notices.** A student exceeds the chronic absence threshold and no exception applies. **Pass** when the school official records notice to both the county attorney and the family. **Fail** when a required later meeting is missed and the record shows no follow-up notice to the county attorney was sent. **Open** when delivery evidence is missing. [Attendance checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#attendance)
- **Daily attendance and checkout.** A family submits an early departure through the Parent Portal. An adult checks the student out at the front desk and the office checks them back in on return. **Pass** for those recorded steps. **Fail** if a grade 6 student is released to a different adult without parent or guardian permission. **Open** on the building’s current instructions for portal and phone reporting. [Daily attendance checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#attendance-records)
- **Library circulation records.** On the seventh business day, the district responds after the principal reviews the request and the teacher-librarian records access approval. **Pass** for that route and timing. **Fail** when a complete delivery record shows the response went out on the eighth business day. **Open** on the local routing form and response log. [Library records checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#directory-and-library-records)
- **Medication training.** A delegated employee has completed the required course within five years and has a current annual skills check. **Pass** when both are documented. **Fail** when the record confirms the annual check was missed. **Open** on who keeps the school’s course completion record. [Medication checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#medication-and-health-plans)
- **Emergency planning.** A licensed teacher teaches students the emergency steps once. Classroom and office staff maintain their assistance plans, and the building records the annual plan review, posting, and response team training. **Pass** for the logged steps. **Fail** when a classroom door lacks its required plan. **Open** when the training record is unavailable. Count student instruction once. [Emergency planning checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#emergency-plans)
- **Activity return ride.** A family seeking a qualifying ride home with another adult contacts the coach and provides written permission before departure for the event. The driver confirms the return plan with the coach and waits until the coach accounts for the students. **Pass** for the documented family and driver steps. **Fail** when the first parent contact is after departure for the event or the driver leaves the activity site before the coach confirms the count. **Open** if the record leaves it unclear whether staff arranged the ride and needed advance approval. [Activity transportation checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#activity-transportation)
- **Staff-arranged private ride.** An employee obtains express superintendent approval before coordinating a ride, and the superintendent checks the applicable district requirements. **Pass** for the recorded decision and timing. **Fail** when approval comes after coordination begins. **Open** on the district’s approval record. Count the superintendent’s decision once across both transportation checklists. [Private ride checklist]({{ '/dcg-case-study/workflows/' | relative_url }}#school-private-transport)

### Bullying notice over a weekend

A school official receives a covered report Friday at 3 p.m. The fictional guardian notice goes out Monday at 9 a.m., 66 hours later. **Fail:** it misses the 24-hour deadline in Iowa Code § 280.28(3)(f). **Open:** the saved district regulation still says 24 business hours. Verify the issued weekend coverage instructions and reconcile the wording. The investigator assignments in the saved regulation leave the weekend notifier and backup unverified. [Bullying evaluation]({{ '/dcg-case-study/process-evaluations/bullying-report/' | relative_url }}) · [Iowa Code § 280.28](https://www.legis.iowa.gov/docs/code/2026/280.28.pdf#page=2)

### Restraint or seclusion notice near dismissal

In a fictional notice check, an incident occurs at 2:40 p.m., the situation is under control by 2:45 p.m., and the school day ends at 3 p.m. **Pass:** an emergency-contact attempt at 2:47 p.m. is logged. **Fail:** a first attempt at 3:10 p.m. misses the earlier cutoff. The checklist now shows the earlier cutoff. Record the attempt time, method, result, and any reason the deadline was missed on the saved documentation form. **Open:** verify who makes the attempt when the primary notifier is unavailable. [Exhibit 503.06-E(1), PDF p. 3](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/pdf/503-06-e-1.pdf#page=3) · [Evaluation checklist]({{ '/dcg-case-study/process-evaluations/categories/student-safety-and-discipline/' | relative_url }}#restraint-follow-up) · [DCG Regulation 503.06-R(1)](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/503-06-r-1.md) · [Iowa rule 281—103.7](https://www.legis.iowa.gov/docs/iac/chapter/08-19-2026.281.103.pdf#page=3)

### Open enrollment decision notices

A receiving Board approves a timely incoming request. Assume the five-day cutoff falls before June 1. The sending district has no notice after six countable days, and the parent receives the form on day twelve. **Fail for both:** Iowa Code § 282.18(2)(b) requires delivery to both within five days. Day twelve fits the saved DCG parent window, which needs reconciliation. **Open:** verify the approved method and where each delivery is recorded. [Iowa Code § 282.18(2)(b) and (4)(a)](https://www.legis.iowa.gov/docs/code/2026/282.18.pdf#page=1) · [Open enrollment evaluation]({{ '/dcg-case-study/process-evaluations/open-enrollment/' | relative_url }}) · [DCG Policy 501.15](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/501-15.md)

### School meal application after registration

A household asks for an application in February after its income changes. **Pass:** give the household a way to apply and send the request for review. **Fail:** refuse intake because registration has closed. **Open:** reconcile the saved district regulation’s 30-day wording with year-round filing and confirm what the current application and family notice say. [Meal benefit evaluation]({{ '/dcg-case-study/process-evaluations/meal-benefit-application/' | relative_url }}) · [7 CFR § 245.6](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-A/part-245/section-245.6)

### IEP update after a teacher handoff

A regular education teacher has access to the updated Individualized Education Program (IEP). The access log shows it was opened. **Pass** for access. **Open** for written confirmation until the teacher confirms review to the student’s special education teacher or records the date and time of review in the district’s student information system. **Fail** if the reviewer closes the update using the access log alone. Verify who checks for missing confirmations and follows up. [Policy 503.11](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/503-11.md) · [IEP handoff evaluation]({{ '/dcg-case-study/process-evaluations/teacher-iep-handoff/' | relative_url }}) · [DCG Policy 603.03](https://github.com/rubelw/dcg_goal_alignment/blob/main/policies/verified/manual-2026-12-04/603-03.md)

### Injury report followed by a leave request

A workplace injury occurs Monday at 10 a.m. The employee gets emergency help, but the report is completed Tuesday at 11 a.m. The teacher later submits a family and medical leave form. **Fail:** the report took 25 hours. **Open:** the form alone leaves physical recovery leave approval and the payroll handoff unverified. [Employee leave evaluation]({{ '/dcg-case-study/process-evaluations/employee-leave/' | relative_url }})

### Mentor hours by semester

A mentor logs 12 hours in fall and eight in spring. **Pass** for fall. **Fail** for spring, which is two hours short of the saved job description’s ten-hour semester minimum. The 20-hour total leaves the spring result unchanged. **Open:** verify the issued log and who reviews it by semester. [Mentor Teacher evaluation]({{ '/dcg-case-study/process-evaluations/teacher-mentoring/' | relative_url }})

### Payment when receiving evidence is missing

The Business Office has the invoice and signed purchase order for a routine purchase. The packing slip is missing and no exception is claimed. **Pass:** hold payment pending the match. **Fail:** pay before receiving evidence is in the file. **Open:** confirm who chases the missing slip and where staff record the resolution. [Purchase-to-payment evaluation]({{ '/dcg-case-study/process-evaluations/purchase-to-payment/' | relative_url }})
