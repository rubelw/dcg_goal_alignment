import json
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import unittest
from unittest.mock import patch

from scripts.check_dcg_document_suite import MANUAL_INVENTORY, ROOT, SUITE, review_commits, run_catalog, run_suite


class DocumentSuiteTests(unittest.TestCase):
    def setUp(self):
        self.suite = json.loads(SUITE.read_text())
        self.suite["checks"] = [
            row for row in self.suite["checks"]
            if row["document"] == "212" or row["id"] == "volunteer-edition"
        ]

    def statuses(self, replacements):
        return {check: status for check, status, _ in run_suite(self.suite, replacements)}

    def test_candidate_handoff_change_isolated_from_other_checks(self):
        current = self.statuses({})
        self.assertEqual(current, {
            "closed-session-motion-and-vote": "PASS",
            "closed-session-final-action": "PASS",
            "volunteer-edition": "BLOCKED",
        })
        source = ROOT / self.suite["documents"]["212"]["path"]
        with TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.md"
            candidate.write_bytes(source.read_bytes())
            self.assertEqual(self.statuses({"212": candidate}), current)
            text = candidate.read_text()
            old = "Final action on all matters discussed in closed session shall be taken in open session."
            self.assertIn(old, text)
            candidate.write_text(text.replace(old, old.replace("open session", "closed session")))
            self.assertEqual(self.statuses({"212": candidate}), {
                **current, "closed-session-final-action": "FAIL",
            })
            self.assertEqual(self.statuses({}), current)
            self.assertEqual(self.statuses({"212": candidate.with_suffix(".missing")}), {
                "closed-session-motion-and-vote": "BLOCKED",
                "closed-session-final-action": "BLOCKED",
                "volunteer-edition": "BLOCKED",
            })

    def test_unknown_document_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown document IDs"):
            run_suite(self.suite, {"typo": Path("candidate.txt")})

    def test_committed_candidate_ignores_uncommitted_copy(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)

            def git(*args):
                subprocess.run(["git", "-C", directory, *args], check=True, capture_output=True)

            git("init", "-q")
            path = self.suite["documents"]["212"]["path"]
            policy = repo / path
            policy.parent.mkdir(parents=True)
            current = (ROOT / path).read_text()
            policy.write_text(current)
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "baseline")
            current_rule = "Final action on all matters discussed in closed session shall be taken in open session."
            policy.write_text(current.replace(current_rule, current_rule.replace("open session", "closed session")))
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "candidate")
            policy.write_text(current)
            with patch("scripts.check_dcg_document_suite.ROOT", repo), patch("builtins.print") as output:
                self.assertEqual(review_commits(self.suite, "HEAD~1", "HEAD"), 1)
                self.assertTrue(any("closed-session-final-action: PASS → FAIL" in call.args[0]
                                    for call in output.call_args_list))
                self.assertEqual(review_commits(self.suite, "HEAD", "HEAD"), 0)

    def test_pre_commit_uses_index_and_keeps_playbook_check(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)

            def git(*args, check=True):
                return subprocess.run(
                    ["git", "-C", directory, "-c", "user.name=Fixture",
                     "-c", "user.email=fixture@example.invalid", *args],
                    check=check, capture_output=True, text=True,
                )

            git("init", "-q")
            path = self.suite["documents"]["212"]["path"]
            policy = repo / path
            policy.parent.mkdir(parents=True)
            current = (ROOT / path).read_text()
            policy.write_text(current)
            for name in ("scripts/check_staged_playbook.sh", "scripts/install_playbook_hook.sh",
                         "scripts/check_dcg_document_suite.py", "analysis/guides/dcg-document-checks.json",
                         "analysis/guides/dcg-manual-requirements.json", "scripts/check_dcg_policy_scenarios.py",
                         "analysis/guides/dcg-policy-scenarios.json"):
                destination = repo / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, destination)
            (repo / "scripts/check_playbook.sh").write_text("echo fixture-playbook-ran\n")
            scenarios = json.loads((repo / "analysis/guides/dcg-policy-scenarios.json").read_text())
            digital = scenarios["topics"]["digital-instruction"]
            digital_path = digital["source"]
            staged_digital = repo / digital_path
            staged_digital.parent.mkdir(parents=True, exist_ok=True)
            staged_digital.write_bytes((ROOT / digital_path).read_bytes())
            uncovered = "policies/verified/unmapped-fixture.md"
            (repo / uncovered).write_text("# Synthetic policy for the coverage-gate test\n")
            catalog = repo / "analysis/guides/dcg-document-checks.json"
            documents = json.loads(catalog.read_text())
            documents["documents"]["unmapped-fixture"] = {"path": uncovered, "authority": uncovered}
            catalog.write_text(json.dumps(documents))
            git("add", ".")
            git("commit", "-qm", "baseline")
            subprocess.run(["bash", "scripts/install_playbook_hook.sh"], cwd=repo, check=True, capture_output=True)

            (repo / uncovered).write_text((repo / uncovered).read_text() + "\n")
            git("add", uncovered)
            missing = git("commit", "-qm", "unmapped scenario", check=False)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn(f"BLOCKED coverage/{uncovered}", missing.stdout + missing.stderr)
            git("restore", "--staged", uncovered)

            candidate_path = "analysis/guides/dcg-policy-scenario-candidates.json"
            candidate = repo / candidate_path

            def stage_closed_session():
                closed_blob = git("rev-parse", f":{path}").stdout.strip()
                candidate.write_text(json.dumps({"closed-session": {
                    "blob": closed_blob, "rules": scenarios["topics"]["closed-session"]["current_rules"],
                }}))
                git("add", candidate_path)

            old = "Final action on all matters discussed in closed session shall be taken in open session."
            invalid = current.replace(old, old.replace("open session", "closed session"))
            policy.write_text(invalid)
            git("add", path)
            stage_closed_session()
            policy.write_text(current)
            catalog.write_text("{}")
            denied = git("commit", "-qm", "bad candidate", check=False)
            catalog.write_text(json.dumps(documents))
            self.assertNotEqual(denied.returncode, 0)
            self.assertIn("closed-session-final-action: PASS → FAIL", denied.stdout + denied.stderr)
            self.assertEqual(git("log", "-1", "--format=%s").stdout.strip(), "baseline")

            policy.write_text(current + "\n")
            git("add", path)
            stage_closed_session()
            policy.write_text(invalid)
            allowed = git("commit", "-qm", "safe edit")
            self.assertIn("fixture-playbook-ran", allowed.stdout + allowed.stderr)
            self.assertEqual(git("show", f"HEAD:{path}").stdout, current + "\n")

            staged_digital.write_bytes(staged_digital.read_bytes() + b"\n")
            git("add", digital_path)
            blob = git("rev-parse", f":{digital_path}").stdout.strip()
            candidate_path = "analysis/guides/dcg-policy-scenario-candidates.json"
            candidate = repo / candidate_path

            def stage_candidate(blob_id, rules):
                candidate.write_text(json.dumps({"digital-instruction": {"blob": blob_id, "rules": rules}}))
                git("add", candidate_path)

            good_rules = digital["current_rules"]
            bad_rules = [rule for rule in good_rules if rule["when"] != {"exception": "Section 504"}]
            stage_candidate(blob, bad_rules)
            candidate.write_text(json.dumps({"digital-instruction": {"blob": blob, "rules": good_rules}}))
            rejected = git("commit", "-qm", "failing scenario", check=False)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("FAIL digital-instruction/section-504-required-device", rejected.stdout + rejected.stderr)
            self.assertEqual(git("log", "-1", "--format=%s").stdout.strip(), "safe edit")

            stage_candidate("stale-blob", good_rules)
            stale = git("commit", "-qm", "stale review", check=False)
            self.assertNotEqual(stale.returncode, 0)
            self.assertIn("BLOCKED digital-instruction/staged-review", stale.stdout + stale.stderr)

            stage_candidate(blob, good_rules)
            accepted = git("commit", "-qm", "passing scenario")
            self.assertIn("PASS digital-instruction/section-504-required-device", accepted.stdout + accepted.stderr)
            self.assertIn("fixture-playbook-ran", accepted.stdout + accepted.stderr)

    def test_catalog_reports_missing_source_and_missing_procedure_separately(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            inventory = root / MANUAL_INVENTORY
            inventory.parent.mkdir(parents=True)
            inventory.write_text(
                "| [100 · Test](https://example.invalid) | [Verified text](100.md) |\n"
                "| [101 · Test](https://example.invalid) | [Verified text](101.md) |\n"
            )
            (inventory.parent / "100.md").write_text(
                "# Policy 100\nhttps://simbli.eboardsolutions.com/Policy/example\n**Status: ADOPTED**\n"
            )
            results = run_catalog(self.suite, root=root)
            self.assertIn(("manual", "100", "PASS"), [row[:3] for row in results])
            self.assertIn(("manual", "101", "BLOCKED"), [row[:3] for row in results])
            self.assertIn(("coverage", "100", "BLOCKED"), [row[:3] for row in results])

    def test_frozen_requirement_detects_duty_change(self):
        from scripts.check_dcg_document_suite import load_suite

        suite = load_suite(include_requirements=True)
        check = next(row for row in suite["checks"] if len(row.get("clauses", [])) > 1 and
                     suite["documents"][row["document"]]["path"].endswith(".md"))
        suite["checks"] = [check]
        with TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.txt"
            candidate.write_text(" ".join(check["clauses"]))
            replacement = {check["document"]: candidate}
            self.assertEqual(run_suite(suite, replacement)[0][1], "PASS")
            candidate.write_text(" ".join(check["clauses"][1:]))
            self.assertEqual(run_suite(suite, replacement)[0][1], "FAIL")
