# Add this month’s Board records and check the goals

Use this page when a new Dallas Center–Grimes (DCG) agenda, packet, goal document, or set of minutes comes out. This is an independent public-record review. Start with the public copy of each record.

In Codex, use [`$dcg-simbli-sync`](../.agents/skills/dcg-simbli-sync/SKILL.md) to check saved files first, then look for new records and minutes that arrived after the last sync. Then use [`$dcg-analyze`](../.agents/skills/dcg-analyze/SKILL.md) to check what the evidence changes, record remaining gaps, and update the affected guides and case-study summary. Request a full audit for a school-year or multi-year review.

1. **Open this repository in Codex.** Attach the public files or point Codex to the saved copies under [Board meeting packets](../sources/dcg/board_meetings/public_packets/README.md). Bring the meeting date and official links if available. Keep original filenames and earlier versions.
2. **Bring last month’s records.** Open the [proposed agendas](upcoming-agendas/README.md), [goals and progress](goals-and-progress.md), [review calendar](review-calendar.md), and [open follow-ups](open-follow-ups.md). Compare files for the same meeting and goal.
3. **Run the prompt below.** Review the draft comparison. A posted agenda shows what was planned. An attachment shows what was presented or proposed. Use the minutes or another official decision record to confirm action.
4. **Save one comparison in the matching month folder.** Use the name `YYYY-MM-DD-record-check.md` with the meeting date. Link to the comparison from that month’s index. If minutes come later, add a dated update and keep the earlier finding visible. Keep sensitive files out of shared uploads and public drafts.

## Make a meeting summary and infographic

Use [`$dcg-meeting-brief`](../.agents/skills/dcg-meeting-brief/SKILL.md) in Codex. Give the meeting date or let Codex ask which meeting to use. It saves a packet analysis and a one-page infographic in the matching month’s agenda-history folder. The analysis compares the new packet with earlier DCG records and explains each listed policy change and who it could affect. When minutes are pending, Board decisions stay pending in both files.

## Review Board questions and responses

