# DCG Facebook drafts

This workflow is draft-only. Save and verify files locally, then hand them to the user for review. Never post, schedule, queue, or send Facebook content through a browser, connector, API, or automation. User approval marks a local draft as reviewed. Any sharing is a separate manual action by the user. Save requested copy-ready recaps as `recap-copy-ready.txt` in the same ignored meeting folder and record the review status in `source-checks.md`.

Use the [shared evidence handoff](../../dcg-simbli-sync/SKILL.md#shared-evidence-handoff). Match the meeting date, session and Simbli ID. Use supplied Facebook examples as style references and verify their claims against saved sources.

## Write a full community walkthrough

Use the supplied longer posts as examples for depth and structure as well as tone. Start with a short overview. Use descriptive topic headings and short paragraphs so readers can skim on a phone. Cover each major supported topic with what happened or is proposed, why it matters, and what readers can check next. The record determines how much detail each topic can support.

- **Preview.** Walk through the major reports, hearings, readings and proposed actions. Give the meeting date, agenda items, likely practical effects and public packet links. Label a waiver or vote as proposed. Separate routine grouped items from items readers may want to follow closely.
- **Policy spotlight.** Give the agenda item, reading stage and exact policy title. Explain the prior rule or identify a new policy, describe verified additions and deletions, and give a concrete example of what the change would mean. Use visual markup or verified prior text, label comparisons by source and edition, and keep unresolved choices visible. Use the minutes and posted text for a later status note when available.
- **Recap.** Use the minutes for recorded motions, votes and versions. Use the matched transcript for substantive discussion, with verified timestamps and corroborated speaker names. Group major votes and reports into distinct topics. Explain what each decision authorizes, what families or staff might notice, and what follow-through still needs evidence. Label staff statements as reports. When minutes are pending, attribute clearly audible actions to the recording and keep the official outcome pending. Omit unclear claims. Keep unstated effective dates open and record material corrections.

For both previews and recaps, check the agenda item inventory before finishing. Give each major community-facing topic enough room to explain what changes, who is affected, what the record says, and what readers can look for next. Include substantive staff reports as well as decisions. Use the longer supplied examples to judge coverage. Let verified information determine length.

- For schedule changes, list the affected dates, what each meant before and what it would mean under the proposal or approved amendment.
- For enrollment, permits and finances, show the dated figures, comparison period, and measure or fund. Compare like with like and explain what each number counts.
- For district projects, give dated milestones and label them as planned, completed, or approved based on the record.
- For funding mismatches, identify each document, year, and amount. Explain what the motion establishes and which attachment, calculation, or actual cost remains open.
- For policy coverage, name who recommends, decides, and reports, when the text calls for action, and which records families can use to check follow-through.

Put a public link close to the relevant topic where available, or identify the agenda item and packet page so readers can find it. In the source checks, record which major agenda topics were covered and why significant items were omitted or held.

Use ordinary text, blank lines, bullets and public links. Use light emoji and a community question when supported. Include a short independent-summary line. Check numbers against the exact source period and measure. Keep private paths, identifying details and matching reports out of drafts.

When asked for an expanded replay of an existing edition, save it in an ignored `expanded-review/` subfolder for that meeting, with its own `source-checks.md`. Preserve the earlier copy-ready file, its approval and input fingerprints. An expanded edition starts as a local draft for separate review.

## Review sensitive claims before saving

Apply these checks to each preview, spotlight and recap, including the headline, quotes and closing question.

- **Allegations involving individual administrators.** Focus on verified public actions. Include an allegation only when it is necessary to explain a material public action and a verified public record supports the attribution. State clearly whether the record documents an allegation or a formal finding. Use a name only when it is essential to understanding the action. If the source or status is unclear, omit the claim and flag it for review.
- **Potential conflicts of interest.** Report documented disclosures, recusals, abstentions or formal findings with their source and exact status. An abstention or reported relationship alone does not establish a conflict. Leave suspected conflicts out of the draft and flag material questions for review.
- **Unverified motives.** Describe documented actions and attribute stated reasons to the source. Omit speculation about why someone acted, including speculation phrased as a question.
- **Confidential information.** Omit confidential student, personnel, medical, privileged and closed-session details, including combinations of facts that could identify someone. A detail appearing in a packet or recording does not settle whether it is suitable to repeat. Use a public, non-identifying description of the action when available. If confidentiality is unclear, omit the detail and flag the question.

In `source-checks.md`, record the category, agenda item, public source location when appropriate, and whether the wording was kept, narrowed, omitted or held for review. Keep withheld details out of the review note. Before saving, reread the draft on its own and check that it makes no stronger claim than the cited record.

Save to the ignored folder `.local-facebook-drafts/YYYY-MM-DD-MID/` at the repository root. Before writing in a fresh checkout, verify the path is ignored with `git check-ignore`. If needed, add `/.local-facebook-drafts/` to the repository’s local Git exclude file (find it with `git rev-parse --git-path info/exclude`) and verify again. Keep this exclusion local. Use `preview.txt`, `spotlight-<policy-number>.txt` and `recap.txt`. Normalize policy identifiers to lowercase and replace punctuation with hyphens. Use one `source-checks.md` for agenda items, PDF pages, timestamps, reviewed record versions and unresolved claims.

Reuse the same meeting and output keys on each run. If source inputs and drafting rules are unchanged and the existing drafts have passed the sensitive-claims review, reuse them without rewriting. When safeguards change, review existing drafts on the next run even if the sources are the same. On a requested replay with changed inputs, preserve unrelated draft edits and revise affected working drafts in place. Preserve approved copies and their recorded checksums. Preserve the historical preview as a preview. Record each correction once. Verify a replay by comparing the file inventory and hashes before and after the repeat. Keep this workflow local.
