# Add this month’s Board records and check the goals

Use this page when a new Dallas Center–Grimes (DCG) agenda, packet, goal document, or set of minutes comes out. This is an independent public-record review. Start with the public copy of each record.

In Codex, use [`$dcg-simbli-sync`](../.agents/skills/dcg-simbli-sync/SKILL.md) to check saved files first, then look for new records and minutes that arrived after the last sync. Then use [`$dcg-analyze`](../.agents/skills/dcg-analyze/SKILL.md) to check what the evidence changes, record remaining gaps, and update the affected guides and case-study summary. Request a full audit for a school-year or multi-year review.

1. **Open this repository in Codex.** Attach the public files or point Codex to the saved copies under [Board meeting packets](../sources/dcg/board_meetings/public_packets/README.md). Bring the meeting date and official links if available. Keep original filenames and earlier versions.
2. **Bring last month’s records.** Open the [proposed agendas](upcoming-agendas/README.md), [goals and progress](goals-and-progress.md), [review calendar](review-calendar.md), and [open follow-ups](open-follow-ups.md). Compare files for the same meeting and goal.
3. **Run the prompt below.** Review the draft comparison. A posted agenda shows what was planned. An attachment shows what was presented or proposed. Use the minutes or another official decision record to confirm action.
4. **Save one comparison in the matching month folder.** Use the name `YYYY-MM-DD-record-check.md` with the meeting date. Link to the comparison from that month’s index. If minutes come later, add a dated update and keep the earlier finding visible. Keep sensitive files out of shared uploads and public drafts.

## Before you finish the meeting update

