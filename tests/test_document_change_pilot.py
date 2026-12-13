import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts/check_document_change_pilot.py"
FIXTURE = ROOT / "tests/fixtures/document-change-pilot.json"


class DocumentChangePilotTest(unittest.TestCase):
    def run_fixture(self, path):
        return subprocess.run(
            [sys.executable, str(CHECKER), str(path)],
            capture_output=True, text=True, check=False,
        )

    def test_detects_stale_version_conflict_and_noncomparable_trend(self):
        original = FIXTURE.read_bytes()
        first = self.run_fixture(FIXTURE)
        second = self.run_fixture(FIXTURE)
        self.assertEqual(first.returncode, 1)
        self.assertEqual(second.returncode, first.returncode)
        self.assertEqual(second.stdout, first.stdout)
        self.assertEqual(FIXTURE.read_bytes(), original)
        for finding in (
            "PASS employee-leave/injury-report-continues",
            "BLOCKED employee-leave/leave-intake",
            "FAIL section-504/draft-version",
            "FAIL section-504/family-intake",
            "BLOCKED school-improvement/reading-trend",
            "70.0%",
            "80.0%",
            "Different group",
        ):
            self.assertIn(finding, first.stdout)

    def test_corrected_copy_passes_and_later_edit_invalidates_review(self):
        manifest = json.loads(FIXTURE.read_bytes())
        leave, policy, plan = manifest["cases"]
        leave["handoffs"][1]["recorded"] = leave["handoffs"][1]["expected"]
        policy["handoffs"][0]["recorded"] = policy["handoffs"][0]["expected"]
        candidate = policy["candidate"]
        candidate["reviewed_sha256"] = hashlib.sha256(candidate["text"].encode()).hexdigest()
        plan["trend"]["latest"]["group"] = plan["trend"]["baseline"]["group"]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fictional.json"
            path.write_text(json.dumps(manifest))
            result = self.run_fixture(path)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("7 pass · 0 fail · 0 blocked", result.stdout)

            candidate["text"] += " Route after-hours requests to the next school day."
            path.write_text(json.dumps(manifest))
            after_edit = path.read_bytes()
            result = self.run_fixture(path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("FAIL section-504/draft-version", result.stdout)
            self.assertIn("PASS section-504/family-intake", result.stdout)
            self.assertEqual(path.read_bytes(), after_edit)
