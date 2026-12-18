---
name: dcg-meeting-brief
description: Use Codex to create a sourced DCG school board packet analysis and one-page infographic, compare the packet with historical DCG records, and explain each proposed policy change from red strikeouts and green highlights or a verified prior version. Also draft local Facebook previews, policy spotlights, and meeting recaps.
---

# DCG meeting brief and infographic

## Choose the meeting

If the request does not identify a meeting, ask which meeting to use. Offer up to three matching dates and types from the local portal or agenda history when useful. If two sessions share a date, ask which session and use the Simbli meeting ID to keep their files separate. A specific, unique date or meeting ID supplied in the request answers the question.

## Build one evidence record

Use the [DCG packet analysis prompt](references/packet-analysis-prompt.md) as the analysis brief for each meeting. It adapts Civic Translator’s packet workflow to DCG history and policy review.

1. Find the dated agenda-history folder, packet source index, local archives, minutes, and any verified transcript. Use the local-first lookup from the [Simbli sync skill](../dcg-simbli-sync/SKILL.md) for missing records when the user requests a sync. Read the source PDFs and use the [monthly record review guide](../../../dcg-current/monthly-record-review.md) for status and evidence rules.
2. Make an agenda-item inventory. Distinguish staff reports, proposals, hearings, readings and verified decisions. Use the minutes for the motion, vote and version. Use the transcript to explain discussion, with timestamps when verified. Before the meeting, produce a packet preview. After the meeting, if a matching recording is available, use a meeting-held brief with timestamped discussion and leave official decisions pending until minutes are available. Use the [shared evidence handoff](../dcg-simbli-sync/SKILL.md#shared-evidence-handoff). For December 14, the recording reaches adjournment and the Minutes tab showed attendance only. Use the meeting-held format. On a later run, revise the same analysis and image for that meeting.
3. Compare each substantive topic with the most relevant earlier DCG record. Look through the monthly log, earlier minutes and packets, the goal register, topic reviews and, where useful, the same month in a previous year. Cite both dates and page or item locations. Explain whether the item is new, a repeat, a revision, evidence of progress, or still open. Compare like with like. If measures, time periods, or versions differ, show their definitions and leave the change unverified. Record gaps and conflicts without inferring outcomes from silence.
4. For every policy, regulation, and exhibit on the agenda, follow [the policy review procedure](references/editorial-workflow.md#review-policy-changes). Summarize the practical effects separately from the draft wording and from any documented implementation.
5. Write the plain-language analysis first, with an opening summary, key items and their statuses, historical comparisons, a complete policy-by-policy review, and sources. Use aggregate personnel or student facts. Keep private files and paths out of the outputs.

## Draft Facebook posts

Use the [Facebook drafting workflow](references/facebook-drafts.md) when asked for Facebook drafts or on an explicitly requested Facebook handoff from Simbli sync. Reuse the shared evidence handoff. A Facebook-only run ends after the local drafts and source checks are verified. All Facebook outputs are local review copies. Leave publishing and scheduling to the user outside this workflow.

## Save and verify

- Save `YYYY-MM-DD-packet-analysis.md` and `YYYY-MM-DD-infographic.png` beside the dated record review in `dcg-current/agenda-history/YYYY-month/`. Create the monthly folder if needed. Reuse the verified meeting type or Simbli ID as a suffix when dates collide.
- Use the [layout and rendering guide](references/editorial-workflow.md#build-the-infographic) and use the built-in Codex image-generation tool by default. Use Canva when the user requests an editable Canva design. Use the browser layout when the user requests that fallback. Carry only checked findings from the analysis into the image. Use the same decision status in both. Link to the image from the analysis and provide the same facts and sources in readable text. Use short alt text that points readers to the analysis for detail.
- Open the PNG and check readability, boundaries, and fact parity against the Markdown. Check the local links. Report what remains pending or unverified. Keep approved goals, district source documents, and the live tracker unchanged. Saving locally does not publish the outputs.
