# Use GitHub to publish Board work

**Independent practice guide.** A district can give readers one place to find public policies, goals, and follow-ups. Use the district’s official records to verify what the Board decided. This guide describes a setup a district could adopt.

## Start with one goal and one follow-up

| What to publish | Where to put it | Who does the work |
| --- | --- | --- |
| Policy wording | Keep the current version in `policies/`. Staff can open a pull request to show the exact proposed changes. Label it **Proposed**, link the packet, and identify the item for Board review. | The superintendent or designated staff prepare the draft. The secretary or designated maintainer publishes the adopted text after checking the official decision and effective date. |
| District plan and results | Keep the multi-year plan and annual scorecards together. In this playbook, start with [Set several years of goals](board-goal-portfolio.md) and the [Board packet forms](2027-28-start/board-packet-forms.md). Use the same goal ID each time. | Staff verify the numbers and privacy. The superintendent brings the report. The secretary or maintainer posts approved public materials and links the meeting record. |
| Public follow-up | Use a GitHub Issue for each public task if the district chooses Issues as its tracker. Include the goal ID, meeting and item, role that owns the work, evidence due, and return date. | The secretary opens or updates the Issue from the meeting record. Staff route public evidence through the superintendent. The secretary closes it when the requested evidence or recorded disposition supports closure. |
| Community input | Invite residents to report broken links, ask for a clearer explanation, or suggest changes in Issues or pull requests. Publish the district’s channels for formal comment and records requests on its own site. | A designated staff moderator routes input and records how it was handled. Board members read the material and bring policy questions to the meeting. |

