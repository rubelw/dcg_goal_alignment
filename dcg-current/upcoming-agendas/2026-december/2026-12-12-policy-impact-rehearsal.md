# December policy-impact rehearsal · December 12, 2026

**Fictional replay.** Tested the [policy impact builder](https://github.com/rubelw/dcg_goal_alignment/blob/main/scripts/build_dcg_policy_impacts.py) in a temporary copy using the saved December 14 agenda, draft index and PDFs. The test added fictional decision text and entered its citations in the copied review data by hand. December 14 Board outcomes, effective dates, and training availability remain unverified.

| Fictional input | What the rebuilt data showed | What stays pending |
| --- | --- | --- |
| **Policy 102 package, 11(e).** Board waives the second reading and adopts the eight drafts. Fixture states January 6, 2027 as its effective date. | The review links the fictional decision and carries the fixture date. The inventory keeps its original agenda stage. | Training minutes, staff attendance and coverage, and whether the notice and intake updates can be ready by the fixture date. |
| **Policy 504.06, 10(a).** Board adopts at second reading. Fixture gives no effective date. | The review links the fictional decision. The date field stays blank. | Effective date or season, available training time, and registration readiness. |
| **Policy 410.01, 11(f).** Board approves first reading only. Fixture records no waiver or final adoption. | The review links the fictional decision. The inventory still says first reading and has no effective date. | Final action, operative wording, and paid or scheduled training time for substitutes and payroll. |

**Display gap found in the first run.** The [page template](https://github.com/rubelw/dcg_goal_alignment/blob/main/docs/dcg-policy-impacts.md) showed a generic “Board decision” link for both a first-reading vote and an adoption. When the cited decision gave no effective date, the template left the date blank. The rerun below tests both fixes. A reviewer still needs to confirm the exact motion and scope.

**Checks passed.** The baseline matched the saved queue. All 62 draft entries and the other four reviews stayed the same. All three tested plans retained their candidate windows and unverified training feasibility. A repeat build produced identical bytes, and a date with no decision citation was rejected. The original packet and impact files passed before-and-after checksum comparisons. Approved goals, proposed dates, and the live tracker remained unchanged.

## Rerun after the display fix

The builder produced three distinct labels in the temporary copy. Policy 102 showed second reading waived and policy adopted, with the fictional date. Policy 504.06 showed final adoption approved and **Effective date unverified**. Policy 410.01 showed first reading approved and final adoption unverified. A first-reading vote with an effective date was rejected even when a decision citation was supplied. Training feasibility stayed pending. The live review data still contains no December outcome or effective date.
