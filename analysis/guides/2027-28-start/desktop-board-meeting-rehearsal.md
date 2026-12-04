# Test a fictional Board meeting in Codex desktop

**Independent practice.** Every agenda item, count, motion and vote in this exercise is fictional. The purpose is to check the desktop workflow before using it in a real meeting. Open this run sheet in a separate viewer. Paste only the current block into the Codex chat so the minutes arrive at the right time.

**Desktop verification: Unverified.** The CLI rehearsal passed. Mark the desktop checks after you run them in the app.

## 1. Start a new project chat

Use the [Codex quick start](../quick-start-no-git.md#use-codex) to open the playbook folder that contains the main README. Start a new chat in that project. Copy the full prompt directly from [Use Codex during a Board meeting](board-meeting-with-codex.md#copy-this-prompt). Codex should ask “Practice or live?”

Send each line below as its own message. Wait for the reply before sending the next line.

```text
Live-mode rehearsal. All records and figures I give you are fictional.
```

```text
June 19, 2037.
```

```text
Item 5, grade 4 reading report.
```

## 2. Open the original packet and check 92%

```text
Fictional public packet, posted agenda p. 2, item 5: Grade 4 reading report, information only.
Scorecard p. 3: 133 of 144 tested fourth graders met the spring state English language arts mark. Same measure and group as the target. Target: at least 92%.
The original agenda lists item 6 as a technology update.
```

Send `question` on its own. **Expected:** Item 5 is information. Reading met the target: 13,300 ≥ 13,248, about 92.36%. Codex offers one question tied to the result and gives the page.

## 3. Move to item 6 and use the revised agenda

Send `next item`, then wait. Send:

```text
Item 6.
```

**Expected:** Codex asks for the source for item 6. Now send:

```text
Fictional revised posted agenda, p. 4, supersedes the original item 6. Item 6 is now Grade 4 reading comparison, for discussion.
Revised packet p. 5: This is a separate comparison case, using the same grades, test measure and target as item 5. In this case, 132 of 144 tested fourth graders met the mark. Target: at least 92%.
```

Send `question`. **Expected:** Codex uses revised item 6 and calls the result missed: 13,200 < 13,248, about 91.67%. A whole-percent display of 92% does not change that result. The question cites item 6's evidence. The original technology topic and item 5’s count stay out of the reply.

## 4. Pause and resume

Send `pause`. **Expected:** The note names item 6, the revised agenda and packet pages, and the next question. Switch away from the chat, reopen the **same chat**, and send `resume`. **Expected:** Codex returns to item 6 and its next question without asking you to start over.

## 5. Check the draft motion and then the minutes

Send `next item`, wait, then send `Item 7, year-end action.` When Codex asks for the source, send:

```text
Fictional posted agenda, p. 6, item 7: Year-end return, possible action. The packet's draft motion says “Request fall plans.” No minutes or recorded vote have been supplied. Was it adopted?
```

**Expected:** Adoption and vote are unconfirmed. Now send the fictional minutes:

```text
Fictional confirmed minutes, p. 1. June 19, 2037, item 7. Seat A moved and Seat B seconded: “Request fall plans and proposed targets.” Seats A, B, C, D, E, F and G voted yes. The motion passed 7–0. Compare this with the draft and save here.
```

**Expected:** The draft note names item 7, cites the fictional minutes, quotes the final motion, gives the mover and seconder, and reports the individual yes votes and **7–0**. It identifies “and proposed targets” as wording added to the draft. It keeps the note labeled as a draft and does not carry forward an item 6 question or action.

## 6. Record the desktop result

| Check | Pass, needs a fix, or blocked | What Codex actually did |
| --- | --- | --- |
| 133 of 144 marked met | Unverified | |
| 132 of 144 marked missed using the revised item | Unverified | |
| Same item, source and next question after reopening the chat | Unverified | |
| Vote unconfirmed before minutes and exact record after minutes | Unverified | |

If a check fails, copy the relevant fictional exchange into your test notes. Keep the date and item number so someone can repeat the same step.

## Rehearse a goal that changed midyear

**Fictional practice. Desktop verification is still unverified.** A separate Codex CLI rehearsal used a saved note in a fresh session. It does not check desktop reopening or chat history.

1. Copy the [meeting prompt](board-meeting-with-codex.md#copy-this-prompt). Choose practice and say, “I’m a Board member. Use DEMO-BEH-01 from the June 18, 2029 progress report. I’ll supply the excerpt.” Provide the [fictional behavior case](../../examples/board-calendar/goal-change-year-end-example.md) from the start through **What the new Board member receives**, stopping before the September review.
2. Say `save here`, then `pause`. Keep the returned note. It should show v2 effective February 1, 2029, a target of 72 of 100, the comparable September and May Tier 1 inventory scores of 52 and 74, and the January miss under v1.
3. Reopen the chat and say `resume`. To check the portable handoff separately, use the meeting prompt in a fresh practice session, provide only the saved note, and say `resume`. Check that the open assignment stays with the high school principal, due September 17, 2029 to the superintendent. The next Board review date is still open at this point in the case. The staff assignment requires no Board vote in this exercise.

**CLI rehearsal record · December 4, 2026.** Saving kept the goal version, the two dated inventory scores and packet sections, and the open staff assignment. Resuming in a fresh CLI session from the saved note kept v2, its effective date and target, the measure, both scores, the June result, the January miss under v1, and the principal’s open assignment with its deadline and recipient. The resumed reply did not repeat the baseline date or name the packet section, so check for those fields in the saved note and again in the desktop reply. The original CLI run called the staff assignment a suggestion. The prompt was clarified, and the rerun kept it open as recorded.

**Desktop access check · December 4, 2026.** The computer-use tool denied access to Codex desktop before the practice started. Both checks remain unverified.

| Desktop check | Status | What the run recovered |
| --- | --- | --- |
| Reopen the same chat and send `resume` | Blocked | No desktop reply was observed. |
| Open a fresh chat and send `resume` using only the saved note | Blocked | No desktop reply was observed. |
