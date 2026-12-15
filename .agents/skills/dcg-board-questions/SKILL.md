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

Use the [shared evidence handoff](../dcg-simbli-sync/SKILL.md#shared-evidence-handoff) and link the detailed question index from the dated review. Number clips sent for confirmation and give each a public timestamp. Apply replies only to the named or numbered clips. If a reply contains a placeholder or the clip is ambiguous, leave that label open. Record staff questions in the detailed review when relevant and exclude them from the Board-member list. After edits, compare the detailed index, public count, and meeting filter. December 14 is a replay example with ten confirmed Board questions and one staff question kept in the detailed index.

## Batch review of questioners

Run the [local speaker-review helper](../../../scripts/review_dcg_speakers.py) from the checkout with Python, NumPy, Sherpa-ONNX, FFmpeg, and a local Sherpa-ONNX speaker embedding model.

```bash
python3 scripts/review_dcg_speakers.py \
  --config "$DCG_SPEAKER_CONFIG" \
  --meeting november-23-2026 \
  --output "$DCG_SPEAKER_REPORT"
```

Set both variables to private paths outside the checkout. Use a new output file per run. The meeting value is the anchor on the public questions page. Use the verified attendance for this meeting and independent references for those attendees. The helper skips same-recording references by default. Use `--include-same-recording` for a batch review with confirmed clips from other parts of the meeting. The helper excludes overlapping and immediately adjacent clips. `--min-similarity` controls which private candidates are flagged and defaults to 0.70. The JSON fields are illustrated below with placeholders.

```json
{
  "model": "speaker-embedding.onnx",
  "references": [
    {
      "name": "Confirmed Board member",
      "recording": "earlier-meeting.m4a",
      "start": 120,
      "end": 135,
      "evidence": "Earlier meeting and source that identifies this speaker"
    }
  ],
  "meetings": {
    "november-23-2026": {
      "recordings": {"NpTzeJqjMAM": "meeting.m4a"},
      "attendees": ["Confirmed Board member"],
      "captions": {"NpTzeJqjMAM": "meeting.vtt"},
      "clips": {
        "Exact question heading from the public page": {
          "video": "NpTzeJqjMAM",
          "start": 400,
          "end": 408
        }
      }
    }
  }
}
```

Paths are relative to the private config. The optional captions use WebVTT or SRT-style timestamps in original recording time. If there are no saved timed captions, transcribe the matching local recording first. If you use an excerpt, account for its offset before comparing it with the recording. Text matches are leads. Check the recording and add a private clip range for a question whose time is missing, whose reply time cannot bound the clip, or whose clip includes another speaker.

After updating the public questions page, run `python3 scripts/check_publication_claims.py` from the repository root. Review any findings and correct the affected wording before publishing. Keep automatic-only names private until the recording or an official record confirms the speaker.

Review the local JSON by group. Listen for mixed voices, overlaps, or short clips. Compare plausible names and look for independent evidence for the specific question. Similarity scores are relative comparisons and group numbers can change between runs. A high score or a group assignment does not establish a name. Use the existing questioner label as a check, keep user-confirmed names, and publish new names and source timestamps only after corroboration. Keep the JSON, configuration, audio, captions generated for review, and voice references private. The helper does not write to the public page.
