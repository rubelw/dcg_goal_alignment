---
name: dcg-analyze
description: Audit the independent DCG case study for goal alignment, process gaps, and evidence of district action. Use after a public-record sync or for a full review of goal setting, reporting, evaluation, and follow-through.
---

# Analyze DCG goals and follow-through

Use the [monthly record review guide](../../../dcg-current/monthly-record-review.md). Start with saved public records. Use [the Simbli sync skill](../dcg-simbli-sync/SKILL.md) separately when records need to be collected. Put the finding and its source first. Identify AI-assisted analysis as independent case-study work.

## Choose the scope

- **Review new records** is the default. Record the check date, meeting ID or other stable source ID, documents in scope, and any missing records. Trace only the goals, earlier questions, recommendations, and follow-ups affected by the new evidence.
- **Full audit** is for a school year, transition, or requested date range. Trace district direction and approved targets through superintendent goals, school plans, classroom actions, budgets and staff capacity, comparable results, Board feedback, and the public part of the evaluation process. Check community and advisory input, whether earlier questions got an answer, and what needs to carry forward. Compare dates, versions, measures, owners, and decision authority at each handoff. Mark gaps in the reviewed evidence explicitly.

## Check the evidence before editing

1. Find the current [district goals](../../../dcg-current/district-goals.md), [goal register](../../../dcg-current/README.md#public-goal-register), [tracker](../../../dcg-current/open-follow-ups.md), and [source catalog](../../../dcg-current/public-evidence.md). Use the goal version in effect for each period. Start with the existing record check, crosswalk, or journal entry for the same meeting or issue.
2. Separate agenda proposals, staff reports, transcript discussion, recorded decisions, what staff carried out, and results. For a vote, cite the exact motion, meeting item or page, and applicable attachment. Keep a later vote to approve minutes separate. Preserve speaker verification labels. Use public evidence for evaluation and leave personnel feedback and ratings outside the case study.
3. Compare like measures and periods. Record the starting number, definition, who counted, latest result, and next check if supported. When tests, measures, or versions changed, show the difference and leave unsupported comparisons open. Separate a policy requirement, a practice suggestion, and evidence missing from the records reviewed.
4. Match each finding to an approved goal or existing follow-up when applicable. Record what changed or stayed open, what evidence would settle it, who brings it, and the next proposed or confirmed date. Cite later evidence that shows what the district did, even when it took a different approach that serves the same purpose. Credit approval, implementation, and results at the level the record supports.

## Review first-reading policy changes

For each rollout, maintain tasks in the impact review data with a stable ID, department, proposed owner role, action, timing, and evidence needed to close. Keep proposed roles visible after adoption unless the public record confirms a district assignment. Rebuild the task register when minutes change the outcome or effective date. A first reading keeps tasks proposed. Verified adoption activates follow-up in the case study, while a changed draft needs recheck. A deferral puts tasks on hold, and a decision declining adoption closes the proposed rollout. Cite public completion evidence before closing an active task. Keep this register separate from the live follow-up tracker.

When minutes confirm action, set `outcome` to `first_reading`, `waiver_and_adoption`, or `final_adoption` and point `decision` to the saved public record. Leave `effective_date` blank if the applicable date is unverified. Enter a date only for an adopted version with evidence for that date.

For every rollout, compare the effective date with the adopted school calendar and any amendment under review. Record candidate dates separately from available professional development minutes. Confirm the staff groups, time needed, other plans for that block, and coverage or paid time for staff who cannot attend. If the calendar or its use is unclear, label feasibility pending and record the interim briefing or other timing decision needed before rollout. Recheck the windows when a calendar vote, staff schedule, or effective date changes.

For each impact review, record proposed training, implementation and the first check using milestones tied to the verified effective date or first use. Identify the roles to train and distinguish suspected changes in job expectations from changes required by the adopted text. Check the applicable evaluation policy, rubric and agreement before describing an individual evaluation change as required. If the review identifies none, say so. Keep personnel ratings and individual records private.

For each packet, run `python3 scripts/build_dcg_policy_impacts.py` after saving the Simbli agenda and draft attachment index. The public queue includes every indexed draft and distinguishes first reading, second reading, and a proposed waiver and adoption. Keep unreviewed drafts open. Record source-backed changes in `docs/_data/dcg_policy_impact_reviews.json` using meeting ID, item, and policy label. For each change, list the policies, handbooks, forms, and workflows to check before use. Update the same review when minutes arrive. Cite the recorded vote and the verified effective date before describing a change as in effect. Run the builder again after updating the review data.

Rank open workflow issues by consequence. Use priority 1 for safety, rights, or access. Use priority 2 for a material decision or handoff that depends on the governing edition. Use priority 3 for missing instructions and catalog coverage. Revisit the ranking when new evidence arrives. When using saved handbook copies, link public minutes and policy from the dated review and cite the relevant PDF pages there. Distinguish a general consent vote from approval of an identified attachment.

After each policy and handbook analysis, review `docs/_data/dcg_workflow_gaps.json`. Use a stable ID for each issue. Record the evidence, status, related workflow, and what would resolve it. Keep unresolved issues visible and record closure only when a dated source confirms it. Update the review date when this check is performed. Run `python3 scripts/check_dcg_workflows.py --refresh-coverage` after verifying the sources and diagrams. The public gaps page renders the issue list and coverage counts from these files. Keep archive-only files and private details out of the public data.

Check new or revised policies and handbooks against `docs/_data/dcg_workflows.json`, including replacements with new filenames. Run `python3 scripts/check_dcg_workflows.py` to identify changed or missing saved sources. Compare adopted versions and confirm the authority, steps, deadlines, and exceptions before editing the workflow. Keep proposed wording in the dated review. After checking an adopted revision, update the workflow, source paths and SHA-256 values, and review date in the data file. Verify that the case-study link and both filters work. If the evidence is incomplete, record the gap and keep the last verified procedure.

- Trigger this check when a new or revised agenda or packet lists a first reading, including a saved first-reading draft carried into a later packet. Check each listed policy, regulation, and exhibit. In the same dated review, cite the meeting item, draft version and page, and adopted version in effect at the meeting. Compare later adopted wording separately.
- Check related policies, regulations, and forms for changed duties, deadlines, conflicting wording, references, and missing steps. Cite each difference or gap and the evidence needed to settle it. Mark comparisons incomplete when either version or a related record is missing.
- Keep drafts proposed and distinguish the packet label from the recorded motion. Verify final adoption and the applicable version from the public decision record. Preserve adopted policy files and the live tracker during the analysis. See the [saved packet test](../../../dcg-current/monthly-record-review.md#saved-packet-test--employee-leave).

## Review public personnel actions

In the same dated review, match agenda, packet, and minutes by meeting ID and item. Within an item, match individual public actions against the exact list approved. Count each action once across copies, revisions and later minutes. Flag uncertain matches and missing lists. Separate hires, resignations, retirements, terminations, transfers, other contract changes and unclear actions. Count a resignation described as retirement once as retirement. Distinguish proposed, approved, deferred, and rescinded actions. Keep the vote date, effective date, and verification that the action took effect separate.

Publish aggregate counts with source pages and scope. Leave names and confidential details out of the summary. Leave retention unverified unless comparable starting and retained counts exist for the same group and dates. See the [saved workforce replay](../../../dcg-current/monthly-record-review.md#saved-packet-test--personnel-actions).

## Refresh enrollment, budget, and school-plan tables

After each new or revised packet or delayed set of minutes, use the [monthly guide](../../../dcg-current/monthly-record-review.md#refresh-the-three-monthly-evidence-tables) to check all three evidence series and update only the rows the records support.

- **Enrollment.** Use meeting ID and count date, measure, and school year. Keep staffing headcounts, open-enrollment estimates, certified figures, and projections separate. Record count-date or definition conflicts and keep missing observations blank.
- **Budget.** Use meeting ID, report date, fiscal year, and reporting basis. Separate adopted budgets and amendments from staff projections, monthly statements, and actuals. Cite the item and vote to verify adoption or amendment. Keep fund and districtwide figures separate.
- **School plans.** Match school, plan version, target, measure, and reporting period. Keep the starting number and latest comparable result, and label partial evidence and changes in measures. A progress report or a superintendent goal vote does not establish adoption of a building plan.
- **Update once.** Reuse the existing series and dated meeting review. Extend the current series or use its linked successor when needed. Revise the matching row with provenance, carry unresolved gaps forward, and retain earlier evidence if a report is corrected or superseded. Add a row only for a new observation or target as appropriate. A rerun with identical sources adds no rows or links. Keep approved goals and the live tracker unchanged.

## Update the smallest set of documents

- In a new-record review, update the same dated meeting review for agenda, packet, minutes, and later evidence. Keep earlier findings visible and use a stable key such as meeting ID and agenda item. In a full audit, reuse or create one dated crosswalk for the scoped comparison.
- Update only affected summaries, workshop or handoff documents, the [case-study summary](https://rubelw.github.io/dcg_goal_alignment/dcg-case-study/), and [proposal-to-practice entries](../../../dcg-current/monthly-record-review.md#proposal-to-practice-journal). Link detailed evidence from the existing finding instead of repeating the full record. Add a dated history entry only when evidence changes a finding.
- Preserve approved goal wording, original records, live tracker statuses, and proposed dates. If evidence supports a goal revision or follow-up closeout, propose it in the dated review and cite the exact record. A missing December packet or minutes leaves the related action pending.
- Run `python3 scripts/check_publication_claims.py --fix` and review its diff before sharing. Date compliance statuses to the report, keep proposed and adopted versions separate, and describe a financial discrepancy without assigning a cause unless the underlying records show it. Visually review flagged attachment pages and verify embedded fields before publishing a redacted copy. Recheck each edited link and run `bash scripts/check_playbook.sh`. If the same evidence is reviewed again, it should produce the same finding and links without new rows, pages, or history entries. Report what changed and what remains unverified.

Use the [November saved-record replay](references/november-replay.md) to test the agenda-to-minutes handoff without touching live records.
