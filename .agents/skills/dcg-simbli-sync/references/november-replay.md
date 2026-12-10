# Saved-only Simbli sync replay

This was a local rehearsal using DCG's public November 23, 2026 records for Simbli meeting 33620. It used reduced copies of the portal, catalog, source index, dated review, and goal register in a temporary directory. The live portal and tracker were outside the replay's write scope.

| Pass | What the local check found | Result |
| --- | --- | --- |
| 1 · Agenda and packet | The agenda, goal attachment, and Teaching and Learning report were present. The November 23 minutes were absent. | Agenda page 8 identified proposed action on the goals. One dated meeting, decision anchor, review, and entry in each index were created. All three goal links pointed to the pending decision. |
| 2 · Minutes arrive | The same three files and the saved November 23 minutes. | Minutes page 5, item l, established unanimous approval. Updated the same meeting, decision anchor, review, source entries, and three goal links. The portal home kept its existing meeting entry. Later approval of the minutes remained unverified. |
| 3 · Same inputs | The same four saved records and fingerprints. | Compared all replay files by bytes. The run added no duplicate pages, decisions, index entries, goal links, or files. |

To repeat the rehearsal, copy the agenda, goal attachment, and Teaching and Learning report into a scratch checkout's matching November 23 packet folder. Run the skill with saved-only inputs. Add the November 23 minutes in the matching `minutes_and_transcripts/` folder for the second run. Check that all three goal links still use the same portal decision anchor and now reach the saved vote, then rerun with the same files and compare the scratch output. Keep the live tracker outside the write scope.

The rehearsal exercised the local inventory and the skill's review and update steps. It made no requests to Simbli and did not test retrieving new files from the live site.

## Saved replay for other meeting types

**December 10, 2026.** Copied the saved packets and the official agenda index into a scratch folder. Ran the local inventory twice. Both runs returned the same paths and SHA-256 fingerprints, and every scratch file kept the same bytes. Each tested Simbli ID already had one portal row.

| Meeting | Local check |
| --- | --- |
| May 26 Teacher Quality, 31430 | `2026-05-26 --type committee --meeting-id 31430` found the agenda text capture and original minutes PDF. The PDF needed date and title confirmation because it does not carry the Simbli ID. |
| March 2 Teacher Quality, 28394 | `2026-03-02 --type committee --meeting-id 28394` found the saved agenda PDF and labeled Minutes tab outline. It did not mix them with the same-day special Board session. |
| March 31 bargaining, 29631 and 29632 | `2026-03-31 --type bargaining --meeting-id MID` returned only the matching agenda capture for each ID. |
| September 18 Policy Review, 33171 | `2026-09-18 --type other --meeting-id 33171` returned the agenda capture with its cancelled label. |
| March 2 budget workshop, 28114 | `2026-03-02 --type other --meeting-id 28114` found the workshop packet. The regular and special commands also found their saved minutes in separate checks. |

Run these arguments with the [local inventory helper](../scripts/local_records.py) and pass `--root` for a scratch checkout. This replay checked local discovery and existing portal identity. It made no Simbli or YouTube requests and left the live tracker intact.
