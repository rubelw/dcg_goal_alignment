import json
import unittest

from scripts.check_dcg_policy_scenarios import ROOT, SUITE, check_form_route, companion_sources, coverage_gaps, covered_sources, current_sources, replay


class PolicyScenarioTests(unittest.TestCase):
    def setUp(self):
        self.suite = json.loads(SUITE.read_text())

    def rules(self, topic):
        return self.suite["topics"][topic]["current_rules"]

    def statuses(self, candidates=None):
        return {case: status for _, case, status, _ in replay(self.suite, candidates, staged=True)}

    def test_saved_rules_cover_each_case(self):
        statuses = self.statuses()
        self.assertEqual(len(statuses), sum(len(topic["scenarios"]) for topic in self.suite["topics"].values()))
        self.assertEqual(set(statuses.values()), {"PASS"})

    def test_source_check_reports_only_known_archive_dependencies_as_missing(self):
        catalog = json.loads((ROOT / "analysis/guides/dcg-document-checks.json").read_text())
        archive_ids = {
            "transportation-handbook", "activities-handbook", "alternative-learning-handbook",
            "employee-handbook", "substitute-handbook", "volunteer-handbook", "custodial-handbook",
        }
        missing_archive_sources = {
            catalog["documents"][key]["path"] for key in archive_ids
            if not (ROOT / catalog["documents"][key]["path"]).is_file()
        }
        blocked = {
            case: detail for _, case, status, detail in replay(self.suite) if status != "PASS"
        }
        expected = {
            case["id"]: f"Saved source missing: {source}"
            for topic in self.suite["topics"].values()
            if (source := topic["source"].split("#", 1)[0]) in missing_archive_sources
            for case in topic["scenarios"]
        }
        self.assertEqual(blocked, expected)

    def test_proposed_crash_rule_cannot_skip_dispatch(self):
        rules = self.rules("bus-crash")
        rules[0]["outcome"]["driver_steps"].remove("call dispatch or school")
        self.assertEqual(self.statuses({"bus-crash": rules}), {
            "driver-responds-and-dispatch-handoff": "FAIL",
        })

    def test_proposed_appeal_rule_cannot_lengthen_deadline(self):
        rules = self.rules("activities-appeal")
        rules[1]["outcome"]["deadline_business_days"] = 5
        self.assertEqual(self.statuses({"activities-appeal": rules}), {
            "family-appeals-initial-ineligibility": "PASS",
            "family-appeals-principal-decision": "FAIL",
        })

    def test_proposed_device_rule_cannot_remove_section_504_exception(self):
        rules = [rule for rule in self.rules("digital-instruction")
                 if rule["when"] != {"exception": "Section 504"}]
        statuses = self.statuses({"digital-instruction": rules})
        self.assertEqual([case for case, status in statuses.items() if status != "PASS"],
                         ["section-504-required-device"])
        self.assertEqual(statuses["section-504-required-device"], "FAIL")

    def test_missing_emergency_rule_is_blocked(self):
        self.assertEqual(self.statuses({"injury-report": self.rules("injury-report")[1:]}), {
            "serious-injury-needs-emergency-response": "BLOCKED",
            "nonemergency-injury-still-needs-report": "PASS",
        })

    def test_grievance_draft_cannot_keep_conflicted_coordinator(self):
        rules = self.rules("equity-grievance")
        rules[1]["outcome"] = {"recipient": "Associate Superintendent"}
        statuses = self.statuses({"equity-grievance": rules})
        self.assertEqual([case for case, status in statuses.items() if status != "PASS"],
                         ["coordinator-has-conflict"])
        self.assertEqual(statuses["coordinator-has-conflict"], "FAIL")

    def test_coverage_accounts_for_every_cataloged_path(self):
        from scripts.check_dcg_policy_scenarios import ROOT

        uncovered = list(coverage_gaps(self.suite))
        observed = {source for source, _, _ in uncovered}
        self.assertEqual(len(observed), len(uncovered))
        mapped = covered_sources(self.suite)
        partial = mapped & self.suite["coverage_notes"].keys()
        self.assertEqual(observed, (current_sources(ROOT) - mapped - companion_sources(ROOT).keys()) | partial)
        self.assertTrue(all(detail for _, _, detail in uncovered))

    def test_rental_request_cannot_bypass_board_for_for_profit_group(self):
        rules = self.rules("facility-rental-approval")
        rules[0]["outcome"]["apply_to"] = "Building principal"
        self.assertEqual(self.statuses({"facility-rental-approval": rules}), {
            "for-profit-requests-rental": "FAIL",
        })

    def test_bus_route_cannot_treat_exactly_two_miles_as_over_two(self):
        rules = self.rules("district-bus-eligibility")
        rules[0]["when"]["distance_tenths_of_mile"] = {"gt": 19}
        statuses = self.statuses({"district-bus-eligibility": rules})
        self.assertEqual(statuses["assigned-school-more-than-two-miles"], "PASS")
        self.assertEqual(statuses["assigned-school-exactly-two-miles"], "FAIL")

    def test_coverage_flags_fee_waiver_template_gap(self):
        from scripts.check_dcg_policy_scenarios import ROOT

        gaps = {path: (kind, detail) for path, kind, detail in coverage_gaps(self.suite, ROOT)}
        kind, detail = gaps["policies/verified/manual-2026-12-04/503-03-r-1.md"]
        self.assertEqual(kind, "partial scenario coverage")
        self.assertIn("template placeholder", detail)

    def test_library_record_response_cannot_switch_to_calendar_days(self):
        rules = self.rules("library-record-response-window")
        outcome = rules[0]["outcome"]
        outcome["respond_within_calendar_days"] = outcome.pop("respond_within_business_days")
        self.assertEqual(self.statuses({"library-record-response-window": rules}), {
            "library-circulation-request-reaches-school": "FAIL",
            "requester-asks-for-copies-of-library-circulation-records": "PASS",
            "principal-receives-circulation-request-directly": "PASS",
            "library-intake-does-not-substitute-for-policy-approval": "PASS",
            "general-records-form-keeps-library-specific-intake": "PASS",
            "circulation-response-deadline-does-not-authorize-release": "PASS",
        })

    def test_equipment_disposal_cannot_skip_hearing_at_threshold(self):
        rules = self.rules("obsolete-equipment-disposal")
        rules[1]["outcome"]["public_hearing_before_final_decision"] = False
        statuses = self.statuses({"obsolete-equipment-disposal": rules})
        self.assertEqual(statuses["equipment-valued-below-threshold"], "PASS")
        self.assertEqual(statuses["equipment-valued-at-threshold"], "FAIL")

    def test_companion_record_opens_the_saved_form(self):
        from scripts.check_dcg_policy_scenarios import ROOT

        entry = "policies/verified/manual-2026-12-04/102-e-4.md"
        form = companion_sources(ROOT)[entry]
        self.assertTrue(form.endswith("pdf/102-e-4.pdf"))
        status, _ = check_form_route(entry, form, lambda path: (ROOT / path).read_bytes())
        self.assertEqual(status, "PASS")

    def test_companion_record_cannot_route_to_a_different_form(self):
        entry = "manual/102-e-4.md"
        form = "manual/pdf/102-e-4.pdf"
        records = {entry: b"[Saved form](pdf/102-e-5.pdf)", form: b"%PDF-"}
        status, _ = check_form_route(entry, form, records.__getitem__)
        self.assertEqual(status, "FAIL")

    def test_companion_record_with_missing_attachment_is_blocked(self):
        def read(path):
            if path == "manual/102-e-4.md":
                return b"[Saved form](pdf/102-e-4.pdf)"
            raise FileNotFoundError(path)

        self.assertEqual(check_form_route("manual/102-e-4.md", "manual/pdf/102-e-4.pdf", read)[0], "BLOCKED")
