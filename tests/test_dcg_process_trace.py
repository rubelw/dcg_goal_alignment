import json
import unittest

from scripts.check_dcg_process_trace import DEFAULT_TRACE, check_trace


class ProcessTraceTest(unittest.TestCase):
    def setUp(self):
        self.trace = json.loads(DEFAULT_TRACE.read_text(encoding="utf-8"))

    def results(self):
        return {check: (status, detail) for check, status, detail in check_trace(self.trace)}

    def test_saved_trace_preserves_missing_evidence(self):
        results = self.results()
        self.assertEqual(results["approved-academic-goal-before-report"][0], "PASS")
        self.assertEqual(results["project-approval-before-monthly-update"][0], "UNVERIFIED")
        self.assertIn("distribution to each recipient", results["academic-report-distribution-after-report"][1])

    def test_reversed_steps_fail(self):
        self.trace["checks"][0].update(start="academic-goal-report", end="academic-goal-vote")
        self.assertEqual(self.results()["approved-academic-goal-before-report"][0], "FAIL")

    def test_calendar_day_limit(self):
        self.trace["requirements"]["goal-to-report"]["calendar_days"] = 350
        self.assertEqual(self.results()["approved-academic-goal-before-report"][0], "FAIL")

    def test_events_in_different_rule_period_need_review(self):
        self.trace["requirements"]["goal-to-report"]["effective_from"] = "2025-01-01"
        self.assertEqual(self.results()["approved-academic-goal-before-report"][0], "REVIEW REQUIRED")


    def test_empty_trace_is_invalid(self):
        self.trace["checks"] = []
        with self.assertRaisesRegex(ValueError, "at least one check"):
            self.results()

    def test_duplicate_trace_ids_are_invalid(self):
        self.trace["checks"].append(self.trace["checks"][0].copy())
        with self.assertRaisesRegex(ValueError, "unique check IDs"):
            self.results()
