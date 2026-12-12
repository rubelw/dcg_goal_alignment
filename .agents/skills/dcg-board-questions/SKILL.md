---
name: dcg-board-questions
description: Build and maintain timestamped DCG Board question and response indexes from saved meeting transcripts and recordings, with verified questioner labels and AI-summarized responses.
---

# Index DCG Board questions and responses

Use the [transcript catalog](../../../sources/dcg/board_meetings/transcript-index.md) to match the agenda, transcript, video ID, and session. Use an existing meeting question index when present. Otherwise, put one in the matching `minutes_and_transcripts/` folder. Update that index by meeting ID, agenda item, and question timestamp. Keep follow-ups distinct when they ask for different information.

1. Read the transcript around each substantive Board question or request. Locate the response in the same exchange or a dated later public record. Record question time, questioner, plain-language question, response time, a plain-language AI summary of the answer, and the source for each. Summarize the substance of replies and distinguish different views when they matter. Omit responder names. Mark partial, deferred, or no answer found when the reviewed record supports that status. Use minutes for any motion or vote.
2. Verify each questioner independently. Reuse the [saved voice references](../../../sources/dcg/board_meetings/2026-11-board-meeting/goal-discussion-question-index.md#voice-references-for-other-meetings). Compare a clean clip with longer independently identified samples, including plausible alternatives when available. Check the meeting video, introductions, or explicit naming of the person as they speak. Roll call confirms who was present. A transcript label, similarity score, or attendee list alone leaves identity unverified.
3. Keep existing **user-confirmed** labels and use **audio and video** only when both support the name. Record the supporting timestamps. Use **speaker unverified** when the evidence is weak, overlapping, or contradictory. Keep media, clips, voice profiles, model files, and private paths outside Git.
4. Refresh the [public questions list](https://rubelw.github.io/dcg_goal_alignment/dcg-case-study/board-questions/) when the meeting review supplies a new or changed exchange. Group by meeting and link the detailed index and timestamped recording. Label partial coverage. Keep only public discussion in the community summaries. Keep approved goals and the live tracker unchanged.

After updating the public questions page, run `python3 scripts/check_publication_claims.py --fix` from the repository root. Review the diff and keep automatic-only names private until the recording or an official record confirms the speaker.
