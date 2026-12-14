from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_dcg_governance_evidence import evaluate, saved_reference, validate_check_ids


class GovernanceEvidenceTests(unittest.TestCase):
    def test_evidence_states_and_missing_citations(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "source.md").write_text("Saved fixture")
            states = {
                ("met",): "PASS",
                ("met", "missing"): "PARTIAL",
                ("met", "contradicted"): "FAIL",
                ("missing",): "UNVERIFIED",
                ("not_applicable",): "NOT APPLICABLE",
                ("met", "review_required"): "REVIEW REQUIRED",
            }
            for facts, expected in states.items():
                with self.subTest(facts=facts):
                    check = {
                        "authority": ["source.md"],
                        "criteria": [
                            {"evidence_state": fact, "citations": ["source.md"]}
                            for fact in facts
                        ],
                    }
                    self.assertEqual(evaluate(check, root), expected)
            check["criteria"] = [{"evidence_state": "contradicted", "citations": ["missing.md"]}]
            self.assertEqual(evaluate(check, root), "UNVERIFIED")

    def test_re_review_moves_from_open_to_satisfied(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "policy.md").write_text("Practice policy")
            criterion = {"evidence_state": "missing"}
            check = {"authority": ["policy.md"], "criteria": [criterion]}
            self.assertEqual(evaluate(check, root), "UNVERIFIED")
            (root / "minutes.md").write_text("Practice decision record")
            criterion.update(evidence_state="met", citations=["minutes.md"])
            self.assertEqual(evaluate(check, root), "PASS")


    def test_requires_governing_authority(self):
        for authority in (None, [], "", [""]):
            with self.subTest(authority=authority):
                with self.assertRaisesRegex(ValueError, "governing authority"):
                    evaluate({"authority": authority, "criteria": [{"evidence_state": "met"}]})

    def test_citations_stay_in_repository_and_resolve_markdown_anchors(self):
        with TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "repo"
            root.mkdir()
            outside = parent / "outside.md"
            outside.write_text("# Outside")
            (root / "escape.md").symlink_to(outside)
            (root / "source.md").write_text(
                '## Current rule\n\nAnnual review\n-------------\n\n'
                '<a id="review-date"></a>\n~~~md\n## Example only\n~~~\n'
            )
            for ref in ("source.md#current-rule", "source.md#annual-review", "source.md#review-date"):
                with self.subTest(ref=ref):
                    self.assertTrue(saved_reference(root, ref))
            for ref in (
                "source.md#missing", "source.md#example-only", "../outside.md",
                "%2E%2E/outside.md", str(outside), "escape.md",
            ):
                with self.subTest(ref=ref):
                    self.assertFalse(saved_reference(root, ref))
                    check = {
                        "authority": ["source.md#current-rule"],
                        "criteria": [{"evidence_state": "met", "citations": [ref]}],
                    }
                    self.assertEqual(evaluate(check, root), "UNVERIFIED")
                    check["authority"] = [ref]
                    check["criteria"][0]["citations"] = ["source.md#current-rule"]
                    self.assertEqual(evaluate(check, root), "UNVERIFIED")

    def test_duplicate_evidence_ids_are_invalid(self):
        with self.assertRaisesRegex(ValueError, "unique check IDs"):
            validate_check_ids([{"id": "same"}, {"id": "same"}])
