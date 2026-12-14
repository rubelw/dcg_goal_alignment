# Test-driven governance for the DCG case study

**Independent local pilot · December 13, 2026.** Start by asking what should happen and what would show it happened. Save that test before changing a policy, handbook, or process. The district’s Board and staff retain their roles in adoption, implementation, and review.

## How to use the tests

| Test | What it checks | DCG example |
| --- | --- | --- |
| Requirement | One rule and the evidence that satisfies it | Policy 103 calls for ranked educational needs and a record of progress. |
| Integration | Whether records and steps work together | Trace an approved Roadmap priority to a superintendent goal, agreed written evaluation criteria, and a report for the same period. |
| Regression | Whether a proposed change leaves a required step open | For the Policy 409.01 proposal, check who is covered, handbook and contract terms, the annual Board determination, dates, and staff instructions. |
| Acceptance | Whether the process reached its intended end | Check that the annual results report reached the recipients Policy 103 names. Use comparable measures to assess whether student results improved. |

1. **Red.** Write an ordinary case and an exception before drafting the change. State who acts, when, and what evidence should exist. Run the test against the saved process and record any open evidence.
2. **Green.** Draft and rehearse the revised process. Compare the decision with the expected outcome. After an authorized change takes effect, review the records that show the step happened.
3. **Refactor.** Simplify forms and handoffs. Rerun the old cases and check the new version, effective date, and current evidence before closing an issue.

Use the [policy scenario guide](dcg-document-checks.md#test-what-a-proposed-rule-would-do) for behavior before approval. Use the evidence pilot below to decide what the saved public records support. A successful rehearsal establishes the result of the modeled case. Implementation and effectiveness each require their own evidence.

## DCG pilot and evidence states

Run from the repository root:

```sh
python3 scripts/check_dcg_governance_evidence.py
```

The [pilot data](dcg-governance-pilot.json) defines six Policy 103 tests, four integration tests, and a Policy 409.01 regression review. Each lists a responsible role, period, cadence, authority, expected evidence, and follow-up. Reuse the same structure with `--review PATH` for a later dated, reviewer-entered record. Each check needs a governing authority. Authority and evidence references must resolve to files inside the checkout. For Markdown references, the checker verifies heading fragments and explicit HTML anchors. The reviewer checks whether each source supports the stated criterion and checks page numbers in PDFs. Exit code 1 means a test still needs work. Exit code 2 means the inputs are invalid.

**December 13 result.** Four partial and seven unverified. The saved records show Board-approved Roadmap and goal actions. They leave open how the Board ranked needs, which plan and annual distribution records apply, and the written criteria for the applicable evaluation period. The evaluation source is DCG Policy 302.05. Verify final Policy 600 and Portrait of a Graduate records before testing their implementation. The Policy 409.01 change remains a proposal. [Policy 103](../../policies/verified/policy-103-long-range-needs-assessment.md) · [Policy 302.05](../../policies/verified/policy-302-05-superintendent-evaluation.md) · [Goal and evaluation crosswalk](../../dcg-current/upcoming-agendas/2026-december/goal-setting-evaluation-crosswalk.md) · [December draft tests](../../dcg-current/agenda-history/2026-december/2026-12-14-policy-draft-tests.md).

| Result | Meaning |
| --- | --- |
| Pass | Saved evidence supports each applicable criterion. |
| Partial | Some applicable criteria have evidence and others still need it. |
| Fail | Verified evidence contradicts at least one criterion. |
| Unverified | Evidence is missing or cannot be matched to the applicable source or period. |
| Not applicable | The cited evidence shows the criterion does not apply. |
| Review required | A documented question needs professional judgment or qualified review. |

For each relationship in the review, record the source revision, action date, effective period, role and evidence. For example, connect an approved goal to criteria for the same review cycle, then to a result measured over that cycle. This provides dated relationships for a future graph without requiring a graph database for the pilot.

## Check the order of real events

After each DCG packet, minutes, or progress report review, update the [dated evidence file](dcg-process-trace.json) where new records support a change. Codex can suggest facts and source links. A reviewer checks the governing version, date, page, role, and event before marking it verified. Keep the original rule or record linked.

```sh
python3 scripts/check_dcg_process_trace.py
```

A trace needs at least one check. Check IDs must be unique. The checker verifies the cited files and compares dates for the same rule period. It can test an explicit calendar-day limit when the governing rule supplies one. Missing evidence stays unverified. Events outside the rule period need review. Keep verified Board decisions visible even when later steps remain open. Use the [scenario suite](dcg-document-checks.md#test-what-a-proposed-rule-would-do) to rehearse draft changes separately.

The saved replay verifies that the 2024–25 academic goal vote came before the year-end report. Distribution of that report and the first project report under the November 23 goal remain unverified in this replay. The project check tests order. Checking the monthly reporting cadence needs reports tied to each applicable reporting period.

## Benefits and limits

| Benefit | Limit and how to manage it |
| --- | --- |
| Tests make handoffs, deadlines, and evidence easier to repeat when staff or Board members change. | Test cases age. Name an owner and rerun cases when an authority, form, or edition changes. |
| Draft rehearsals catch missing steps and conflicting instructions before rollout. | A model can miss a branch or misunderstand wording. Have staff check the cited rule, edge cases, and the clean draft. |
| A dated record makes discussions more specific and helps families trace what the Board decided. | Some evidence is confidential. Use public decisions and aggregate results and keep student and personnel details out. |
| A clear result can focus Board oversight on the next decision and its evidence. | Binary targets can encourage box-checking. Pair the procedure checks with measures of service and outcomes. Keep implementation choices with staff. |
| Reusing packet and report evidence limits extra work. | Human review still takes time. Begin with high-impact changes and use qualified review for disputed authority or interpretation. |

A proposed 90-day pilot can use days 1–15 to confirm scope and sources, 16–30 to write cases, 31–45 to link evidence, 46–60 to validate results, 61–75 to test handoffs, and 76–90 to review burden and usefulness. Track which requirements have cases, which cases caught a problem, and how much staff review they needed. Keep any decision to adopt or schedule the pilot separate.