Use the [Simbli sync skill](../.agents/skills/dcg-simbli-sync/SKILL.md#check-transcripts-for-regular-and-special-board-meetings) to reuse saved captions or generate a labeled transcript from matching local media when captions are missing. Use [Board questions](../.agents/skills/dcg-board-questions/SKILL.md) to pair questions with AI-summarized responses and document who asked each question. Update the [community questions and responses page](https://rubelw.github.io/dcg_goal_alignment/dcg-case-study/board-questions/) as meetings are reviewed.

**Local fallback rehearsal.** On December 11, 2026, a scratch run withheld captions and transcribed the saved September 17, 2026 special meeting recording (YouTube ID `K7Cy_RWE_Y8`). The generated WebVTT had 68 timestamped cues, a machine-transcript label, and the recording source. A repeat attempt protected the existing output. The saved catalog copy stayed in place. The October 26 question and response sample on the community page uses the saved captions and existing speaker checks.

## Check superintendent evaluation guidance

Use the [SAI superintendent evaluation pilot](../analysis/research/dcg-sai-superintendent-evaluation-pilot.md) when a packet adds a review form, criteria, schedule, or goal progress report. Compare Iowa requirements, optional School Administrators of Iowa tools, and DCG’s adopted procedure. Record what the public evidence verifies and what still needs confirmation. Keep individual evaluation records private.

Use the [SAI handbook guidance pilot](../analysis/research/dcg-sai-handbook-guidance-pilot.md) when a packet changes employee, substitute, volunteer, or custodial instructions. Check the last verified edition, local roles and handoffs, and any new training or safety steps.

## Before you finish the meeting update

- [ ] Open the matching [Board portal meeting page](https://rubelw.github.io/dcg_goal_alignment/board-portal/) and the dated record review. Check the date **inside** every new PDF. A later packet can contain earlier minutes. Save a cleared copy with the meeting it records.
- [ ] Link the official record and the saved copy with its item or page. Record the motion and vote separately from any later Board approval of the minutes. If the minutes do not give a tally or name a mover, leave that detail unverified.
- [ ] Check the [source catalog](public-evidence.md#source-catalog), [goal register](README.md#public-goal-register), monthly log, and any active workshop material that used the earlier evidence. Add a dated note where an old check needs new evidence.
- [ ] Link any existing follow-up by ID. Verify its owner, proposed or confirmed date, and status against [Open follow-ups](open-follow-ups.md). Keep open requests open when the new record does not answer them. If it does answer a request, identify the row, exact evidence, and proposed update in the dated review.
Use the [public claim check](../analysis/guides/board-github-publishing.md#check-claims-before-sharing) on the review and any post, chart, or graphic made from it.

- [ ] Run the playbook checks. Open the new links and compare the summary with the motion. The automated link check verifies destinations. The reader verifies what the record says.

## Check policy first readings

When a packet has a first reading, check each listed policy, rule, or form. Record the meeting item, policy number, draft page, and adopted revision in effect at the meeting. Compare any later adopted version separately. Check related policies, rules, and forms for duties, deadlines, conflicting wording, references, and missing steps. Cite each finding and name the record needed to settle any gap. Keep the draft proposed unless the minutes verify final adoption. If the draft or adopted text is missing, mark the comparison incomplete.

### Saved packet test · Employee leave

The May 18, 2026 packet preserves a copy of Policy 409.02 labeled **Draft – 1st Reading**. The agenda puts 409.02 under **second reading**, and the minutes record approval of that reading. The attachment label and recorded action describe different stages. The vote verifies the second-reading action. It does not establish that the marked-up first-reading copy is the final text. [Draft, PDF p. 1](../sources/dcg/board_meetings/public_packets/2026-05-18/regular%20meeting/DownloadPolicyPDF%20%2821%29.pdf#page=1) · [Agenda, PDF p. 9](../sources/dcg/board_meetings/public_packets/2026-05-18/regular%20meeting/20260518%20-%20Regular%20Meeting%20agenda.pdf#page=9) · [Minutes, PDF p. 6](../sources/dcg/board_meetings/public_packets/2026-06-22/regular%20meeting/attachment%20%281%29.pdf#page=6).

- **What changed.** The adopted copy dated August 12, 2026 lists physical recovery leave for teachers injured by a student’s violent disruption at work. That provision is absent from the archived adopted copy dated June 1, 2021 and was not located in the saved first-reading draft. The available copies leave open when that wording first entered the proposal. [Earlier adopted wording](../policies/snapshot/policy-409-02-employee-leaves-of-absence-a4adeeadc7.md) · [Current adopted wording](../policies/verified/manual-2026-12-04/409-02.md).
- **What staff should check.** Policy 403.02 covers reporting an injury at work. Regulation 409.03-R(1) and Exhibit 409.03-E(2) cover family and medical leave. The reviewed records leave open how an employee requests physical recovery leave and how staff route that request when more than one rule may apply. Ask Human Resources for the current handbook steps, the request form or system, and the exact text approved at the later reading. [Injury policy](../policies/verified/manual-2026-12-04/403-02.md) · [Leave regulation](../policies/verified/manual-2026-12-04/409-03-r-1.md) · [Leave request form](../policies/verified/manual-2026-12-04/409-03-e-2.md).

## Reuse text from scanned packets

When a saved PDF has scanned pages, run the [packet OCR helper](../scripts/cache_dcg_packet_ocr.py) from the repository root. It uses Poppler and Tesseract. Pass the PDF or its meeting folder.

```sh
python3 scripts/cache_dcg_packet_ocr.py "/path/to/saved/meeting-folder"
```

Use the text path printed by the helper for later searches. The cache keeps searchable page text and adds OCR text for pages without it, in the original page order. The cache stays in the ignored local archive. The page-aware cache uses a new version folder. Repeat runs reuse its text for unchanged PDFs, including copies with a different filename. The original PDFs stay intact. Check any finding against the original page before citing it.

## Test draft and source changes

When a policy, handbook or plan changes, check what a family or staff member would do next. Repeat the affected checks when a form, vote, effective date or measure changes.

1. **Start with the rule in use.** Cite the adopted text, issued handbook and linked forms by date and page. Test an ordinary case, a deadline or exception if one applies, and a step that should stay the same.
2. **Try the same cases on the draft.** Compare who acts, what starts the clock and how staff record completion. For a progress claim, compare the student groups, counts, measure and time periods. Explain any intended change and test the replacement step.
3. **Record both results.** In the dated review, give the item, version, expected result and evidence for each case. Mark **Pass** when the evidence supports the expectation, **Fail** when it shows a mismatch and **Blocked** when evidence is missing. Name the next record, who could supply it and when to check again.
4. **Return after the vote.** Match the motion to the posted text. Check the effective date separately. Use [dated process evidence](../analysis/guides/dcg-test-driven-governance.md#check-the-order-of-real-events) to verify what happened next. Keep unverified steps open.

### Run the checks from the repository root

- **Practice.** Run `python3 scripts/check_document_change_pilot.py`. The fictional leave, Section 504 and school improvement examples deliberately give 3 passes, 2 failures and 2 blocked checks. Check the results as well as the exit code. The pilot returns 1 for any failure or block, 0 for all passes and 2 for invalid input. It reads a practice file. It does not inspect the meeting packet.
- **Policy and handbook changes.** Follow the [document suite guide](../analysis/guides/dcg-document-checks.md#before-requesting-approval). Use `python3 scripts/check_dcg_document_suite.py --staged` for staged changes. For committed changes, run `python3 scripts/check_dcg_document_suite.py --against origin/main` if that is the reviewed base. Save the before and after results. If nothing matched, check the file mapping and review the source directly.
- **Follow-through.** Run `python3 scripts/check_dcg_process_trace.py` to check the order of recorded events. Report unverified events separately. Read the source before crediting staff action or a change in results.

For example, the [December 14 draft checks](agenda-history/2026-december/2026-12-14-policy-draft-tests.md) flagged two contacts in Regulation 102-R(1). The [later record check](agenda-history/2026-december/2026-12-14-record-check.md#december-16-reconciliation) identifies the Associate Superintendent for formal filing. How staff record receipt and route overlapping complaints remains open.

## Check public personnel actions

Use one dated review for public hires, resignations, retirements, terminations, transfers, and other contract changes. Check both the consent list and separate motions. Match by meeting ID and item, then match each listed action across packet versions and minutes so it counts once. Keep the vote date and effective date separate. Record whether the action was proposed, approved, deferred, or rescinded and whether it took effect. Flag missing lists and uncertain matches.

Report aggregate counts by action and broad staff group when the records support it. Keep names and confidential details out of the summary. For retention, divide the count of starting employees still employed at the end by the starting count for the same group and dates. Keep internal transfers in district retention. New hires after the start are outside that starting group. Leave retention unverified when either count is missing.

### Saved packet test · Personnel actions

For the wider review, see [May–November 2026 public personnel actions](2026-05-to-11-personnel-action-review.md). It uses the local archive and adds the November consent list and separate termination vote to the three-action replay below.

November 23, 2026 regular meeting, Simbli ID 33620. The test covers the three separately listed departure actions. The consent minutes show approval of the agreement, but the saved packet lacks the itemized personnel summary needed to count those actions. District-wide totals for the meeting are therefore incomplete. [Agenda, PDF p. 2](../sources/dcg/board_meetings/public_packets/2026-11-23/regular%20meeting/Regular%20Meeting%20-%2011-23-2026%20-%20Agenda.pdf#page=2) · [Minutes, PDF p. 2](../sources/dcg/board_meetings/public_packets/2026-11-23/regular%20meeting/minutes_and_transcripts/DCG-2026-11-23-Simbli-minutes.pdf#page=2).

| Pass | Result |
| --- | --- |
| Packet only | Two proposed retirements and one proposed resignation. All three pending. [Agenda, PDF pp. 8–9](../sources/dcg/board_meetings/public_packets/2026-11-23/regular%20meeting/Regular%20Meeting%20-%2011-23-2026%20-%20Agenda.pdf#page=8) |
| Add minutes | Two approved retirements in items 13(c) and 13(d), both listed for the close of 2026–27. One approved resignation in item 13(q), with the effective date unverified in the public motion. Item 13(d) describes both resignation and retirement and counts once as retirement. Whether the departures took effect remains unverified. [Minutes, PDF p. 4](../sources/dcg/board_meetings/public_packets/2026-11-23/regular%20meeting/minutes_and_transcripts/DCG-2026-11-23-Simbli-minutes.pdf#page=4) · [Minutes, PDF p. 6](../sources/dcg/board_meetings/public_packets/2026-11-23/regular%20meeting/minutes_and_transcripts/DCG-2026-11-23-Simbli-minutes.pdf#page=6) |
| Rerun with both records | Three matched actions, zero duplicates. Retention remains unverified because the starting and retained staff counts are missing. |

## Check enrollment evidence

Use the [May–November enrollment review](2026-05-to-11-enrollment-review.md) to compare monthly staffing headcounts, open-enrollment estimates, and certified figures. Record a forecast with its own date and assumptions. Flag changes in the count definition and leave missing months blank.

## Check budget and spending evidence

Use the [May–November budget and spending review](2026-05-to-11-budget-spending-review.md) to link budget adoption and amendment votes to dated spending reports. Compare the same fiscal year, funds, and spending basis. Record missing reports and explain any mismatch between a file name and the date printed inside.

## Check school-plan progress

Use the [May–November school-plan progress review](2026-05-to-11-school-plan-progress.md) to match each target to its starting number and latest comparable result. Record the plan version, measure, report date, and who counted. Keep implementation updates and partial results visible while leaving unsupported results open.

## Refresh the three monthly evidence tables

For every new or revised packet, check [enrollment](2026-05-to-11-enrollment-review.md), [budget and spending](2026-05-to-11-budget-spending-review.md), and [school-plan progress](2026-05-to-11-school-plan-progress.md). In the dated meeting review, record which rows changed and link each to its saved report, date and page. Reuse a matching row when minutes or a revised attachment arrives. If a source is missing, blocked, or measures something different, carry the gap forward. Keep staff reports separate from Board votes. Keep approved goals and the live tracker unchanged.

### Saved November refresh test

Replayed the November 23 packet (Simbli meeting 33620) in scratch copies of the three tables. Checked the figures against the saved PDFs and used the existing November rows as expected results. The first pass restored four rows. The second pass checked the minutes separately, and rerunning with both sources produced identical table bytes. The test used saved records only.

| Table | Packet evidence and retained gap |
| --- | --- |
| Enrollment | November headcount **3,483** and estimated open enrollment **388.4 in, 240.5 out, net 147.9**. The certified figures and the unresolved October 1 reporting difference stay separate. See November staffing report PDF p. 1 and open-enrollment totals PDF p. 2 in the enrollment review. |
| Budget and spending | November 20 comparison shows **\$21,246,470.84** spent against the **\$147,612,483** published amount, PDF p. 1. Minutes PDF p. 5 verifies the vote on October financial statements. That vote is separate from the November spending snapshot and from any budget amendment. |
| School-plan progress | November Middle School and Oak View reports (PDF p. 1 each) support **98%** identifying a trusted adult and **83%** participating in an activity, respectively. Keep denominator and follow-up evidence gaps. The superintendent goals vote in minutes PDF p. 5 is separate from building-plan adoption. |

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

## Check case-study graph freshness

Check the [case-study map](https://rubelw.github.io/dcg_goal_alignment/dcg-map/) when a sync finds new minutes, adopted text, or evidence of implementation or results. Repeat the check during the monthly review. The graph is a view of the dated evidence and follow-up records.

1. Match the affected public graph entries to the dated meeting review, exact agenda item, and source version. Check the label, link, and status. Keep the vote, final text, effective date, rollout, and results distinct. Preserve historical and fictional entries in their own context.
2. Update the graph source where a verified record changes a claim. Run `python3 scripts/build_dcg_map.py` and `python3 scripts/build_dcg_map.py --check`. Open the changed entries and compare what they say with the source. Rebuild again from the same inputs and confirm the generated files have identical contents.
3. Use the [December 14 reconciliation](agenda-history/2026-december/2026-12-14-record-check.md#december-16-reconciliation) as a replay. The graph should show a regular meeting with posted minutes, the Policy 102 adoption and remaining publication gap for Exhibit 102-E(6), and the proposed January review. Keep approved goals, tracker statuses, and rollout status unchanged unless separately authorized.

## Keep the official agenda index current

When checking Simbli, review both the Board Meeting and Sub Committee Meeting selectors and the Upcoming list. Match by meeting ID so same-day sessions stay separate. Add or update the official link in the [portal’s Simbli agenda index](../docs/board-portal/simbli-agendas.html), including cancelled entries when Simbli labels them. Link an existing saved agenda when available. Confirm minutes before adding a minutes link or reporting a decision.

## Intake checklist for a workshop or meeting

- [ ] Write down the meeting date, meeting type, official agenda or packet link, and date you checked it.
- [ ] List the public files you have and what is still missing. Check the meeting date on each file. A packet may include minutes from an earlier meeting.
- [ ] Keep original file names and versions. Save cleared public copies in the matching meeting folder, or point to the copies already saved. Keep sensitive files out of uploads and drafts.
- [ ] Find the existing dated review, goal records, and follow-up rows. Use the same dated review when more files arrive.

## When Simbli needs a person to open it

1. Open the public meeting in Simbli. Save the missing public file from the agenda or minutes tab. Give Codex the file, official link, meeting ID, and date you checked it. If you still cannot open it, record the access problem and keep using the last verified copy.
2. Check the date and record type inside the file. An agenda cannot confirm a vote. Compare the file with the saved copy by SHA-256. Reuse an exact match. Keep both versions if a verified revision changes the record.
3. If the evidence changes, review the update to the same meeting page, dated review, goal links, and case summary before publishing. If the files match and nothing material changed, report the check without publishing a new version.

**November 23, 2026 practice check.** A scratch handoff used copies of the saved agenda and minutes for Simbli meeting 33620. Both copies matched the originals by SHA-256. The agenda listed the proposed action on page 8. The minutes recorded unanimous approval on page 5, item l. The agenda did not qualify as evidence of the vote. The case summary already reflected the decision, so the handoff called for no new public version. This tested intake from saved files. Live retrieval remains unverified. [November record review](agenda-history/2026-november/2026-11-23-record-check.md).

## Compare saved Simbli files before updating pages

Use this local check when a packet or late minutes arrive. It reads the checkout first, then compares the files listed in your input. It prints a report for review. It makes no network requests or changes to the site, goal files, or tracker. Install Poppler so the command can read first-page text with `pdftotext`.

If the official meeting ID is still unknown, check saved files by date and meeting type first. Keep the meeting pending if the local check does not establish the ID. For the December 14 regular meeting, use [the dated record check](agenda-history/2026-december/2026-12-14-record-check.md) for Simbli meeting 34087 and the posted minutes. Leave the official crosswalk fields blank until the public records support entries.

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
For first readings, use the policy checks above. Record missing drafts,
adopted versions, related forms, and unresolved findings in this review.

Pass 2 — decision record: Open the same dated review. Add a dated update.
Match the motion, vote, and attachment to the agenda item. Say what the Board
approved, changed, deferred, or asked for. If using an earlier minutes review,
identify it and say what you could verify directly. Leave unsupported actions
pending. Keep the earlier packet findings visible.
For public personnel actions, use the workforce check above in both passes.
Update the same actions and report aggregate counts, missing lists, and dates.
Check all three monthly evidence tables in both passes. Update only matching
rows supported by the source and carry unresolved gaps forward.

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