Choose one place to update the status of a follow-up. If the district uses Issues, link to them from packets and scorecards. If it uses a Markdown tracker, put the status there and link to its matching row from any related Issue. Record partial evidence and a next date while the item stays open. [Copy a tracker row](../examples/board-calendar/annual-cycle-tracker.md#copyable-cycle-record).

## Show how a public decision was made

Use the existing scorecard, meeting record, and tracker. Give each public update a short summary that leads to those records.

| A reader should be able to ask | What to show |
| --- | --- |
| What did we want to improve? | Goal ID, wording and version in effect, starting number, target, and next check. Label proposals and link any earlier approved version. |
| What did we learn? | Dated source, comparable result, who was counted, what was missing or withheld, and what the result can support. Give the plain-language summary alongside the reportable figures. |
| Why did we choose this? | Material options, public input, and trade-offs when documented. Link the official decision and vote where applicable. Mark the reason or decision unverified where the public record leaves it unclear. |
| What happens next? | Owner, evidence still due, next date, and where readers can find the update. When a request closes, link the dated record that answers it. |

Ask people to challenge a claim with evidence and explain their reasoning. Give relevant expertise weight when judging evidence. Formal votes follow the Board’s applicable rules. Keep individual ratings, student information, and confidential records in approved systems. Publish meeting recordings when the district’s process provides for public release.

**Practice check.** In the [fictional March reading review](2027-28-start/board-packet-forms.md#march-3-partial-evidence-rehearsal), 237 of 300 met the mark and staff held 18 of 20 planned sessions. The Board kept the June target. The district result leaves open who could get help. The secretary names the superintendent and the proposed April 14 return. Check [what closed in April](2027-28-start/board-packet-forms.md#april-14-follow-up) and what carried into June.

## Before giving anyone access

- Use a district-owned repository and designate maintainers and a records custodian. Give Board members read access for this workflow. Give the secretary and designated staff the access needed to publish. Protect the main branch and review changes before publishing. GitHub reviews check the text and source references. Board votes take place through the applicable meeting process.
- Keep staff drafting and editing within approved district tools. Board members can read public drafts and prepare questions individually. Send questions through the district’s approved process. Save Board deliberation for the applicable meeting process. Avoid using Issues, comments, reactions, approvals, forks, or relayed messages to debate wording, poll members, or build agreement before a meeting. [Iowa Code Chapter 21](../../sources/iowa-law/21.pdf) · [Iowa Public Information Board meeting guidance](https://ipib.iowa.gov/open-meetings/chapter-21-frequently-asked-questions-0).
- Publish only material cleared for public release. Keep private student and personnel records, closed-session materials, and credentials in approved district systems. A draft branch and its history can expose content. A personal fork is suitable for practicing with public materials. Use approved district tools for official work and follow the records policy for any records created there.
- Have the records custodian decide what to capture from commits, Issues, pull requests, comments, and attachments, and keep exports or backups in the district’s approved system. Follow applicable retention schedules, records requests, and holds. Chapter 22 covers access and confidentiality. It sets no general retention period. Use a new commit for ordinary corrections so readers can see what changed. If sensitive material is posted, alert the custodian and administrator promptly so they can limit exposure and preserve the required record. [Iowa Public Information Board records guidance](https://ipib.iowa.gov/public-records/chapter-22-frequently-asked-questions-0) · [Guidance on records in electronic apps](https://ipib.iowa.gov/informal-deleting-apps).

## Iowa requirements for a public goal register

An Iowa district could designate a district-owned repository as its public goal register. The district decides which records it will keep there and who can certify or publish the final copies. This is a proposed setup for practice.

| Iowa reference | What to check before using the setup |
| --- | --- |
| [§§ 554D.114 and 554D.120 · Electronic records](https://www.legis.iowa.gov/docs/code/2026/554D.pdf) | Keep an electronic copy that accurately reflects the final record and remains accessible. A third-party service can hold it if those conditions are met. Define which electronic copies the district relies on. |
| [Chapter 22 and § 22.3A · Public access](https://www.legis.iowa.gov/docs/code/2026/22.3A.pdf) | Make public records available for examination and copying. Keep usable exports and a district-controlled copy. The custodian handles requests and confidentiality even when a vendor stores the files. [Iowa Public Information Board guidance](https://ipib.iowa.gov/public-records/chapter-22-frequently-asked-questions-0). |
| [Chapter 21](../../sources/iowa-law/21.pdf) and [§ 291.6 · Board proceedings](https://www.legis.iowa.gov/docs/code/2026/291.6.pdf) | Use the applicable meeting process for votes and keep a complete record of proceedings. The secretary verifies the action before staff publish the adopted goal. Before using GitHub as the sole proceedings repository, have the district confirm that its design meets the statute’s recordkeeping requirements. |
| [§ 279.35](https://www.legis.iowa.gov/docs/code/2026/279.35.pdf) and [§ 279.36 · Publication](https://www.legis.iowa.gov/docs/code/2026/279.36.pdf) | Continue the required publication of covered Board proceedings. The 2026 Code specifies newspaper publication. The repository can provide an additional way to find the record. |

### Run the register alongside the Board’s work

If a district adopts this model, host its copy in a district-controlled GitHub organization and link to it from the district website. The [Follow DCG example](../../dcg-current/README.md#public-goal-register--start-with-su-03) shows how a reader can trace a real goal using public records.

1. **Before the meeting.** Staff prepare the packet and follow the applicable meeting notice rules. Link to the official agenda and label items for discussion or proposed action when the agenda supports that label. Board members use GitHub to read the packet and bring their questions to the meeting. Use the applicable meeting process for deliberation and votes. [2026 Iowa notice amendment](https://www.legis.iowa.gov/legislation/billTracking/billHistory?billName=HF2490&enhanced=true&ga=91).
2. **After the meeting.** The secretary checks the register against the official record. Keep the old wording and link any new goal version to the action that approved it. If the Board asks for evidence, update the existing tracker row with the owner, return date, and evidence due. Link the closeout record when the item is done. Continue required publication of covered proceedings using the method in the Iowa references above.
3. **Keep records available.** Link to the district’s records request page. The designated custodian checks what can be posted and keeps a district-controlled export with the exact public attachments and any GitHub records the district must retain. Test a restore without GitHub access. [Backup and restore steps](public-goal-register-pilot.md#back-up-and-restore).

[Try the public goal register](public-goal-register-pilot.md). It includes a source catalog and a backup and restore plan. Use the district’s approved retention schedule and holds for live work.

## Check claims before sharing

Use this check for public pages, tracker summaries, charts, graphics, and social posts.

1. **Check for newer facts.** Compare the draft with the latest dated source and link any older finding to the record that updates it. Keep the earlier check date visible.
2. **Say what we know.** Keep the source, scope, date and limits beside the claim. Say “not found in the public records reviewed through [date]” when a search comes up empty. Distinguish a gap in the records from a finding about district practice.
3. **Check names and quotes.** Use the recording or a named passage in the official record to verify the exact remark. If the source cannot confirm the speaker, leave the name out or label the speaker unverified. Voice-match scores and captions alone are insufficient to verify a name. Check the words against the recording before quoting.
4. **Name the source of authority.** Label verified law or rule, adopted district policy, professional guidance, and case-study recommendations. Check the current primary source before stating a legal requirement. Leave uncertain legal conclusions out of public copy or seek qualified review before sharing them.
5. **Keep proposed roles and dates visible.** When summarizing follow-ups, say they are independent proposals next to the role or date. Use the official record for Board actions and staff assignments. Carry the same wording and qualifications into short posts and images. Use public or group-level evidence and keep private information out.

## Before publishing a case-study page or campaign post

Run `python3 scripts/check_publication_claims.py --fix` after refreshing the Board Questions page or December evidence. Review the diff before sharing. The playbook checks flag known wording that still needs this cleanup. The script removes automatic-only speaker names from the public page and fixes the known Iowa report and bond wording. Keep matching reports private. A person still verifies new claims, checks files for private details, and confirms speaker names from the recording or official record.

Keep a short review record for the exact page, caption, image, or attachment. Record the version or link, date, reviewer, sources checked, and decision. Hold the material if a required check is unresolved.

- [ ] **Sources and status.** Open the records behind material claims. Record the date, page or timestamp, and what the source supports. Separate proposed wording, recorded votes, and results. Explain the limits of missing evidence.
- [ ] **AI review.** A person checks AI-written facts, figures, names, quotes, and captions against the original sources. Have a second person check consequential claims about named people, legal duties, or suspected financial irregularities before sharing.
- [ ] **Privacy.** Review text, images, and attachments for confidential student and employee details. Use totals when individual details are unnecessary. Check embedded text and metadata when redacting a file.
- [ ] **Branding and separation.** Use a visible independence notice. Check the profile, thumbnails, and graphics for anything that could suggest district authorship or endorsement. Keep campaign advocacy on campaign channels and district records clearly labeled as sources.
- [ ] **Attribution.** Check whether Iowa's campaign attribution rules apply. Confirm the current sponsor and official registered name where applicable. Check the displayed statement on the campaign homepage or social profile and review paid material separately. [Iowa attribution guidance](https://ethics.iowa.gov/campaigns/attribution-statement) · [Social media advisory opinion](https://ethics.iowa.gov/rulings/advisory-opinions/iecdb-ao-2013-03).
- [ ] **District resources.** Before campaign publication, confirm that campaign work uses privately or campaign-controlled accounts, equipment, funds, and work time. Keep the confirmation private. Resolve uncertain use before publishing. [Iowa public-resource rules](https://rules.iowa.gov/Notice/Details/0236D).

## Correct material errors where readers saw them

1. Check the original source and record which claim changed and why. Limit further sharing while the claim is under review. Handle exposed private information promptly and keep it out of the public correction note.
2. Correct the page, caption, graphic, or attachment. Add a dated note beside the correction with the new fact and its source. For a Facebook post, put the note on the original post when possible. If a replacement is needed, point readers to it where the platform allows.
3. Record where the error appeared, the corrected links, the reviewer, and the date. Recheck shared copies and verify the corrected version as a reader. Use the same public claim check on the correction.

## Publishing and restore checklist

Use this checklist for one agenda item at a time. The publisher prepares the public update. A backup publisher checks the final wording and tests recovery.

| When | What to do | What to keep |
| --- | --- | --- |
| Before the meeting | Post the cleared agenda and attachments through the district's notice process. If wording may change, link a pull request that shows the current and proposed text. | Meeting date and item, exact public attachments, and the proposal version. |
| After a Board decision | Match the published text to the recorded motion and any amendments. Preserve the prior version. If the item was deferred, keep the current version in effect. Use the existing tracker for assignments and return dates. | Motion, vote, effective date if given, published version, and a link to any follow-up. |
| After a correction | Have staff check the record and clear the public correction. Keep the original source. If an Issue tracks the correction, link it to the correction record. | What changed, why, the source, and the Issue disposition if applicable. |
| After publishing | Export the exact public files and attachments, the published commit and its history, and any related pull request or Issue records the custodian has designated for retention. Keep the export in district-controlled storage. | A plain-language index, readable copies with working relative links, Git history if used, exported metadata, and a checksum list. |
| At the restore check | Give the backup publisher only the export. Disconnect from GitHub. Verify the checksums and use the index to find the proposal, adopted wording, vote, exact attachment, correction, and next report. Restore Git history separately if required. | Date, elapsed time, what was recovered, and any problem to fix and retest. |

[Read the one-item portal pilot notes](public-board-portal-pilot.md) for a worked example. Keep the sandbox separate until the second-publisher handoff and remaining reader and accessibility checks pass.

## Try it with the fictional January reading review

1. **Open the follow-up.** The Board hears **231 of 300** met the reading mark, six short of the January checkpoint. Use the [January progress packet](2027-28-start/board-packet-forms.md#january-21-2028--progress-packet) as the practice meeting record. Follow the public copy or type the row below into a practice Issue.
2. **Read it back.** The secretary confirms the superintendent owns the March 3 report. The Board asks for a comparable district result and an update on help and participation. The January item is a discussion.
3. **Check the return.** The fictional March result is **237 of 300**. The update still leaves access questions. Record what arrived and keep the remaining request open with an owner and next date from the meeting record. When the Board records a disposition or the requested evidence arrives in full, link that record before closing the Issue. [March progress example](2027-28-start/board-packet-forms.md#why-this-plan-and-how-will-we-know).

| Copy into a practice Issue | Filled fictional example |
| --- | --- |
| Goal ID, meeting and item | DEMO-READ-01 · January 21, 2028 progress discussion |
| Owner and return date | Superintendent · March 3, 2028 |
| Evidence to bring | Comparable district reading result and a report on support and participation |
| What came back and status | 237 of 300 met the mark in March. Access evidence still due. Open in this practice Issue. |
| Closeout | Add the packet or decision reference, completion date, and evidence that answers the request. |

Before publishing a policy change, confirm that the text, decision reference, and effective date agree with the official record. Publish that version on the main branch. A GitHub merge updates the public copy.
