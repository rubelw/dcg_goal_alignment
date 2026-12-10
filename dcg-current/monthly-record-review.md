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

When two public records give different figures, open a dated evidence check. Link the calculation, say what remains open, and name the record that would settle it. Keep any related tracker item’s original question and status. Add the district’s public response or correction to the same entry when it arrives. [Example · Older bond balance](upcoming-agendas/2026-december/2026-12-10-bond-balance-evidence-check.md).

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

## Compare saved Simbli files before updating pages

Use this local check when a packet or late minutes arrive. It reads the checkout first, then compares the files listed in your input. It prints a report for review. It makes no network requests or changes to the site, goal files, or tracker. Install Poppler so the command can read first-page text with `pdftotext`.

If the official meeting ID is still unknown, check saved files by date and meeting type first. Keep the meeting pending if the local check does not establish the ID. For December 14, start with the [workshop brief](upcoming-agendas/2026-december/workshop-brief.md). Leave the official crosswalk fields blank until the public records support entries.

**Try the saved example first.** From the repository root, run the [packet example](../scripts/simbli-review-example-packet.json) and then the [minutes-only example](../scripts/simbli-review-example-minutes.json). The first pass intentionally leaves the minutes out of scope even though a saved copy exists today.

```sh
review_dir=$(mktemp -d)
python3 scripts/review_simbli_sync.py scripts/simbli-review-example-packet.json > "$review_dir/packet.json"
python3 scripts/review_simbli_sync.py scripts/simbli-review-example-minutes.json --baseline "$review_dir/packet.json" > "$review_dir/minutes.json"
python3 scripts/review_simbli_sync.py scripts/simbli-review-example-minutes.json --baseline "$review_dir/minutes.json" --format markdown
```

The last command should show unchanged minutes, the earlier agenda and goals marked not checked in that pass, and no page updates proposed.

**November example · Publication review.** The first pass points to a proposed action on agenda page 8. The minutes on page 5, item l, record unanimous approval of the 2026–27 superintendent goals. The portal keeps the later approval of the minutes unverified. The dated review, goal register, and case summary already reflect the vote. No new public update or history entry is needed. [Dated record review and saved PDFs](agenda-history/2026-november/2026-11-23-record-check.md) · [Portal decision](../docs/board-portal/2026-11-23.html#superintendent-goal-vote) · [Goal register](README.md#public-goal-register) · [Case summary](https://rubelw.github.io/dcg_goal_alignment/dcg-case-study/).

Save the input as `meeting-input.json` in a scratch folder next to the PDFs. Use paths relative to that file or absolute paths. The example uses the November 23 meeting. Set `missing` only when the record was checked and no copy was found. Use `blocked` when access failed. You can also supply the saved challenge response as `file`.

```json
{
  "meeting": {"id": "33620", "date": "2026-11-23", "type": "regular"},
  "records": {
    "agenda": {
      "url": "https://simbli.eboardsolutions.com/SB_Meetings/ViewMeeting.aspx?S=36031143&MID=33620",
      "file": "agenda.pdf"
    },
    "attachment:goals": {
      "url": "https://simbli.eboardsolutions.com/Meetings/Attachment.aspx?S=36031143&AID=632711&MID=33620",
      "file": "goals.pdf"
    },
    "minutes": {
      "url": "https://simbli.eboardsolutions.com/SB_Meetings/ViewMeeting.aspx?S=36031143&MID=33620&T=1",
      "state": "missing"
    }
  }
}
```

Run from the repository root. When the minutes arrive, replace their state with `"file": "minutes.pdf"` and run the second command. Keep the same meeting ID, date, and type. For a revised attachment, keep its logical key and record the new official URL.

```sh
python3 scripts/review_simbli_sync.py /tmp/meeting-input.json > /tmp/packet-review.json
python3 scripts/review_simbli_sync.py /tmp/meeting-input.json --baseline /tmp/packet-review.json > /tmp/minutes-review.json
```

Use `--format markdown` with the same input and baseline to print a short report for the reviewer. Keep the JSON report for the next comparison. If the official link changes while the file bytes stay the same, the report keeps the prior URL and flags the source link for review.

Use one record key per Simbli attachment ID within a meeting. The command flags a duplicate ID and ignores changes that only reorder the query parameters in a link.

Keep the original attachment filename when possible. If it includes a Simbli attachment ID, the command checks that ID against the official link. For generic or renamed PDFs, check the title and contents against the official attachment before applying the report.

If only the minutes arrive, you can give the command just that record and the earlier JSON report. The report marks earlier saved records you did not check again as **not checked** and keeps their fingerprints and source links. If a file named in the input cannot be opened, the report flags it for local review. That error leaves the public record’s availability unverified.

Earlier gaps also carry forward. An attachment last marked blocked stays open when a later run checks only the minutes. The report shows **not checked** this time and keeps the last observed status and official link.

Include an optional `"checked_on": "YYYY-MM-DD"` field at the top level of your input. Use the date you checked the files. Carried records keep their earlier check dates. When both reports have dates, the command rejects an input dated before its baseline.

- **New, revised, unchanged.** These labels compare file hashes with the prior report. A new observation may already match a saved copy. Use `saved_matches` to reuse it. Keep earlier versions if the bytes change.
- **Missing, blocked, needs review.** These findings keep the prior file fingerprint in the report. A blocked request leaves the public record’s availability unverified. A file that fails the first-page check needs a person to check it.
- **Pages to review.** For new or revised files, the report points to the existing portal page, Simbli index, source catalog, and dated review. Check the goal register and case summary only if the evidence changes a finding. Use the analysis skill to verify the source content and any vote before proposing changes. A matching link and fingerprint alone cannot establish that the attachment was adopted.

The page instructions depend on what arrived. A packet-only change calls for checking proposals and staff reports. New or revised minutes call for checking the exact motion, vote, and minutes page before updating a decision. A link change with identical file bytes calls for checking citations and keeping the existing findings.

The saved November replay checks packet first, minutes later, repeat input, a revised fingerprint, a blocked response, and an agenda submitted in place of minutes. The minutes land under the same meeting ID. A repeat reports no pages to update, and a failed response keeps the prior record. This command supports local PDF review. Live collection and scheduling are separate.

Use separate inputs and reports for meetings on the same day. The October 26 replay routed the regular meeting agenda to meeting 33184. It flagged that agenda for review when supplied for workshop 33630 and rejected the regular meeting report as a starting point for the workshop. If an agenda or minutes file shows a conflicting meeting ID, check the document and official link before accepting it.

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
