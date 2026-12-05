# Connect school data to goal tracking

**Independent design for a future system.** DCG uses Frontline for HR, Infinite Campus, and Google Classroom according to the project maintainer. The exact modules, licenses, and permissions still need district confirmation. Start with fictional data. This folder supplies a design, prompts, and a Codex skill for that work.

## Start here

1. Pick one goal. Use the fictional reading example in the [system design](system-design.md#try-one-fictional-cycle).
2. Open this repo as a project in Codex. Copy the [first prompt](prompts.md#1--run-the-practice-cycle). It loads the starter skill directly from this folder.
3. Check the draft against the example. Look for the right goal version, the right counts, and a dated next step.
4. If you want Codex to discover the skill by name, copy the entire [district-goal-integration skill folder](skills/district-goal-integration/SKILL.md) into the workspace's `.agents/skills/` directory. Open a new Codex session and refer to `$district-goal-integration`. Keep the guide folder in this repo. The skill uses its system design as a reference. The copyable prompt also works with the skill in its original location. [OpenAI project skill setup](https://developers.openai.com/api/reference/cli)

[See which tools appear in DCG’s saved packets and what to confirm](dcg-tool-inventory.md).

## Review the pilot before connecting tools

Copy the [one-page tool and data review form](tool-data-review-form.md). Use the [filled fictional example](tool-data-review-example.md) to practice recording who checks each source, what the pilot can use, and what stays on hold.

## What the future system would do

| Step | What the system can do on a schedule | Who owns the decision |
| --- | --- | --- |
| Set a goal | Draft a goal card and trace it to the parent goal. Check for a starting number, target, evidence, owner, and return date. | The Board sets district direction. Superintendent and staff agree on the work they lead. |
| Track progress | Read approved data feeds, check who was counted, flag missing evidence or missed targets, and prepare draft reports. | The data owner checks the figures. Principals and staff decide how to respond. |
| Give feedback | Draft a short note and suggest the next evidence check. Group public results for the Board. | The designated evaluator owns individual feedback. The superintendent reviews the Board report. |
| Carry work forward | Track due dates and prompt the owner when evidence is late. Flag plans affected by an approved change. | The secretary verifies Board decisions. Owners confirm changes to their plans and close work with evidence. |

[System design and vendor setup](system-design.md) · [Copyable prompts](prompts.md) · [Starter skill](skills/district-goal-integration/SKILL.md) · [Existing goal tracker example](../../examples/goal-tracker/README.md)
