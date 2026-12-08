# Public Board portal pilot · One agenda item

**Independent practice · December 8, 2026.** The motion, votes, and correction submissions below are fictional. The DCG record check at the end uses saved public evidence. This pilot uses the district's existing notice, minutes, publication, records-request, and restricted evaluation processes as separate steps. See the [publishing guide](board-github-publishing.md#run-the-register-alongside-the-boards-work).

## Rehearse the decision

| Step | Practice record |
| --- | --- |
| Publish the agenda and proposed change | February 22, 2027, item 4, possible action on DEMO-PORTAL-READ-01. Version 1 remains in effect at **75 of 100** by May. The staff draft proposes **72 of 100** after a winter result of **64 of 100** against a checkpoint of **68 of 100**. Use the proposal branch to show the wording before the meeting. |
| Discuss and vote in the meeting | The president calls item 4. In the script, the Board discusses the winter evidence and the time left to make progress. The amended motion adopts **73 of 100 by May**, effective February 23, using the same reading check. Seats 1–6 vote yes. Seat 7 votes no. The motion carries **6–1**. Board members leave PR approvals and reactions out of the process. |
| Publish the text that passed | Compare the approved goal text with the motion before publishing. The local Git rehearsal preserved the original version and the draft at 72. The published practice version matches the recorded motion at 73. In a live pilot, a second publisher makes this comparison. |
| Record the next check | **DEMO-PORTAL-01** stays open. The superintendent brings intervention starts and matched skill checks. **March 29 is the proposed return date.** Use the tracker row for the owner, date, and status. |
| Try a deferral | In a separate scenario at item 4, the Board defers the proposal. Preserve the meeting outcome and the draft. Version 1 stays in effect if the initial proposal is deferred. If a later change is deferred after version 2 is in effect, version 2 stays in effect. The local check exercised the later deferral. |

## Check corrections and recovery

Use a staff-triaged form with fields for the page, what seems wrong, and the public source. In practice, staff fixed a broken evidence link and corrected a transposed **46** to **64 of 100** using the source. A synthetic submission containing private student information stayed in a separate restricted file and was excluded from the public export. The exercise used local files. It made no public Issue or external submission.

The local recovery check copied an agenda, approved text, minutes, the exact practice attachment, tracker row, proposal record, cleared correction log, and Git history bundle into an export. It restored them to a fresh folder using local files, checked all **eight** SHA-256 hashes, and recovered the **73 of 100** target, **6–1** vote, earlier goal version, and March 29 handoff. This used a simulated proposal record. A district pilot still needs to test exports from its actual PR and Issues setup.

## Check the real public route

