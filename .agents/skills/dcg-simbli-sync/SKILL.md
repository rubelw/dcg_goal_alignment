---
name: dcg-simbli-sync
description: Sync the independent DCG case study with public Simbli records. Use for agendas, packets, and delayed minutes from Board, workshop, hearing, committee, bargaining, and other public meetings.
---

# Sync DCG Board records

Follow the [monthly record review guide](../../../dcg-current/monthly-record-review.md). Match records by Simbli meeting ID, date, time, and title. Use existing meeting folders and decision anchors.

## Check local files first

1. Inventory the requested dates and revisit meetings whose earlier review shows missing minutes or attachments. Before opening Simbli, run `python3 .agents/skills/dcg-simbli-sync/scripts/local_records.py YYYY-MM-DD --type regular` for each known meeting. Use `committee`, `bargaining`, `workshop`, `hearing`, or `organizational` for those sessions. Use `--type other` to review sessions outside regular and ordinary special Board meetings, or `--type any` to inventory any type on a date. Pass `--meeting-id MID` for same-day sessions. A candidate without a meeting ID still needs a date, time, and title match. The helper reads PDF headers with Poppler and recognizes saved Simbli agenda and minutes text captures. It makes no network requests.
2. Inspect local candidates, the matching packet folder, earlier review links, and any supplied files. Confirm the meeting date and type inside the document, and compare the title, Simbli attachment ID if available, and contents. A later packet can contain earlier minutes under an unnamed attachment. An unreadable scan or filename match alone leaves identity unverified.
3. Reuse valid local copies. Check SHA-256 before saving a retrieved file, and link to identical bytes already saved. Keep earlier versions when files change. Only retrieve missing or revised files. For open-ended sync, check the official listing after the local inventory to discover new meeting IDs, attachment IDs, and revisions. Check version information before downloading a file again.

## Retrieve missing public records

