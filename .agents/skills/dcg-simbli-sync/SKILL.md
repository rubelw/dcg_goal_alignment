---
name: dcg-simbli-sync
description: Sync the independent DCG case study with public Simbli records. Use for new agendas, packets, attachments, delayed minutes, and updates to the Board portal and goal evidence.
---

# Sync DCG Board records

Follow the [monthly record review guide](../../../dcg-current/monthly-record-review.md). Match records by Simbli meeting ID, date, and type. Use existing meeting folders and decision anchors.

## Check local files first

1. Inventory the requested dates and revisit meetings whose earlier review shows missing minutes or attachments. Before opening Simbli, run `python3 .agents/skills/dcg-simbli-sync/scripts/local_records.py YYYY-MM-DD --type regular` for each known meeting. Use `special` or `workshop` when appropriate. The helper uses Poppler's `pdftotext` and reads the checkout and local archive without making network requests.
2. Inspect local candidates, the matching packet folder, earlier review links, and any supplied files. Confirm the meeting date and type inside the document, and compare the title, Simbli attachment ID if available, and contents. A later packet can contain earlier minutes under an unnamed attachment. An unreadable scan or filename match alone leaves identity unverified.
3. Reuse valid local copies. Check SHA-256 before saving a retrieved file, and link to identical bytes already saved. Keep earlier versions when files change. Only retrieve missing or revised files. For open-ended sync, check the official listing after the local inventory to discover new meeting IDs, attachment IDs, and revisions. Check version information before downloading a file again.

## Retrieve missing public records

Use the district’s [public Simbli listing](https://simbli.eboardsolutions.com/SB_Meetings/SB_MeetingListing.aspx?S=36031143), the meeting's public Agenda and Minutes tabs, and their visible attachment controls. Prefer original files. Label a browser print capture and keep its official source URL. Reject access pages, empty files, and wrong-meeting files. Ask the user to handle any human verification through the normal browser interface. Log inaccessible or unavailable items for a later sync.

Save cleared public copies in the existing dated folder under `sources/dcg/board_meetings/public_packets/`. Preserve original filenames. File new minutes in `minutes_and_transcripts/` for the meeting they record, even if released later. Link matching copies already saved elsewhere. Record official URLs, checked dates, saved paths, attachment IDs where available, and which files were reused. Keep sensitive records out of the public case study.

## Update one record per meeting

- **Agenda and packet.** Update the same portal page, meeting index entry, public source catalog entry, and dated review. Identify proposals, discussions, and staff reports. When the decision record is missing, show Board action as pending.
- **Minutes.** Update those same records, using the existing meeting ID and decision item or motion. Match the vote to the exact attachment and minutes page. Keep stable decision links. Record conflicting headings, missing tallies, and the separate status of approval of the minutes.
- **Goals and follow-ups.** Update linked goal evidence and the monthly log when the record supports a change. Link the decision to the matching goal and existing follow-up IDs. Keep approved wording unless an official action expressly changes it and the user authorizes applying that change. Report any supported tracker edits as proposals and leave the live tracker intact.
- **Verify.** Check the portal, catalog, dated review, register, and active workshop references against the same evidence. Run `bash scripts/check_playbook.sh`. Report new and revised records, reused files, deferred items, and proposed updates. Repeating the same inputs should add no duplicate files, index entries, decisions, or goal links.

For saved-only testing, use a temporary checkout and expose only the designated inputs for each pass. Keep the minutes outside the replay checkout until the second pass. Use the same meeting, index entries, and goal links in both passes. See the [November replay results](references/november-replay.md).
