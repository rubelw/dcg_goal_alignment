"""Verify the graph from both case paths and check that it reflects new data."""
import importlib.util
from pathlib import Path
from unittest import TestCase, mock


PATH = Path(__file__).resolve().parents[1] / "scripts/build_dcg_map.py"
SPEC = importlib.util.spec_from_file_location("build_dcg_map", PATH)
graph = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(graph)


class DCGMapTest(TestCase):
    def test_december_graph_distinguishes_votes_publication_and_proposed_review(self):
        case = graph.build_case()
        meeting = case.nodes["december"]
        policies = case.nodes["december-policy-actions"]
        self.assertEqual(meeting["label"], "December 14 · Regular Board meeting")
        self.assertIn("MID=34087&Tab=Minutes", meeting["url"])
        self.assertTrue(meeting["record"].endswith("#december-16-reconciliation"))
        self.assertIn("high school site-plan application", meeting["detail"])
        self.assertIn("Section 504 handbook", meeting["detail"])
        self.assertIn("seven December revisions", policies["detail"])
        self.assertIn("Exhibit 102-E(6) still shows April 27, 2026", policies["detail"])
        self.assertIn("approval of first readings", policies["detail"])
        self.assertEqual(case.nodes["january"]["status"], "Proposed")
        self.assertTrue(case.nodes["january"]["record"].endswith("2027-01-25-superintendent-review-handout.md"))
        self.assertEqual(case.nodes["practice-dec"]["lane"], "practice")

    def test_december_policy_graph_refreshes_when_the_dated_record_changes(self):
        read = graph.read
        saved = read(graph.DEC_REVIEW)
        new_review = saved.replace("Simbli now displays seven December revisions.",
                                   "Fictional replay. Simbli displays eight December revisions.")
        self.assertNotEqual(saved, new_review)
        with mock.patch.object(graph, "read", side_effect=lambda path: new_review if path == graph.DEC_REVIEW else read(path)):
            case = graph.build_case()
        self.assertIn("Fictional replay. Simbli displays eight December revisions.",
                      case.nodes["december-policy-actions"]["detail"])
        self.assertEqual(case.nodes["january"]["status"], "Proposed")

    def test_workflow_register_drives_overview_and_case_routes(self):
        case = graph.build_case()
        files = graph.outputs(case)
        for step in range(1, 9):
            id = f"WF-{step:02}"
            self.assertIn(f'id="node-{id}"', files["workflow.dot"])
            self.assertIn(f'id="node-{id}"', files["case.dot"])
            self.assertIn("annual-cycle/workflow-register.md#", case.nodes[id]["url"])
        links = {(edge["start"], edge["end"]) for edge in case.edges}
        for route in (
            ("MC-R-01", "WF-03", "WF-04", "WF-05", "WF-07"),
            ("WF-05", "WF-02", "WF-03"),
            ("WF-05", "WF-06", "WF-08", "WF-07"),
            ("WF-08", "MC-R-01-C", "WF-02"),
            ("WF-07", "MC-R-01-A"),
            ("WF-03", "approval", "SU-03"),
            ("WF-05", "finance-score", "W04", "february"),
            ("WF-07", "W04", "january", "winter-secretary-handoff", "W04"),
        ):
            for connection in zip(route, route[1:]):
                self.assertIn(connection, links)
        self.assertIn("Closed Feb. 14", case.nodes["MC-R-01-A"]["detail"])
        self.assertIn("Oct. 16, 2028", case.nodes["MC-R-01-C"]["detail"])
        self.assertIn("Open.", case.nodes["MC-R-01-C"]["detail"])
        self.assertEqual(case.nodes["MC-R-01"]["status"], "Fictional")
        self.assertEqual(case.nodes["SU-03"]["status"], "Approved")

    def test_reading_and_finance_handoff_arrows_link_to_work_records(self):
        case = graph.build_case()
        for start, end, suffix in (
            ("board", "superintendent", "01-goal-card.md"),
            ("superintendent", "elementary", "02-work-and-support.md"),
            ("elementary", "teachers", "02-work-and-support.md"),
            ("teachers", "elementary", "solo-small-district-cycle.md#one-scorecard--mc-r-01"),
            ("elementary", "superintendent", "03-progress-report.md"),
            ("superintendent", "board", "dcg-finance-scorecard.md"),
            ("secretary", "superintendent", "solo-small-district-cycle.md#one-decision-and-follow-up-record--mc-r-01"),
            ("finance", "superintendent", "open-follow-ups.md#w04"),
            ("W04", "january", "2027-01-25.md"),
            ("W04", "february", "2027-02-22.md"),
            ("winter-secretary-handoff", "W04", "open-follow-ups.md#record-the-boards-response"),
        ):
            urls = [resource["url"] for edge in case.edges
                    if (edge["start"], edge["end"]) == (start, end)
                    for resource in edge.get("resources", ())]
            self.assertTrue(any(url.endswith(suffix) for url in urls), (start, end, suffix))

    def test_tracks_public_goals_and_fictional_handoffs(self):
        case = graph.build_case()
        for id in ("SU-01", "SU-02", "SU-03"):
            self.assertEqual(case.nodes[id]["status"], "Approved")
        for number in range(1, 12):
            self.assertEqual(case.nodes[f"W{number:02}"]["lane"], "public")
        for number in range(12, 80):
            self.assertEqual(case.nodes[f"practice-W{number}"]["lane"], "practice")
        self.assertEqual(case.nodes["practice-W79"]["status"], "Fictional · Open")
        self.assertIn(dict(start="practice-W78", end="practice-W79", label="leads to next check"), case.edges)

    def test_people_and_partners_traces_goals_and_group_results(self):
        case = graph.build_case()
        roles = {id for id, node in case.nodes.items() if node["lane"] == "roles"}
        view = graph.dot(case, roles)
        self.assertIn('"board" -> "superintendent" [label="sets goals and checks progress"', view)
        self.assertIn('"superintendent" -> "board" [label="reports district results and next steps to"', view)
        for principal in ("elementary", "middle", "high"):
            self.assertIn(f'"superintendent" -> "{principal}" [label="assigns work and support"', view)
            self.assertIn(f'"{principal}" -> "teachers" [label="sets school goals and supports"', view)
            self.assertIn(f'"teachers" -> "{principal}" [label="shares group classroom results with"', view)
            self.assertIn(f'"{principal}" -> "superintendent" [label="shares group school results with"', view)
        self.assertIn('"high" -> "solo" [label="sets school goals and arranges scoring support for"', view)
        self.assertIn('"solo" -> "high" [label="shares group classroom results with"', view)

    def test_data_lead_receives_counts_and_hands_off_checked_evidence(self):
        case = graph.build_case()
        view = graph.dot(case, {id for id, node in case.nodes.items() if node["lane"] == "roles"})
        for provider in ("elementary", "middle", "high", "services"):
            self.assertIn(f'"{provider}" -> "data"', view)
        for recipient in ("administrator", "teaching", "superintendent"):
            self.assertIn(f'"data" -> "{recipient}"', view)
        links = {(edge["start"], edge["end"]) for edge in case.edges}
        self.assertIn(("data", "WF-02"), links)
        self.assertIn(("data", "WF-05"), links)
        self.assertNotIn(("data", "board"), links)

    def test_people_and_partners_roles_have_inputs_and_outputs(self):
        case = graph.build_case()
        roles = {id for id, node in case.nodes.items() if node["lane"] == "roles"}
        links = {(edge["start"], edge["end"]) for edge in case.edges
                 if {edge["start"], edge["end"]} <= roles}
        self.assertEqual({start for start, _ in links}, roles)
        self.assertEqual({end for _, end in links}, roles)
        for route in (
            ("finance", "superintendent", "board", "secretary", "superintendent"),
            ("technology", "teaching", "high", "teachers", "evaluator"),
            ("career", "high", "superintendent"),
            ("counseling", "high", "superintendent"),
            ("county", "operations", "superintendent"),
        ):
            for edge in zip(route, route[1:]):
                self.assertIn(edge, links)

    def test_preview_shows_the_board_and_its_decision(self):
        preview = graph.outputs(graph.build_case())["preview.dot"]
        self.assertIn('id="node-board", label="School Board"', preview)
        self.assertIn('"board" -> "approval" [label="decides"', preview)

    def test_june_reading_decision_links_to_the_open_access_follow_up(self):
        case = graph.build_case()
        follow_up = case.nodes["A-ACCESS"]
        self.assertIn(dict(start="reading-june", end="A-ACCESS", label="requests a follow-up"), case.edges)
        self.assertEqual(follow_up["label"], "Check who can get reading help")
        self.assertTrue(follow_up["url"].endswith("worked-year.md#open-and-closed-actions"))
        self.assertIn("Director of Teaching and Learning sends the report to the superintendent by September 15, 2028.",
                      follow_up["detail"])
        self.assertIn("Next Board meeting date: open.", follow_up["detail"])

    def test_review_routes_lead_to_evidence_and_follow_up(self):
        case = graph.build_case()
        links = {(edge["start"], edge["end"]): edge["label"] for edge in case.edges}
        for area, follow_up in zip("ABCDE", ("W07", "W08", "W09", "W10", "W11"), strict=True):
            self.assertIn((f"roadmap-{area}", follow_up), links)
        self.assertEqual(links["W04", "january"], "proposed review if ready")
        self.assertEqual(links["W04", "february"], "proposed review if not ready in January")
        for route in (
            ("finance-score", "W04", "february"),
            ("reading-miss", "reading-march", "reading-june", "A-ACCESS", "superintendent"),
            ("review-2036-november-24-2036", "handoff-2036", "practice-W79"),
            ("evaluator", "teachers"),
        ):
            for connection in zip(route, route[1:]):
                self.assertIn(connection, links)

    def test_people_and_partners_shows_siac_input_and_report_back(self):
        case = graph.build_case()
        roles = {id for id, node in case.nodes.items() if node["lane"] == "roles"}
        view = graph.dot(case, roles)
        self.assertIn(
            '"siac" -> "board" [label="shares needs and goal recommendations with"',
            view,
        )
        for group in ("students", "families", "school-staff", "community"):
            self.assertIn(f'"{group}" -> "siac" [label="shares needs and ideas with"', view)
            self.assertIn(f'"siac" -> "{group}" [label="shares the response and next steps with"', view)
        self.assertIn('"board" -> "siac-liaison" [label="records its decision for follow-up by"', view)
        self.assertIn('"siac-liaison" -> "siac" [label="reports the decision and open items back to"', view)

    def test_rebuilds_after_a_fictional_close_and_carry_forward(self):
        original = graph.read(graph.FINANCE)
        updated = original.replace(
            "| W79 | Winter forecast | January 23, 2037 · proposed | January 26, 2037 · proposed | Open |",
            "| W79 | Winter forecast | January 23, 2037 · proposed | January 26, 2037 · proposed | Closed |",
            1,
        )
        before, marker, after = updated.partition("\n### Final practice owner-page excerpt")
        self.assertTrue(marker)
        updated = before.rstrip() + (
            "\n| W80 | Next finance check | March 20, 2037 | March 23, 2037 | Open | Review follow-through |\n"
        ) + marker + after
        read = graph.read
        with mock.patch.object(graph, "read", side_effect=lambda path: updated if path == graph.FINANCE else read(path)):
            case = graph.build_case()
        self.assertEqual(case.nodes["practice-W79"]["status"], "Fictional · Closed")
        self.assertEqual(case.nodes["practice-W80"]["status"], "Fictional · Open")
        self.assertIn(dict(start="practice-W79", end="practice-W80", label="leads to next check"), case.edges)
        self.assertIn("practice-W80", graph.outputs(case)["case.dot"])