Check the district’s [public Simbli listing](https://simbli.eboardsolutions.com/SB_Meetings/SB_MeetingListing.aspx?S=36031143), both meeting selectors, and Upcoming. Bargaining appears under Board Meeting. Sub Committee Meeting includes Policy Review, Teacher Quality, School Improvement Advisory, and Reconsideration. Include workshops, hearings, organizational meetings, and any other public types shown in either selector. A recording is optional evidence. Use the public Agenda and Minutes tabs and their visible attachment controls. Prefer original files. Label a browser print capture and keep its official source URL. Reject access pages, empty files, and wrong-meeting files. Ask the user to handle any human verification through the normal browser interface. Log inaccessible or unavailable items for a later sync.

Save cleared public copies in the existing dated folder under `sources/dcg/board_meetings/public_packets/`. Preserve original filenames. Reuse existing `committee_meeting` and `teacher_quality_meeting` folders. For new text captures, name the file `Simbli-MID-agenda.md` or `Simbli-MID-minutes.md`, with the official URL and check date. Distinguish an original minutes PDF, a Minutes tab that shows only an outline, and an absent or inaccessible Minutes tab. Preserve the official cancelled label. File new minutes in `minutes_and_transcripts/` for the meeting they record, even if released later. Link matching copies already saved elsewhere. Record official URLs, checked dates, saved paths, attachment IDs where available, and which files were reused. Keep sensitive records out of the public case study.

## Shared evidence handoff

Use the same dated meeting review across sync, analysis, Board Questions, and the meeting brief. Match meeting ID, date, and session first. Key a finding by agenda item, document version, or recording timestamp.

- Record the check date, source ID and edition, public link or repository path, and exact item, page, or time. Protect private paths and files.
- Write what the source establishes, what remains open, and which record or role could settle it. Keep proposals, discussion, votes, effective dates, implementation, and results distinct.
- Reuse existing entries and link to the detailed evidence. Update only fields supported by new evidence. Use a review-only handoff when the user asks for an audit. Publish only when authorized.
- For Simbli 34087, the December 16 check found the posted December 14 minutes. The [minutes record note](../../../sources/dcg/board_meetings/public_packets/2026-12-14/regular_meeting/minutes_and_transcripts/Simbli-34087-minutes.md) records verified actions. The [policy revision check](../../../policies/verified/updates-2026-12-16/README.md) records which adopted versions the manual displayed.

## Hand off Facebook drafts

Generate Facebook drafts only when the user explicitly asks for them for the meeting being synced. A routine sync, newly posted minutes, or approval of an earlier draft does not opt in. For regular syncs, skip the Facebook handoff.

When the user opts in, pass matching usable packet, transcript, and minutes evidence to the [Draft Facebook posts section of the meeting-brief skill](../dcg-meeting-brief/SKILL.md#draft-facebook-posts). Give it the meeting ID, date, session, source versions, and minutes status. Generate a preview and supported policy spotlights from the packet. Use a matched transcript for the recap. When matching official minutes arrive and the user requests a refresh, revise the working recap and preserve any approved copy and its checksum. Reuse drafts when evidence is unchanged. Respect read-only and limited-scope requests. The Facebook handoff ends with local review copies. Never post, schedule, or queue Facebook content during sync.

## Hand off packet evidence for the three monthly tables

When a packet or later minutes introduce a policy or handbook version, record its document ID, saved path, and whether the public record shows adoption. Pass the changed document to DCG analyze to check the workflows that cite the same policy or handbook, including replacements saved under new names.

Save policy drafts in the meeting's `Simbli-MID-attachment-index.md` using the Policy readings table with agenda item, official draft label and URL, and saved PDF link. Preserve the full motion in the agenda capture when a waiver or immediate adoption is proposed. During a full sync, rebuild the policy impact queue with `python3 scripts/build_dcg_policy_impacts.py`. In review-only mode, report the affected page without writing public files.

For each new or revised packet, inventory the saved meeting folder and matching local archive for enrollment and open-enrollment reports, budget comparisons and financial statements, and school plans and progress reports. Include minutes when they arrive. Give the analysis skill the meeting ID, agenda item, report date and period, attachment ID or fingerprint, source link, saved path and page, and any missing, blocked or conflicting record. Reuse earlier sources and carry forward unresolved gaps. After saving the packet, run the [monthly table refresh](../dcg-analyze/SKILL.md#refresh-enrollment-budget-and-school-plan-tables) as part of the full sync workflow. A saved-only or review-only run reports the proposed updates within that scope. A packet without minutes supplies staff evidence while votes stay pending.

## Hand off drafts for outside guidance comparison

When an agenda, packet, replacement attachment, or minutes introduce a new draft or version, record the meeting and item, document type, attachment ID, saved path, edition, and evidence of reading or approval. Include related procedures and forms that a draft changes.

- For handbooks and administrative procedures, look for applicable public [School Administrators of Iowa (SAI) guidance](https://www.sai-iowa.org/resources).
- For Board policy drafts and their policy-series regulations and exhibits, look for the matching [Iowa Association of School Boards (IASB) model or Policy Primer](https://www.ia-sb.org/toolbox/policy-legal-corner). A packet with both document types needs both comparisons.
- Start with saved references. Record the official URL, edition or date, relevant section, and availability. Flag an unavailable exact model or guidance and keep restricted copies out of shared files. Hand off the draft, current DCG text, and references to [DCG analysis](../dcg-analyze/SKILL.md#compare-drafts-with-sai-guidance-and-iasb-models).

## Check adopted policy text after each meeting

When posted minutes record a policy vote, make this check part of the same post-meeting sync. List each policy, regulation, exhibit, and rescission by agenda item. Separate first readings from final adoption and adoption with a waived reading.

1. Open the district’s public Simbli policy manual. Compare each recorded action with the exact code, status, revision or adoption date, and text currently posted. Save the official adopted copy and revision URL in a dated verified-policy folder and link it from the verified-policy index. Keep earlier dated copies. Compare contents if a title, date, or revision link is ambiguous.
2. Record the publication check beside the vote. If the manual still shows the older revision, preserve the verified Board action, keep the updated published text open, and revisit it at the next sync. For rescissions, preserve the older copy as history and record the vote and whether the manual still lists it. Keep first-reading drafts separate from adopted copies.
3. Check the recorded action and final text for a later effective date. Hand verified changes to DCG analysis to review affected process gaps, workflows, and tests. Apply any user limits on rollout status and tracker edits.

## Run reconciliation when a sync finds new decisions or adopted text

Trigger this step during the same sync whenever it saves new or revised minutes, or finds a newly posted adopted policy tied to an earlier vote. Use the dated meeting review and the exact source versions to scope the work. A repeat sync with identical sources should leave the reconciliation unchanged.

1. Reconcile the Board portal, packet index, dated review, and evidence catalog by meeting ID and item. Keep packet-era findings dated and show the now-verified decisions separately.
2. Use the DCG analysis skill to compare the operative policy text against the previous adopted version. Trace changed requirements through workflows, duties, scenarios and tabletop replays. Rebuild and verify affected outputs before completing the sync. Check the full playbook in a clean copy.
3. Record remaining version and rollout gaps beside each verified action. Check what remains open before activating rollout work. Follow any requested hold on rollout statuses, tracker edits or publication.

4. [Check case-study graph freshness](../../../dcg-current/monthly-record-review.md#check-case-study-graph-freshness) whenever a saved decision, adopted text, implementation record, or result changes an evidence claim. Match the graph label, link, and status to the dated review and rebuild and check the graph. A repeat build with identical inputs must produce identical files.

## Find public personnel actions

Check the agenda, consent items, public personnel summary and other attachments, and minutes for hires, departures, and contract changes. Check individual public motions outside consent too. Record meeting ID, item, source version, page and link in the same dated review. Flag missing lists and keep public proposals pending until the minutes arrive. Match later minutes and revised lists to the same item and action, and preserve older versions as evidence. Keep confidential personnel details out of shared records. Send the matched records to the [workforce review](../../../dcg-current/monthly-record-review.md#check-public-personnel-actions) for aggregate counts.

## Check transcripts for regular and special Board meetings

Check the [transcript catalog](../../../sources/dcg/board_meetings/transcript-index.md), saved meeting folder, and local archive before opening YouTube. Reuse a matching saved transcript or caption file, and keep distinct parts when one meeting spans multiple videos.

For a new regular or special Board meeting or a known transcript gap, check the district’s [official YouTube livestreams](https://www.youtube.com/@DCGMustangs/streams) and [uploads](https://www.youtube.com/@DCGMustangs/videos). Match the recording to the Simbli meeting date, year, and session. Check opening and closing remarks when same-day meetings are possible. Save available public captions in the existing meeting folder’s `minutes_and_transcripts/` directory. Record the video ID, caption source, and any partial coverage. Update the existing catalog row with the saved link. Keep speaker labels and their evidence intact. If matching captions are missing or cannot be retrieved, use a verified local recording during a full sync. Check the video ID and meeting session before processing. Keep media, models, and voice references outside Git. If no matching recording or local transcription tools are available, leave the gap labeled and report the blocker. A review-only run reports the proposed action.

Use the [local transcription helper](scripts/transcribe_local.py) with installed FFmpeg and whisper.cpp. Provide a local recording and speech model. Save only the labeled `*.machine.en.vtt` in the meeting’s `minutes_and_transcripts/` folder. The helper expects a verified source ID and protects existing output.

```bash
python3 .agents/skills/dcg-simbli-sync/scripts/transcribe_local.py \
  --media "/path/to/local-recording" --model "/path/to/whisper-model.bin" \
  --video-id VIDEO_ID --output "path/to/DCG-MEETING-YouTube-VIDEO_ID.machine.en.vtt"
```

Check the first and last substantive cues against the recording and note partial or shared-session coverage. The helper uses CPU processing. If using a supported local accelerated transcription tool or voice activity detection, record the method and check that timestamps still match the original recording. Update the same catalog row with the source and generated transcript link. Use the [Board questions skill](../dcg-board-questions/SKILL.md) to review the discussion and update the community list.

Use captions to locate discussion and staff reports. Verify decisions against the official minutes. Keep bargaining transcripts marked not expected where already documented, and look for recordings of other meeting types only when the evidence points to one.

## Update one record per meeting

- **Agenda and packet.** Update the same portal page or [official agenda index row](../../../docs/board-portal/simbli-agendas.html) by meeting ID, along with the public source catalog and dated review. Identify proposals, discussions, and staff reports. When the decision record is missing, show Board action as pending.
- **Minutes.** Update those same records, using the existing meeting ID and decision item or motion. Match the vote to the exact attachment and minutes page. Keep stable decision links. Record conflicting headings, missing tallies, and the separate status of approval of the minutes.
- **Goals and follow-ups.** Update linked goal evidence and the monthly log when the record supports a change. Link the decision to the matching goal and existing follow-up IDs. Keep approved wording unless an official action expressly changes it and the user authorizes applying that change. Report any supported tracker edits as proposals and leave the live tracker intact.
- **Verify.** Check the portal, catalog, dated review, register, and active workshop references against the same evidence. Run `bash scripts/check_playbook.sh`. Report new and revised records, reused files, deferred items, and proposed updates. Repeating the same inputs should add no duplicate files, index entries, decisions, or goal links.

For saved-only testing, use a temporary checkout and expose only the designated inputs for each pass. Keep the minutes outside the replay checkout until the second pass. Use the same meeting, index entries, and goal links in both passes. See the [November and other meeting replay results](references/november-replay.md).