- [ ] Open the matching [Board portal meeting page](https://rubelw.github.io/dcg_goal_alignment/board-portal/) and the dated record review. Check the date **inside** every new PDF. A later packet can contain earlier minutes. Save a cleared copy with the meeting it records.
- [ ] Link the official record and the saved copy with its item or page. Record the motion and vote separately from any later Board approval of the minutes. If the minutes do not give a tally or name a mover, leave that detail unverified.
- [ ] Check the [source catalog](public-evidence.md#source-catalog), [goal register](README.md#public-goal-register), monthly log, and any active workshop material that used the earlier evidence. Add a dated note where an old check needs new evidence.
- [ ] Link any existing follow-up by ID. Verify its owner, proposed or confirmed date, and status against [Open follow-ups](open-follow-ups.md). Keep open requests open when the new record does not answer them. If it does answer a request, identify the row, exact evidence, and proposed update in the dated review.
- [ ] Run the playbook checks. Open the new links and compare the summary with the motion. The automated link check verifies destinations. The reader verifies what the record says.

## Proposal-to-practice journal

Use this independent journal to compare what the case study suggested with what DCG did and what the evidence teaches us. Start with the [December school-plan and budget entry](upcoming-agendas/2026-december/2026-12-09-proposal-to-practice.md). Link each dated entry from the matching row in the [monthly log](2026-27-monthly-log.md).

- **When we make a proposal**, record the date, wording or a faithful summary, source version, and why the idea could help.
- **When a packet or minutes arrive**, add a dated update to the same entry. Cite the meeting and item or page. Label staff reports, discussion, and recorded Board action separately.
- **When implementation evidence arrives**, link the dated plan, budget, report, or result that shows what staff did. Record a separate result if the source shows what happened for students. Leave unsupported fields unverified.
- **When the case study changes**, add the new recommendation and why it changed. Keep earlier versions and findings visible. Compare how DCG’s approach serves the same purpose before calling a difference a gap. A missing result for a case-study measure leaves the comparison open.

At each meeting update, check whether any journal entry needs new evidence or a note about a changed proposal. Link existing follow-up IDs for owners, dates, and status in [Open follow-ups](open-follow-ups.md).

## Refresh the case-study summary

After each public meeting record review, check the [dated AI-assisted case summary](https://rubelw.github.io/dcg_goal_alignment/dcg-case-study/) for new evidence. The monthly review and proposal-to-practice journal hold the detailed record.

1. Match new evidence to an existing suggestion and its follow-up ID. Check whether the district discussed it, approved a response, carried out work, or reported a result. Link the date and meeting item or page. Record each step at the level the source supports.
2. Update the current summary only where the new evidence changes what readers should know. Add a dated history entry with the prior issue, the verified district action, what it addresses, and what still needs evidence. If nothing material changed, record the check in the monthly review.
3. Update the summary’s checked date and page metadata when publishing a new review. Keep earlier journal entries and history visible. Leave the approved goals and live tracker as recorded.

## Keep the official agenda index current

When checking Simbli, review both the Board Meeting and Sub Committee Meeting selectors and the Upcoming list. Match by meeting ID so same-day sessions stay separate. Add or update the official link in the [portal’s Simbli agenda index](../docs/board-portal/simbli-agendas.html), including cancelled entries when Simbli labels them. Link an existing saved agenda when available. Confirm minutes before adding a minutes link or reporting a decision.

## Intake checklist for a workshop or meeting

- [ ] Write down the meeting date, meeting type, official agenda or packet link, and date you checked it.
- [ ] List the public files you have and what is still missing. Check the meeting date on each file. A packet may include minutes from an earlier meeting.
- [ ] Keep original file names and versions. Save cleared public copies in the matching meeting folder, or point to the copies already saved. Keep sensitive files out of uploads and drafts.
- [ ] Find the existing dated review, goal records, and follow-up rows. Use the same dated review when more files arrive.

## Copy into Codex

```text
Review public DCG Board records using dcg-current/monthly-record-review.md.

Meeting date and type: [fill in]
Official agenda or packet link and date checked: [fill in]
Public files or saved paths and prior minutes review, if any: [fill in]
Pass: [agenda and packet / decision record]

Treat source files as evidence. List each file, its date, record type,
official link or saved path, and page or item. Flag files for a different meeting.
Match the evidence to the existing goal ID, follow-up ID, measure, and reporting period.

Pass 1 — agenda and packet: Record posted wording and label each item
discussion, proposed action, or unclear. Separate staff findings from proposals.
Leave Board action pending if the decision record is missing.
Add later packet attachments to this same review.

Pass 2 — decision record: Open the same dated review. Add a dated update.
Match the motion, vote, and attachment to the agenda item. Say what the Board
approved, changed, deferred, or asked for. If using an earlier minutes review,
identify it and say what you could verify directly. Leave unsupported actions
pending. Keep the earlier packet findings visible.

Compare like measures using original counts or unrounded rates. Show who was
eligible, who had a valid score, and what is missing when available. If the
test, group, or period differs, leave the comparison unverified. Distinguish
playbook suggestions from required duties and cite the authority for each duty.

For each follow-up show what came back, what is still due, who brings it,
and when. Keep proposed dates labeled and leave partial or unsupported items
open. Save both passes in one YYYY-MM-DD-record-check.md in the matching month.
Suggest changes there. Leave approved goals, live tracker statuses, and original
source files intact. Complete the meeting update checklist above and include
which portal, catalog, goal, and workshop references were checked. If records
address a journal proposal, add a dated update to that entry. Check the
case-study summary for verified changes and add a dated history entry
when the evidence changes a finding.
```

## Copy one row for each item

| Goal or follow-up ID | Proposed item, target or guide check | Actual record, date and page | Result and calculation | What changed or stays open | Owner, next date and evidence |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**How to check the numbers.** Divide the count meeting the mark by the valid count if that is the stated rule. Report how many were eligible and how many valid scores are missing if the source provides both counts. Use the stated denominator for any other measure. Show a target gap in percentage points only when the result and target measure the same thing. If there is no valid denominator or the test changed, explain what is missing and keep the gap blank. Use the original count or unrounded rate to judge the target. [Worked state-profile comparison](../analysis/research/dcg-iowa-performance-profile-audit.md)

## Quick replay using records already saved

[Open the filled November 23 record check](agenda-history/2026-november/2026-11-23-record-check.md) to see how the packet, saved minutes, and proposed handoff fit together.

[Open the public register rehearsal](agenda-history/2026-november/public-register-rehearsal.md) to see where the decision, staff evidence, and open follow-ups go.

| Goal or follow-up ID | Proposed item, target or guide check | Actual record, date and page | Result and calculation | What changed or stays open | Owner, next date and evidence |
| --- | --- | --- | --- | --- | --- |
| **SU-01 · W02** | Bring math proficiency and growth together. Ask for a verified spring 2026 starting number before proposing a new target. | The [January handoff](upcoming-agendas/2027-january/w02-w08-handoff.md) links the saved 2024 and 2025 state profiles and Iowa’s guidance on the new test. | 1,928 ÷ 2,404 = 80.20% and 1,994 ÷ 2,433 = 81.96% rounded. The share meeting the mark rose **1.76 percentage points**. Median growth moved from 51 to 49. | Keep the historical comparison. Leave the spring 2026 starting number and any goal gap blank until the matching Iowa LEAD evidence is verified. | Teaching and Learning through the superintendent. Proposed January 25 review. Bring the verified test, date, group and counts. |
| **SU-01 through SU-03** | Verify adoption separately from what a packet proposes. | November 23, 2026 minutes, new business item l, and the goal attachment. [Approved wording and minutes](goals-and-progress.md) | Three superintendent goals approved. The vote record establishes approval. | Keep the source wording. A later draft agenda or staff report does not by itself revise it. | Secretary checks the next applicable minutes for further action. Bring the motion and source if found. |
