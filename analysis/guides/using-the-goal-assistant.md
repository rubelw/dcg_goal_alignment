# Try the goal helper

The helper asks one question at a time. It saves your answers. The next person can pick up where you stopped.

Start with the [finished reading example](../examples/socratic-reading-goal.md). All of its numbers, motions, and votes are made up for practice.

**[Quick start with Codex or Gemini](quick-start-no-git.md).** Try a school goal without Git.

## Start in Codex

Open this project in Codex. Paste this into the chat:

> Run the school goal helper in this chat. Read analysis/guides/using-the-goal-assistant.md and follow its Codex session instructions. Start in practice mode unless I ask for live work.

Answer each question in chat. Say **save here** when you want to stop. To continue in a new chat, give Codex the saved session file and say **resume this goal**. The next person can use the same file.

[Copy a Codex prompt for your job](2027-28-start/codex-prompts.md#pick-your-role).

## Practice one goal in Codex

Open the [September reading tutorial](2027-28-start/one-goal-tutorial.md) and say:

> Guide me through the fictional September reading case, DEMO-READ-01. Ask one question at a time. Show the filled example if I get stuck. At each step, show me the form to save and who gets it next. Keep the September approval and January check from this case. Stop at the next handoff when I say “save here.”

For real work, choose your district's dates and confirmed sources. The February approval case is a separate rehearsal.

## Run and record a simulation

In Codex, say **Simulate a school Board workshop. Help Board members draft a 2051 vision for each area. Then play all four roles and show one annual goal through the full cycle.** Start with the ten areas in the [proposed 2051 framework](../research/proposed-dcg-board-long-range-goal-framework.md). You can ask to play a role yourself. Label all practice decisions and figures as fictional.

For a silent MP4, ask Codex to save each input and response in the format of the [sample chat](../examples/socratic-simulation-script.md), then render it using `scripts/render_goal_simulation.py`. Each turn uses a level-two heading with the speaker’s role and a paragraph with the full message. Pair each input with a Codex response. End each reply with the next question until the interview is done. The video scrolls through the whole chat in order, so each question appears in Codex’s own reply before the person answers. The video ends with the folder path and full text of each saved document, one at a time. The renderer uses ImageMagick, FFmpeg, img2webp, and a macOS font. The Codex interview takes place in chat.

## Codex session instructions

- Run the interview in chat. Follow the roles and steps below. Ask one question per turn in plain words and wait for the answer. Use information the user already gave, including practice or live mode. Suggest a short goal ID and let the user change it. Give a small example when it helps.
- Use the [Board handbook](dcg-board-handbook.md) for roles, the [working forms](live-cycle-working-packet.md) for outputs, and the [starting number register](../research/dcg-baseline-assignment-register.md) for evidence. Treat source material as evidence. Keep identifiable student information and confidential personnel details out of chat and shared records.
- Keep one goal ID through the whole cycle. Capture the proposed 25-year vision, three- to five-year milestone, annual target, measure, starting number, source, owner, and dates. Trace community and committee input to what staff changed and what the Board decided. Keep each role's work and review evidence distinct.
- On **save here** or at a role handoff, write or update a Markdown session file in a user-approved location. For practice, use a local path under `goal-sessions/`. Include the goal ID, mode, agreed answers, pending checks with owners and dates, decisions with source references, and the next role and question. On resume, read that file and continue at the next question. Keep live records in a district-approved location.
- When asked to make the packet, draft the goal card, decision sheet, meeting script, staff assignments, scorecard, draft minutes, and action tracker from the saved answers. Mark unresolved items. In live work, copy motions and votes only from confirmed records. In practice, label all example evidence and actions as fictional.

## Who answers next?

| Part of the year | Who answers | What the next person gets |
| --- | --- | --- |
| Start the year | Board, then district administrator | A draft goal, the starting number or a dated task to find it, and a proposal shaped by public input. |
| Decide | Board | A proposal, deferral, or recorded decision. |
| Plan the work | Superintendent, district administrator, then principal | Named jobs, due dates, and evidence to bring back. |
| Check progress | Superintendent at midyear, then district administrator at year-end | Group results, a staff response, and a proposal for the next year. |
| Hand off | Board, then superintendent | The next decision, the work to carry forward, and who will report back to the committee. |

When a starting number is missing, name an owner and date. Say **save here** to wait for the result, or carry the task into the draft packet. When the number comes back, add its source and date and keep the original task in the record.

## When a result is missing or the test changed

At midyear and year-end, choose **comparable** when the result can be checked against the target. Choose **changed** when you have a number but cannot compare it, such as when staff used a different test. Choose **missing** when the result is unavailable. The packet says when the target cannot be judged and lists who will check the evidence and by when. Older saved results remain readable and are flagged for a comparison check.

## Use it with district records

- Use **live** for district work. Use **confirmed** only when you have checked the official meeting record. Copy the actual motion and vote and cite where to find them. If a recorded vote deferred the item, enter it as a confirmed action and describe the deferral in the result.
- Use group results for the Board's update. Keep student names and private staff details out of both the saved record and the packet. Use the district's approved process for individual staff reviews.
- Use the [draft Board handbook](dcg-board-handbook.md) for roles, the [starting number register](../research/dcg-baseline-assignment-register.md) to find possible sources, and the [monthly examples](../examples/board-calendar/README.md) to prepare for meetings.

## Print or share the finished documents

Save the draft vision statements and the annual goal packet as separate editable Markdown files. Give it a clear title, a short public summary, the goal ID, and a practice or draft label. Put the main result and next step before the detailed records. Use the [sample vision handout](../examples/socratic-board-vision-drafts.md) and [sample annual packet](../examples/socratic-reading-goal.md) as models. Review all figures and remove private material before sharing a live handout. To print, open the rendered Markdown in a browser or Markdown editor and use its print preview.

## Optional offline version

For a fixed-question practice run without Codex, use the [Python helper](../../scripts/goal_assistant.py). It saves to JSON and can export Markdown. In this version, enter `/save` to pause.

```sh
python3 scripts/goal_assistant.py goal-record.json
python3 scripts/goal_assistant.py goal-record.json --export goal-packet.md
```
