"""Verify the graph from both case paths and check that it reflects new data."""
import importlib.util
from pathlib import Path
from unittest import TestCase, mock


PATH = Path(__file__).resolve().parents[1] / "scripts/build_dcg_map.py"
SPEC = importlib.util.spec_from_file_location("build_dcg_map", PATH)
graph = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(graph)


class DCGMapTest(TestCase):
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

    def test_preview_shows_the_board_and_its_decision(self):
        preview = graph.outputs(graph.build_case())["preview.dot"]
        self.assertIn('id="node-board", label="School Board"', preview)
        self.assertIn('"board" -> "approval" [label="decides"', preview)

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
