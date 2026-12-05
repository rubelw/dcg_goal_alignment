# Future goal system · Design and setup

**Working proposal.** Start with four records in an approved district environment. Keep the public repository for forms and fictional examples.

| Record | Minimum fields |
| --- | --- |
| Goal | Goal ID, parent ID, version, status, owner role, group, starting number, target, due date, and source or decision reference. |
| Measure | Measure ID, goal version, source and report period, numerator and denominator rules, eligible and valid counts, and review schedule. |
| Evidence | Measure ID, source run ID, reporting date, counts, validation status, source locator, and who checked it. Keep raw records in restricted storage. |
| Follow-up | Action ID, goal version, evidence reference, owner role, staff due date, Board review date if applicable, status, and dated closeout evidence. |

## Connect the three systems

| Source | Start with | Confirm before a live connection |
| --- | --- | --- |
| Frontline | A human resources report with eligible prior-year teachers, return counts, and vacancies. Use group counts in the tracker. | HR and IT confirm the Frontline product, exports or supported connector, schedule, field definitions, and access. Frontline describes scheduled exports for its HRMS offering. [Frontline reporting and integrations](https://www.frontlineeducation.com/solutions/hrms/insights/k-12-hr-software/) |
| Infinite Campus | A district-approved export for enrollment, dates, and the student group to count. Identify the official reading measure separately. | Verify the locally enabled OneRoster or export fields and whether assessments need a separate approved report. OneRoster can provide roster and section data, with other data depending on setup. [Campus OneRoster guide](https://kb.infinitecampus.com/help/oneroster-api) |
| Google Classroom | Teacher-selected assignments tagged to a skill. For each, report participation separately from performance scored against an agreed rule. | Workspace administration confirms covered courses, the least required data and read-only scopes. Confirm whether a submission is comparable to the agreed measure. Leave file attachments and comments out of the prototype. [Classroom coursework and submissions](https://developers.google.com/workspace/classroom/guides/manage-coursework) |

## Build it in stages

1. **Practice with files.** Use synthetic inputs and stable IDs. Run the checks by hand. Compare the results with the existing scorecard and tracker.
2. **Pilot approved read-only exports.** Assign district owners. Document contracts, allowed fields, access, retention, and audit logging with IT and the data owners. Keep identifiers inside an approved restricted environment for matching when needed. Give AI only approved minimized inputs and keep the public view to reportable group counts. Store credentials outside the repo.
3. **Schedule the evidence checks.** A service can load new data and validate dates, group definitions, and expected counts. Key each import by source, report period and batch ID so retrying a job does not add duplicate evidence. Flag stale or partial imports. A failed import leaves the last verified result visible with its date and a warning.
4. **Draft output, then review.** Apply deterministic counting and status rules. Codex can help draft the explanation and next question from verified evidence. Route drafts to the named reviewer. Publish group summaries only after review for privacy, small groups, and possible disclosure across reports. Send reminders in approved channels with an action ID and due date. Keep student and staff details out of notices and run logs.
5. **Record human decisions.** Set a new approved goal version only from the applicable decision record. Flag linked plans for owner review. Retain earlier versions. Mark a missed check with a support response or follow-up. A formal evaluation, grade change, and Board vote still go through their own approved processes.

## Try one fictional cycle

Use the linked [reading case](../2027-28-start/solo-reading-practice.md) as the answer key.

| Input | Fictional record |
| --- | --- |
| Goal | DEMO-READ-01. January 21, 2028 checkpoint 237 of 300 tested. June 16 target 246 of 300. |
| Infinite Campus context | The sample district report has 300 valid scores. The number eligible is unavailable. Keep participation unverified and assign the data lead to bring the eligible count at the March check. The 300 is the valid-score count only. |
| District assessment | 231 of 300 met the mark. Six below the January checkpoint. Use the dated assessment export for the district result. |
| Google Classroom context | The separate classroom word check reached 14 of 20 against 15. Use for classroom planning. The school-level check is separately 74 of 90 against 75. |
| Frontline context | A sample staffing summary shows that protected practice time still needs confirmation. Log support as an open question until the principal confirms the schedule. |

**Expected handoff.** The teacher moves small-group word practice earlier. The principal protects that time and brings a comparable school check and support update. The superintendent reports the district group result back to the Board on March 3. Keep the June target. An early classroom result cannot close the district check.

**Try four failures.** Reimport the same batch and expect one evidence record. Change the scoring rule and expect a comparison flag. Omit the district count and expect a missing result. Propose a new target and expect the existing version to stay in effect until the applicable decision is recorded.

[Existing tracker](../../examples/goal-tracker/README.md) · [Scorecard and packet forms](../2027-28-start/board-packet-forms.md) · [Copyable prompts](prompts.md)
