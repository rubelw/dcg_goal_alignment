# Test changes to DCG policies and handbooks

Start with the [saved rules and test cases](dcg-document-checks.json). Each check names its document, the procedure to protect, and the evidence needed. Use the adopted policy and the applicable handbook edition to set the expected result.

## Before requesting approval

Install or refresh the playbook hook once in each checkout:

```sh
bash scripts/install_playbook_hook.sh
```

The hook uses the staged rule catalogs and staged policy and handbook files before a commit is created, then runs the existing playbook checks. Fix or complete the evidence for a failed or blocked check and stage the update before retrying. To preview the document portion, run `python3 scripts/check_dcg_document_suite.py --staged`.


Commit the proposed document changes on a local branch. Run the check from the repository root, using the reviewed base commit for the change. For a branch based on the locally available `origin/main`, use:

```sh
python3 scripts/check_dcg_document_suite.py --against origin/main
```

The command reads committed versions from Git. It compares changed documents with the base and shows each result before and after the change. Uncommitted edits do not enter that comparison. A change to a policy file or a file named as a handbook outside the catalog needs a new or updated mapping and review. A replacement under a new name also needs that mapping. Keep the saved baseline and verify the provenance of any new file before adding it.

Attach the output to the request for approval. Fix a **Fail** or cite the authority for an intended change and have the reviewer check the updated expectation. For **Blocked**, name the missing record and who can provide it. An existing failure still appears when its document changes. Give any intentional revisions to test rules their own review so a document change cannot quietly weaken a check. The local command supplies a review result and exit code. Repository enforcement would require a separately configured check.

## Rehearse a clean draft before committing

```sh
python3 scripts/check_dcg_document_suite.py
python3 scripts/check_dcg_document_suite.py --replace 212=/tmp/proposed-policy-212.txt
```

Use the document IDs in the suite. Repeat `--replace` to test companion records together. Clean text, Markdown and text-based PDFs work. PDF checks use Poppler's `pdftotext`. Use a clean reading copy of a marked draft and verify deletions and additions against the source. Reading order, scanned PDFs and unresolved markup still need a person to check. A text match checks the stated requirement only.

## Check archive evidence

The full evidence commands report a missing saved document as blocked. Seven handbook PDFs are kept in the local archive. The public checkout runs all decision-table cases and verifies that only those known archive dependencies may be missing. Run the full evidence checks with the archive available to confirm the saved handbook evidence. A passing public test run cannot verify the editions in use.

The December 13 checkout audit ran the playbook from `origin/main` with only the suite, hook, guide and public-bundle changes applied. All 56 tests passed, including a commit rejection test with an unstaged catalog edit. The direct evidence replay in that checkout returned 672 passes and 24 blocked cases for the seven omitted handbook PDFs. With the private archive available locally, all 696 scenarios passed and the coverage review retained 22 partial paths. The 50 saved form links passed in both checkouts.

## Test what a proposed rule would do

Run the [scenario suite](dcg-policy-scenarios.json) to check decisions, required steps, deadlines, and exceptions. It includes Board closed sessions, attendance, volunteer screening, enrollment immunizations, classified professional leave, alternative learning, nonemergency purchasing, student complaints, education-record access, equity and bullying complaints, Board organization and open meetings, substitutes, attendance records, readmission, group gifts, financial trends, drone permission, injury reports, activities appeals, bus crashes, and elementary digital instruction.

Run `python3 scripts/check_dcg_policy_scenarios.py --coverage` to see what the suite tests and what evidence still needs confirmation. The latest replay covers **455 source paths and 670 scenarios**. The 455 include 22 paths with a tested requirement and a separate open question.

| Paths | Result |
| ---: | --- |
| 455 | At least one behavioral scenario, including 22 partial paths. |
| 50 | Companion PDF links. Run `python3 scripts/check_dcg_policy_scenarios.py --forms`. |
| 14 | No standalone procedure. The command explains the screening decision. |
| 0 | No scenario yet. Handbook edition questions remain among the partial paths. |

See the [evidence needed for each partial path](dcg-blocked-policy-path-review.md#evidence-needed-for-each-partial-path) for the records checked and the evidence needed next. The coverage command returns a pending result while partial or blocked paths remain. The staged check still flags a change to a source with an unresolved coverage question, even when some scenarios for that source can run.

```sh
python3 scripts/check_dcg_policy_scenarios.py
python3 scripts/check_dcg_policy_scenarios.py --candidate /tmp/dcg-proposed-rules.json
```

For a draft review, copy the affected topic's `current_rules` array into a separate JSON file under that topic ID. For example, use `{"activities-appeal": [...]}` with the full array in place of the ellipsis. Rewrite its conditions and outcomes to match the **clean proposed text**, citing the version and page in the dated review. Each table uses the first matching rule. Put specific exceptions before a general rule. An empty condition catches all remaining cases.

Keep the saved expected outcomes independent of the candidate. A different outcome **fails** the scenario. A situation the candidate leaves open is **blocked**. If a change intentionally alters a requirement, record what would change and ask the reviewer to confirm it before revising the expected outcome. Record the scenario results with the staged document checks when preparing a change for approval. The scenario runner uses rules a reviewer enters from the clean draft. The pre-commit hook replays them before running the wording checks for the policy and handbook paths mapped in the scenario suite.

For a mapped change, stage the document first. Run `git rev-parse ':path/to/staged-document'` with its repository path to get the staged blob ID. In `analysis/guides/dcg-policy-scenario-candidates.json`, add the topic ID with a `blob` field containing that ID and a `rules` field containing the full candidate rule array. Stage the JSON file too. Preview with `python3 scripts/check_dcg_policy_scenarios.py --staged`. A missing or stale table, failed case, or unanswered scenario stops the commit. Restaging edited document bytes requires a fresh review and blob ID.

After a rehearsal, record dated evidence that the adopted procedure was put into use.

## Run the full current catalog

```sh
python3 scripts/check_dcg_document_suite.py --full
```

This reads every entry in the saved official manual inventory and every handbook listed in the suite. It checks that the local policy record has an adopted label and an official revision link, that indexed PDF attachments are present, and that each cataloged handbook copy is present. It also runs all rule and procedure checks and names each document that still needs one. Rerun after refreshing the inventory or confirming a handbook edition.

The December 13 run located **461 adopted manual entries** and **eight handbook copies**. The rule and procedure suite returned **473 pass, one fail, and seven blocked**. The [manual requirements file](dcg-manual-requirements.json) adds source-backed tests for 438 of the 440 previously uncovered records. Policy 100 defines jurisdiction and has no standalone procedure. Regulation 607.04-R(1) needs a visual check of which class-size column applies and how each grade maps to its maximum.

The stored clause checks flag changes to wording that contains duties, prohibitions, roles, deadlines, or form fields. They are conservative text comparisons. A reworded rule can fail even when its meaning is preserved. A retained clause can pass even when new text conflicts with it. Check the full clean draft and its dependencies before approving a change.

The driver testing consent template still has a blank district field. Physical recovery leave intake and the employee, substitute, volunteer and custodial handbook editions remain blocked. The saved copies of those four handbooks now have text checks for specific duties. Those results apply to the cited copies while the governing editions are being verified.

Exit code `0` means the selected checks passed, `1` means one or more checks failed or need evidence, and `2` means the inputs could not be used. The suite reads source files and prints results. Git comparisons use temporary copies. Keep verified motions in the dated meeting review while tracking effective dates and rollout checks separately.