Start at [Follow DCG](../../dcg-current/README.md#public-goal-register). The signed-out check reached the saved SU-03 wording and November budget report. The register links to the November 23 approval record and [W04](../../dcg-current/open-follow-ups.md#w04). The Business Office lead reports through the superintendent. W04 is open for **January 25 if ready, otherwise February 22, 2027**, both proposed.

The local rehearsal and signed-out link check are complete. A new reader on a phone, keyboard and document accessibility checks, and a timed run by a secretary and backup publisher still need testing. Time the human steps from the recorded motion to a verified public update. Ask the new reader to find the proposal, vote, evidence, and next report without help.

If those checks pass, consider GitHub as the publishing home for the public goal register. Any decision to make it the authoritative copy of another record type needs review by the district's custodian and counsel.

## GitHub sandbox rehearsal · December 8, 2026

The [public fictional sandbox](https://github.com/rubelw/board-portal-fictional-sandbox) is separate from the DCG case study. [PR #1](https://github.com/rubelw/board-portal-fictional-sandbox/pull/1) started at 72 of 100 and was updated to the fictional motion's 73 of 100. The vote is recorded in the sandbox minutes. The browser merge control stalled while checking the branch, so the publisher made a normal Git merge and pushed it to the sandbox. GitHub reports the PR as merged. [Correction Issue #2](https://github.com/rubelw/board-portal-fictional-sandbox/issues/2) closed when the corrected summary was published. Its source attachment stayed intact.

The ZIP restore used a Git bundle and nine public GitHub API exports covering the PR, commits, changed files, reviews, comments, Issue, and Issue timeline. All 11 checksums matched in a fresh folder. With the ZIP alone, the restore recovered the prior 75-of-100 goal, the 72-of-100 proposal, the adopted 73-of-100 wording, the 6–1 vote, the original 64-of-100 evidence, the closed correction, and the open March 29 follow-up. This verifies the selected records for this sandbox. Separate checks remain for a timed handoff with a second publisher, a reader using a phone, and keyboard and attachment accessibility.

## Signed-out reader check · December 8, 2026

At a 390 × 844 desktop-emulated viewport, the public sandbox README and all five record pages fit the viewport without page-level horizontal overflow. Enter opened the goal, agenda, evidence, minutes, and follow-up links. The pages showed the adopted 73-of-100 goal, the 72-of-100 proposal, the 64-of-100 evidence, the 6–1 vote, and the proposed March 29 return. The evidence attachment rendered as selectable Markdown text.

In a Tab sequence from page entry, GitHub's skip link received focus first. Without activating it, the Current goal link took 34 Tab presses. The link had a solid focus outline. This was a spot check of keyboard access and link activation. A physical phone, a fresh reader, a screen reader, and other attachment formats still need separate checks.

For the next timed handoff, give the backup publisher only the export ZIP. Ask them to recover the proposal, adopted wording, vote, exact evidence, correction, and next report without opening GitHub. Record elapsed time and any missing or confusing step.

## Backup-publisher handoff · Export instructions retest

The second publisher’s elapsed time, recovered items, and sticking points remain unverified.

The automated cold read found one extra lookup. The restored README links to the corrected summary, while the Issue's closed status lives in the export's separate metadata folder. The revised export README now points to both files, shows where to run the local clone command, and gives a clear stop point for timing. The revised ZIP restored locally and all 11 hashes matched. The six records were recovered from the ZIP alone. Keep the scripted restore result separate from the next timed handoff by a second person.

## Fictional second-publisher result

**Illustrative result only.** A practice publisher takes **6 minutes 20 seconds** and recovers all six items. They pause at the Git clone command and initially find the corrected figure without finding the Issue status. This entry shows how to record a result. The actual second-person timing and outcome remain unverified.

The updated export opens with a readable copy of the published documents in `readable-records/`. Readers can use those files directly and see where to confirm the Issue status. The Git bundle stays available for restoring history. In the offline retest, the readable files matched the restored Git copies, all six answers were present, and all 18 checksums matched.

## GitHub deferral test · December 8, 2026

[Fictional PR #3](https://github.com/rubelw/board-portal-fictional-sandbox/pull/3) proposed **74 of 100 by May 2027**. In the [mock April 26 record](https://github.com/rubelw/board-portal-fictional-sandbox/blob/main/deferral.md), item 5, the Board voted **7–0 to defer**. The secretary published the deferral separately and closed the PR without merging. The goal in effect stayed **73 of 100**. The February follow-up still shows March 29 as a proposed report date. The rehearsal supplies no report result or new date.

The signed-out check found the deferral from the sandbox homepage and opened the closed proposal, current goal, and tracker. The offline ZIP restored the readable records, Git history, and closed PR record, diff, and timeline. The restored copy showed the 74 proposal separately from the 73 goal in effect. All **22** checksums matched. The real second-publisher test remains unverified.

## Solo keyboard and PDF check · December 8, 2026

In a fresh signed-out browser tab at its default desktop width, the first Tab focused **Skip to content**. Enter moved focus into the repository content. Counting only Tabs after that activation, the README's winter evidence link took **43 Tabs**, the February minutes link **44**, and the April deferral link **47**. Each link had a visible focus outline. Enter opened the winter evidence and April deferral on separate runs. The skip link works, but readers still tab through many repository controls before reaching the records. These counts are for the desktop layout; the earlier phone-width spot check used a different layout and route.

A local, one-page fictional PDF copy of the winter evidence rendered clearly. Extracted text followed the visual order: title, practice label, **64 of 100** result, **68 of 100** checkpoint, gap, then next report. The sample PDF is untagged. This check establishes visual layout and text extraction order for the sample. Screen-reader reading order and PDF heading navigation remain unverified. The live sandbox evidence is still the existing Markdown attachment.

A physical-phone touch check and a fresh-reader task remain open. The real second-publisher handoff remains unverified. The solo checks did not change actual DCG records or the live tracker.

## Pages reader accessibility check · December 8, 2026

The [fictional reader view](../../docs/board-portal/index.html) puts the decision, winter evidence, and next report on one page with links to the sandbox records. The local browser check at 390 × 844 showed no horizontal page scrolling. The skip link was the first Tab stop. Enter moved focus to main content. From there, the decision and evidence links took one and two Tabs, respectively, with a visible outline. Enter moved focus to the evidence heading. The earlier GitHub repository route required 43 Tabs after its skip link to reach the winter evidence in the tested desktop layout.

The local axe scan found no violations in the tested WCAG 2.1 A and AA rule set at 390 and 1280 pixels. The browser test reached all three headings and their source links by keyboard. The checks run on the reader source for pull requests and on the built page before a Pages deployment. See [Accessibility](../../ACCESSIBILITY.md) for scope and how to report a barrier.

A physical-phone touch test, a fresh reader, a screen-reader check, and a tagged PDF test remain open. The rest of the playbook, maps, forms, and archived attachments still need separate review. The real second-publisher handoff remains unverified. No actual DCG records or live tracker rows changed.

## Live reader VoiceOver attempt · December 8, 2026

VoiceOver was turned on for the live Chrome check and turned off after the attempt. The available controls did not expose its spoken output or rotor results, so the VoiceOver test remains unverified.

The browser accessibility tree exposed one level-one page heading, followed by level-two headings for Proposal and decision, Winter evidence, and Next report. The proposal and deferral were grouped before the winter result and checkpoint, followed by the superintendent's next report. The three source links had distinct names that identify the April 26 decision, winter evidence, and follow-up. This verifies the exposed structure and link names in Chrome. It leaves actual VoiceOver announcements and rotor navigation open.

The physical-phone touch test still needs a phone. The tagged PDF test still needs an attachment with document tags and a separate reading-order check. The untagged PDF sample and the Chrome tree check do not close those tests. The real second-publisher handoff remains unverified.

### VoiceOver test script for the live reader

1. Open the [live reader view](https://rubelw.github.io/dcg_goal_alignment/board-portal/) in Safari or Chrome. Turn on VoiceOver with Command–F5. Write down the browser, macOS version, and test date. In the steps below, VO means Control–Option with the default modifier.
2. Open the rotor with VO–U and select Headings. The expected list is **What did the Board decide about the reading goal?** (level 1), then **Proposal and decision**, **Winter evidence**, and **Next report** (all level 2).
3. Jump to **Proposal and decision**. Move forward with VO–Right Arrow and listen through the next two sections. Expect the **74 of 100** proposal and **7–0** deferral, with **73 of 100** still in effect from the opening summary. Then expect the winter result **64 of 100** against **68 of 100**, followed by the superintendent's open report with **March 29, 2027 proposed**.
4. In the Links rotor, listen for **Read the fictional April 26 decision record**, **Read the fictional winter evidence record**, and **Read the fictional follow-up record**. Activate each and confirm it opens the named record. Return to the reader view between checks.

For each difference, record the heading or link, the keys pressed, what you expected, what VoiceOver actually said or where focus went, and whether it happened again. Mark headings, reading order, and links separately as **Pass**, **Issue**, or **Not tested**. This script covers the live HTML reader. The physical-phone, tagged PDF, and second-publisher checks have their own results.

[Apple VoiceOver rotor guide](https://support.apple.com/guide/voiceover/voiceover-rotor-mchlp2719/mac)

## Tagged winter evidence PDF check · December 8, 2026

The [fictional winter evidence PDF](../../docs/board-portal/fictional-winter-reading.pdf) uses the existing practice result of **64 of 100** against a **68 of 100** checkpoint. The proposed March 29 report and open follow-up carry forward from the sandbox tracker.

Poppler confirmed that the PDF is tagged. The structure starts with the report title at level 1, then the practice label, **Winter result** at level 2 with its paragraph, and **Next report** at level 2 with its paragraph. The extracted text follows the same order, and the rendered page showed all content without clipping. The document language is set to English. These checks verify the tags, text order, and appearance for this sample. VoiceOver and spoken PDF heading navigation remain unverified. The physical-phone check and real second-publisher handoff remain open.

### VoiceOver test script for the tagged PDF

1. Open the PDF linked above in the PDF viewer you are testing. Download and open it directly if GitHub shows only a preview. Turn on VoiceOver with Command–F5. Record the test date, macOS version, and viewer name and version. VO means Control–Option with the default modifier.
2. With focus inside the document, open the rotor with VO–U. If the viewer offers Headings, check for **Fictional winter reading report** at level 1, then **Winter result** and **Next report** at level 2. Try jumping to both section headings. If Headings is unavailable or heading navigation skips an item, record what happened for that viewer. Continue with the reading-order check.
3. Start at the top of the document. Use VO–Right Arrow to move through the content. Expect the title, the sandbox practice label, the winter result (**64 of 100** against a **68 of 100** checkpoint, four short), and the next report (intervention starts and matched skill checks, **March 29, 2027 proposed**, follow-up open).

Mark **Headings** and **Reading order** separately as **Pass**, **Issue**, or **Not tested**. For any difference, record the page and heading, keys pressed, expected text or focus, what VoiceOver said or where focus went, and whether repeating the step produced the same result. Note missing, repeated, or out-of-order text. The tagged structure was verified separately. VoiceOver remains **unverified** until someone runs this test and records the results.

[Apple VoiceOver rotor guide](https://support.apple.com/guide/voiceover/voiceover-rotor-mchlp2719/mac)

The local reader was tested in a fresh browser context without sign-in. From **Winter evidence**, the second Tab after the heading focused the PDF link. Enter returned the PDF with HTTP 200. The link is ready for the next Pages deployment.

### Physical-phone test card for the PDF link

**Status: Unverified.** Use a physical phone and a signed-out browser once the reader link is deployed. Record the phone, browser, date, and whether the PDF opened in the browser or downloaded.

1. Open the [public reader](https://rubelw.github.io/dcg_goal_alignment/board-portal/), tap **Read the winter evidence**, then tap **Open the tagged winter evidence (PDF)**. Check that the file opens or downloads without asking you to sign in.
2. In portrait view, find the report title, the **64 of 100** result, the **68 of 100** checkpoint, and **Next report**. Note any extra taps, zooming, or sideways scrolling needed.
3. Use Back, or close the PDF viewer if the file opened separately. Check whether you return to **Winter evidence** and can continue to **Next report**. Record where you landed and how you got back if the expected route failed.

Mark opening, reading, and returning separately as **Pass**, **Issue**, or **Not tested**. Record the exact step where anything went wrong. VoiceOver and the real second-publisher handoff remain unverified.

### Solo PDF fallback check · December 8, 2026

**Passed in signed-out desktop Chrome.** A fresh browser session blocked only the [live reader](https://rubelw.github.io/dcg_goal_alignment/board-portal/)'s PDF request. I used the skip link, reached **Winter evidence** by keyboard, and pressed Enter on the PDF link. Chrome showed a load-error page. The browser Back shortcut returned to **Winter evidence** with focus on its heading. Two Shift+Tabs reached **Find the next report**. Enter moved focus to **Next report**.

The live HTML and saved tagged PDF agree on **64 of 100** against the **68 of 100** checkpoint, a gap of four students. Both say the superintendent brings intervention starts and matched skill checks, March 29, 2027 is proposed, and the follow-up remains open. The browser test changed no published files. The physical-phone, VoiceOver, and real second-publisher checks remain unverified. Actual DCG records and the live tracker were unchanged.

### Solo two-pass reader check · December 8, 2026

**Passed in a temporary Chrome rehearsal.** Both passes used copies of the same fictional reader. No reader page or sandbox record was published during this test.

| Pass | What a reader sees |
| --- | --- |
| Packet only | Staff propose **74 of 100**. Board action is **pending**. The approved **73 of 100** stays in effect. The source link points to the [staff proposal](https://github.com/rubelw/board-portal-fictional-sandbox/pull/3/files). The page gives no vote. |
| After the minutes | The [fictional item 5 record](https://github.com/rubelw/board-portal-fictional-sandbox/blob/main/deferral.md) shows a **7–0 deferral**. The reader links to that decision and still shows **73 of 100** in effect. |

In both passes, Enter on the skip link focused main content. One, two, and three Tabs from there reached the proposal or decision, evidence, and next-report links. Enter focused the matching heading. The winter evidence remained **64 of 100** against **68 of 100**. The superintendent still brings intervention starts and matched skill checks. **March 29, 2027 remains proposed** and the existing follow-up stays open. Neither pass supplies a result or a new report date.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. Actual DCG records and the live tracker were unchanged.

### Solo newer-packet check · December 8, 2026

**Passed in a temporary desktop Chrome copy.** A fictional May 24, 2027 advance packet listed the open reading report and repeated its original proposed March 29 date. The packet gave no new results, vote, or return date. The reader labeled it **Advance material**, and the packet link opened the temporary attachment.

| What readers need | What the reader showed |
| --- | --- |
| Goal in effect | **73 of 100** students by May 2027. |
| Last Board decision | The fictional April 26 **7–0 deferral** still linked to the decision record. |
| Latest verified evidence in the rehearsal | **64 of 100** met the reading mark against the **68 of 100** winter checkpoint. The winter evidence kept its source link. |
| Next report | The superintendent brings intervention starts and matched skill checks. The follow-up stays open. **March 29, 2027 was the original proposed date.** A new return date remains unverified. The link still points to the existing follow-up record. |

The scripted Chrome run took about 0.2 seconds after the browser launched. From the skip link, the same one-, two-, and three-Tab routes reached the decision, evidence, and next report. Each route focused the matching heading and then the existing source link. The script verified those link destinations in the reader. The older March date needs its original-proposal label so readers can tell it is earlier than the new packet.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, sandbox records, actual DCG records, and live tracker were unchanged.

### Solo May 24 minutes check · December 8, 2026

**Passed in a temporary desktop Chrome copy.** The fictional May 24, 2027 minutes kept the reading goal in effect and set a return date for the missing superintendent report. The advance packet still listed March 29 as the original proposed date.

| What readers need | What the reader showed |
| --- | --- |
| Goal in effect | **73 of 100** students by May 2027. Version 2 stays in effect. |
| Latest Board decision | On May 24 the mock Board kept Version 2 and confirmed the return date. The reader still showed the April 26 **7–0 deferral** and its source link in the decision history. |
| Latest learning evidence | The winter result still showed **64 of 100** against the **68 of 100** checkpoint, with its original source link. The May minutes reported no new learning results. |
| Next report | **Open.** The superintendent brings intervention starts and matched skill checks on **June 28, 2027**, confirmed in the fictional minutes. March 29 remains visible as the original proposed date. |

After activating the skip link, one, two, and three Tabs reached the decision, evidence, and next-report links. Enter focused the matching heading. The next Tab reached each source link. Enter opened the temporary May minutes from the decision and the return-date section from the next report. The script verified the winter evidence link destination. The scripted routes took about 0.2 seconds after Chrome launched.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo June 28 partial-report check · December 8, 2026

**Passed in a temporary desktop Chrome copy.** In the fictional June 28, 2027 minutes, the mock Board received part of the superintendent's report and kept Version 2 in effect.

| What readers need | What the reader showed |
| --- | --- |
| Goal in effect | **73 of 100** students by May 2027. |
| Latest learning result | **64 of 100** met the winter reading mark against a checkpoint of **68 of 100**. This remained the latest learning result, with its original source link. |
| June partial report | **16 of 20** assigned students started reading help. This shows who got help. The matched skill checks were still missing. |
| Next report | **Open.** The superintendent brings the missing matched skill checks on **July 26, 2027**, confirmed in the fictional minutes. June 28 stays in the history as the partial report date. March 29 stays visible as the original proposed date. |

After the skip link, one, two, and three Tabs reached the decision, evidence, and next-report links. Enter moved focus to each matching heading. From Winter evidence, the first Tab reached the winter source, the second reached the PDF, and the third reached the separate June support report. The June minutes and their support and follow-up sections opened by keyboard. The scripted routes took about 0.3 seconds after Chrome launched.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo July 26 closeout check · December 8, 2026

**Passed in a temporary desktop Chrome copy.** The fictional July 26, 2027 minutes record that the matched skill checks answered the June 28 request. The mock Board closed the follow-up and kept Version 2 in effect.

| What readers need | What the reader showed |
| --- | --- |
| Goal in effect | **73 of 100** students by May 2027. The year-end result for the full goal remains unverified. |
| Winter learning result | **64 of 100** met the reading mark against a checkpoint of **68 of 100**. The reader kept its original source link. |
| June support delivery | **16 of 20** assigned students started reading help. A separate link opened the fictional June support report. |
| July matched skill checks | **6 of 16** met the skill mark before help. **11 of the same 16** met it after help. A separate link opened the fictional July results. |
| Follow-up | **Closed July 26.** June 28 remains in the history as the partial-report date. The reader shows no open report for this request and links to the closeout in the fictional minutes. |

After the skip link, one, two, and three Tabs reached the decision, evidence, and report-status links. Enter focused each matching heading. From the evidence heading, three Tabs reached the June support report and four reached the July matched checks. Enter opened each record. From Report status, one Tab reached the closeout link and Enter opened the matching section in the minutes. The scripted routes took about 0.3 seconds after Chrome launched.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo correction after closeout · December 8, 2026

**Passed in a temporary desktop Chrome copy.** A fictional August 2, 2027 correction explains that one below-mark score was counted as meeting the mark. The correction uses the same 16 students.

| What readers need | What the reader showed |
| --- | --- |
| Current result | **10 of 16** met the mark after reading help. **6 of the same 16** met it before help. The evidence section labels the current result and links to the dated correction. |
| Original result | **11 of 16** after help remains visible under **Previously reported**, with a separate link to the original July 26 report. |
| Goal in effect | **73 of 100** students by May 2027. The year-end result for the full goal remains unverified. |
| Follow-up | **Closed July 26.** The corrected checks still answer the June 28 request. The reader shows no open report for this request. June 28 remains in the history as the partial-report date. |

After the skip link, one, two, and three Tabs reached the decision, evidence, and report-status links. Enter focused the matching heading. From the evidence heading, the third Tab reached the correction and the fourth reached the original report. The labels put the current figure first and identified the original figure as previously reported. From Report status, one Tab reached the closeout record. All three records opened by keyboard. The scripted routes took about 0.3 seconds after Chrome launched.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo offline correction restore · December 8, 2026

**Passed in a temporary fictional ZIP.** I extracted five HTML files into a fresh folder, checked that they matched the export byte for byte, then removed the staging copy. A fresh desktop Chrome session opened the restored `index.html` with the browser network disabled. The test used a small HTML copy of the correction rehearsal.

| What the reader verified | File in the restored ZIP |
| --- | --- |
| **10 of 16** is the current result after reading help. The fictional August 2 correction explains the counting error. | `correction.html` |
| **11 of 16** stays in the history as previously reported. | `july-report.html` |
| The goal stays at **73 of 100**. The follow-up stays **closed July 26** because the matched checks answered the June 28 request. | `index.html` and `july-minutes.html` |
| **June 28** stays in the history as the partial-report date. | `june-report.html` |

From the restored homepage, Tab reached the skip link and Enter moved focus to the main content. One to four more Tabs reached the four source links in the order listed above. Enter opened each local record. All links in the export resolved locally. Chrome made zero HTTP requests. The scripted check took about 0.2 seconds after the reader opened. The temporary ZIP and extracted files were removed after the test.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo missing correction file check · December 8, 2026

**Passed in a temporary fictional HTML copy with Chrome offline.** The rehearsal used a file check to set the source status on the temporary reader. It tested the reader in two states.

| State | File check | What opened by keyboard |
| --- | --- | --- |
| Correction missing | The check named `correction.html` as missing. The reader kept **10 of 16** labeled as the current recorded result and marked its correction source unavailable in this copy. | Enter on **Open correction** returned a file-not-found error. **Previously reported: 11 of 16** opened `july-report.html` with the history label intact. `july-minutes.html` still showed the **73 of 100** goal and the **July 26** closeout. |
| Correction restored | The original `correction.html` bytes were restored. The check found all three source files, and the reader showed the correction source as available. | Enter on **Open correction** opened the restored local file. It showed **10 of 16** as current and **11 of 16** as originally reported. |

After the skip link, one, two, and three Tabs reached the correction, original report, and minutes. The first scripted run tried to leave before Chrome finished loading its missing-file error page. The rerun used a fresh offline page for each route and verified both states with zero HTTP requests. The temporary copy was removed after the test.

The physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo stale correction file check · December 8, 2026

**Passed in a temporary fictional copy with Chrome offline.** The test saved a SHA-256 checksum for the verified `correction.html` in a local manifest. It then put an older file at the same path and checked it against that manifest before opening the reader.

| State | Checksum result | What opened by keyboard |
| --- | --- | --- |
| Stale file | **Mismatch.** The file at `correction.html` had checksum `3d5f58a047d46b473f881b078bfa1dabcd9d13167b989e0026c65e7e2f838814`. The temporary reader marked the source unverified. | The link opened the older file showing **11 of 16**. The reader homepage kept **10 of 16** as the current recorded result and **11 of 16** as previously reported. |
| Verified file restored | **Match.** The restored file matched the saved checksum `a9305161553967a8312365b324b900344af5f20b8c1a2afdeb3d2768248f037d`. The temporary reader marked the source verified. | The link opened the August 2 correction showing **10 of 16** as current and **11 of 16** as previously reported. |

In both states, Enter on the skip link focused the main content. One more Tab reached **Open correction file**. Enter opened the local file. The homepage kept the **73 of 100** goal and the **July 26** closeout in both states. Chrome made zero HTTP requests. The temporary files were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo two-ZIP release check · December 8, 2026

**Passed in a temporary fictional export with Chrome offline.** Each ZIP was extracted into a fresh folder. Both passed the SHA-256 checks for `index.html` and `result.html` against their own `manifest.sha256`. A separate `release-note.html` identified which export was current.

| Restored ZIP | Checksum result | What the reader showed |
| --- | --- | --- |
| `v1.zip` · July 26, 2027 | **Pass.** Both files matched the v1 manifest. | The homepage showed **v1** and July 26. The result was **11 of 16**, the figure reported on July 26. |
| `v2.zip` · August 2, 2027 | **Pass.** Both files matched the v2 manifest. | The homepage showed **v2** and August 2. The result showed **10 of 16** as current and **11 of 16** as previously reported. |

From the release note, Enter on the skip link focused the main content. One more Tab reached the latest export and two Tabs reached the earlier snapshot. Enter opened each homepage. Its version and date matched the release note. The skip link and one more Tab then reached **Open result**. Both homepages retained the **73 of 100** goal and the **July 26** closeout. Chrome made zero HTTP requests. The version came from the release note, and the checksums verified the files within each copy. The temporary ZIPs and release note were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo missing release note check · December 8, 2026

**Passed with two temporary fictional ZIPs in offline Chrome.** Both copies were extracted into fresh folders and passed the SHA-256 check for their homepage and result file. The test removed the separate `release-note.html` before opening either snapshot.

| State | What the reader showed | What opened by keyboard |
| --- | --- | --- |
| Release note missing | The homepages showed **v1 · July 26, 2027** and **v2 · August 2, 2027**. Both asked readers to check the separate note to confirm which export was current. Both kept the **73 of 100** goal and **July 26** closeout visible. | **Open snapshot result** showed **11 of 16** as reported July 26 in v1. In v2 it showed **10 of 16** as the corrected result in that snapshot and **11 of 16** as previously reported. |
| Release note restored | The original note identified **v2 · August 2, 2027** as the latest export. | **Open August 2 export** opened `v2/index.html`. The homepage heading matched the version and date in the note. |

In each route, Tab reached the skip link, Enter moved focus to the main content, and one more Tab reached the source link. Enter opened the local file. Chrome made zero HTTP requests. The temporary ZIPs, extracted files, and release note were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo wrong-link release note check · December 8, 2026

**Passed in a temporary fictional copy with Chrome offline.** The release note named **v2 · August 2, 2027** in both runs. Only the link destination changed.

| State | Where the link went | What the reader showed |
| --- | --- | --- |
| Wrong link | `v1/index.html` | The homepage heading showed **v1 · July 26, 2027**, which differed from the release note. It labeled **11 of 16** as the figure reported July 26. |
| Link fixed | `v2/index.html` | The homepage heading showed **v2 · August 2, 2027**, matching the release note. It showed **10 of 16** as corrected and **11 of 16** as previously reported. |

In both runs, Tab reached the skip link, Enter moved focus to the main content, and one more Tab reached **Open August 2 export**. Enter opened the local page. Comparing its heading with the release note revealed the mismatch in the first run. Both pages kept the **73 of 100** goal and the **July 26** closeout visible. Chrome made zero HTTP requests. The temporary files were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo release link check before publication · December 8, 2026

**Passed in a temporary fictional copy.** Before opening Chrome, a local script read the release note's named version and date, followed its link to the local file, and compared that file's heading with the note.

| State | Check output |
| --- | --- |
| Wrong link | **FAIL.** The release note expects **v2 · August 2, 2027**. The linked `v1/index.html` shows **v1 · July 26, 2027**. |
| Link fixed | **PASS.** The linked `v2/index.html` matches **v2 · August 2, 2027**. |

In offline Chrome, Tab reached the skip link, Enter focused the main content, and one more Tab reached **Open August 2 export**. Enter opened `v2/index.html`. It showed **10 of 16** as current and **11 of 16** as previously reported. It kept the **73 of 100** goal and **July 26** closeout visible. Chrome made zero HTTP requests. The check ran only in the temporary copy, which was removed after the rehearsal.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo right-link, wrong-result check · December 8, 2026

**Passed in temporary fictional copies.** Both ZIPs passed their rebuilt SHA-256 checks. The release link and destination heading matched **v2 · August 2, 2027** in each copy. A separate local check compared the two figures on the page with the dated fictional correction record.

| State | Result check |
| --- | --- |
| Figures swapped | **FAIL.** The page showed **11 of 16** as current. The correction required **10 of 16**. The history showed **10 of 16** where the correction required **11 of 16**. |
| Figures fixed | **PASS.** The page matched the correction with **10 of 16** current and **11 of 16** previously reported. |

The first Chrome run reached the corrected page. Its scripted text check expected both figures on one line. The rerun checked each paragraph separately. From the fictional release note, Tab reached the skip link, Enter focused the main content, and one more Tab reached **Open August 2 export**. Enter opened the corrected page. The August 2 heading, both figures, the **73 of 100** goal, and the **July 26** closeout were visible. Chrome made zero HTTP requests on the rerun. The temporary files were removed after the rehearsal.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo full pre-publication check · December 8, 2026

**Passed with four temporary fictional ZIPs.** After extraction, the same local check verified file checksums, compared the release note with the linked page, and compared the page's figures with the separate fictional correction record.

| ZIP under test | Check output |
| --- | --- |
| Wrong link | **FAIL link.** The note expected **v2 · August 2, 2027**. The linked `old.html` showed **v1 · July 26, 2027**. |
| File changed after checksums were saved | **FAIL checksum.** The check named `current.html` as the file that differed from the manifest. |
| Swapped figures with rebuilt checksums | **FAIL result.** The current figure was **11 of 16** instead of **10 of 16**. The history showed **10 of 16** instead of **11 of 16**. The link and checksums passed. |
| Clean copy | **PASS.** The checksums, release link, and both figures matched. |

In offline Chrome, Tab reached the skip link, Enter focused the main content, and one more Tab reached **Open August 2 export**. Enter opened the clean copy. It showed **10 of 16** as current and **11 of 16** as previously reported, with the **73 of 100** goal and **July 26** closeout still visible. Chrome made zero HTTP requests. The temporary files were removed after the rehearsal.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo failed-release handoff check · December 8, 2026

**Passed in a temporary fictional portal with Chrome offline.** The rehearsal used August 9, 2027 as the date of the staged replacement. A local script compared its current and historical figures with the expected correction before it could change the reader link.

| State | Check and keyboard result |
| --- | --- |
| Before staging | **Open available export** opened the verified **August 2, 2027** copy. |
| After rejection | The staged August 9 copy showed **11 of 16** as current and **10 of 16** as historical. The check rejected it. The reader link stayed the same and still opened **August 2, 2027**. |
| After the fix passed | The staged figures matched the correction. The script switched the reader link only after that check passed. The same keyboard route opened **August 9, 2027**. The August 2 file remained intact. |

In all three states, Tab reached the skip link, Enter focused the main content, and one more Tab reached **Open available export**. Enter opened the available copy. Each opened copy showed **10 of 16** current, **11 of 16** previously reported, the **73 of 100** goal, and the **July 26** closeout. Chrome made zero HTTP requests. The temporary portal was removed after the rehearsal.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo post-release rollback check · December 8, 2026

**Passed in a temporary fictional portal with Chrome offline.** The reader started on the August 9 copy. The test removed its required correction file after verifying that it opened.

| State | What opened by keyboard |
| --- | --- |
| Before failure | **August 9, 2027** and its required correction both opened. |
| Source missing | The **August 9** homepage still opened. **Open required correction** failed with a file-not-found error for `august-9/correction.html`. |
| After rollback | The reader link opened **August 2, 2027**, and its required correction opened. August 9 stayed out of the reader route and its source remained missing in the test copy. |

From the reader and export pages, Tab reached the skip link, Enter focused main content, and one more Tab reached the next link. The restored August 2 route showed **10 of 16** as current, **11 of 16** as previously reported, the **73 of 100** goal, and the **July 26** closeout. Chrome made zero HTTP requests. The temporary portal was removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo old-bookmark recovery check · December 8, 2026

**Passed in a temporary fictional copy with Chrome offline.** The test opened the saved address for **August 9, 2027** directly. The page said the copy was held for repair. Its required correction file remained missing.

| Step | Keyboard result |
| --- | --- |
| Find the recovery link | The first Tab focused **Skip to main content**. Enter moved focus to the main content. The second Tab focused **Open the verified August 2 copy**, ahead of the broken correction link. |
| Open August 2 | Enter opened the **August 2, 2027** page. It showed **10 of 16** as current, **11 of 16** as previously reported, the **73 of 100** goal, and the **July 26** closeout. |
| Open the correction | From August 2, Tab and Enter activated the skip link. The next Tab focused **Open required correction**. Enter opened the August 2 correction with both figures intact. |

Chrome made zero HTTP requests and never requested the missing August 9 correction. The temporary files were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.

### Solo correction bookmark check · December 8, 2026

**Passed in a temporary fictional copy with Chrome offline.** The bookmark pointed directly to `august-9/correction.html`. It skipped the August 9 homepage.

| State | What opened |
| --- | --- |
| Recovery page absent | Opening the bookmarked August 9 correction returned a file-not-found error. |
| Recovery page added | The same bookmark opened a page that said **August 9 correction held for repair**. From that page, the first Tab reached **Skip to main content**. Enter focused the main content. The second Tab reached **Open the verified August 2 correction**. Enter opened `august-2/correction.html`. |

The August 2 correction showed **10 of 16** as current and **11 of 16** as previously reported. Chrome made zero HTTP requests. The recovery page and temporary files were removed after the test.

Physical-phone, VoiceOver, and real second-publisher checks remain unverified. The published reader, actual DCG records, and live tracker were unchanged.
