"""Run the README workflow through separate CLI sessions."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "analysis/examples/socratic-reading-goal.md"
SESSIONS = [
    ["practice", "DEMO-READ-01", "Board", "By 2051, students read well enough to learn on their own.",
     "By June 2032, 90% of tested third graders meet the common reading standard.",
     "July 2027 family listening summary: some families asked for more practice during the school day.",
     "DEMO-SIAC-01, August 12, 2027: add in-school practice and report who can take part.",
     "Improve grade 3 reading across the district.",
     "Percent of tested third graders who meet the common reading standard.",
     "higher", "82", "2028-06-16", "Superintendent", "79", "2028-01-21"],
    ["District administrator", "missing", "Teaching and Learning director", "2027-09-03", "/save"],
    ["District administrator", "found", "75", "2027-05-21",
     "Practice spring reading report, 225 of 300 tested.", "2027-09-02",
     "DEMO-SIAC-01: add practice during the school day and report group participation.",
     "Add practice during the day or keep the current schedule. Added practice uses one existing support block.",
     "Approve the draft 82% goal and ask for aggregate participation and progress reports."],
    ["Board", "confirmed", "2027-09-17", "Fictional September minutes, item 4",
     "Move to approve the DEMO-READ-01 target of 82% by June 16, 2028, with midyear progress and participation reporting.",
     "7–0. Seats 1–7 voted yes.", "Approved the goal and reporting plan."],
    ["Superintendent", "Set the reporting dates and protect school-day reading support time.",
     "2027-10-15", "District support schedule and reporting calendar."],
    ["District administrator", "Teaching and Learning director",
     "Provide common reading tasks and a group participation report.",
     "2027-11-19", "Common tasks and district participation summary."],
    ["Principal", "Example elementary principal", "Provide short practice sessions during the school day.",
     "2027-12-10", "School schedule and group participation counts."],
    ["Superintendent", "2028-01-21", "comparable", "77", "Practice common reading check, 231 of 300 tested.",
     "Students who need more practice with word sounds.",
     "Move word-sound practice to the first support block and check after six weeks.",
     "Example elementary principal", "2028-03-03"],
    ["District administrator", "2028-06-16", "comparable", "83", "Practice year-end reading report, 249 of 300 tested.",
     "March 3 group check showed 237 of 300 meeting the common standard. The six-week check is complete.",
     "Students still working on word sounds need continued support.",
     "Keep in-school practice next year and compare access across schools."],
    ["Board", "confirmed", "2028-06-23", "Fictional June minutes, item 5",
     "Move to continue in-school reading practice and request a school-by-school aggregate access report in September.",
     "7–0. Seats 1–7 voted yes.", "Continued the plan and requested the September report."],
    ["Superintendent", "Compare fall reading support access across schools.", "Teaching and Learning director",
     "2028-09-15", "Aggregate participation by school and the number eligible.",
     "Committee liaison", "2028-08-18",
     "DEMO-SIAC-01 led to in-school practice. Access will be checked again."],
]


def run(record, answers=(), *flags):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts/goal_assistant.py"), str(record), *flags],
        input="\n".join(answers) + "\n", text=True, capture_output=True, check=True, cwd=ROOT,
    ).stdout


class GoalAssistantTest(unittest.TestCase):
    def test_full_cycle(self):
        with TemporaryDirectory() as temp:
            record = Path(temp) / "case.json"
            output = Path(temp) / "packet.md"
            for index, session in enumerate(SESSIONS):
                result = run(record, session)
                self.assertNotIn("Try again", result)
                if index == 1:
                    self.assertEqual(json.loads(record.read_text())["answers"]["start_status"], "missing")
                    run(record, (), "--export", str(output))
                    self.assertIn("Initially missing", output.read_text())
                    self.assertIn("Assigned to Teaching and Learning director by 2027-09-03", output.read_text())
            self.assertIn("Cycle complete", run(record))
            run(record, (), "--export", str(output))
            body = output.read_text()
            self.assertIn("77 against 79. Target missed", body)
            self.assertIn("83 against 82. Target met", body)
            self.assertEqual(body.count("Fictional recorded action"), 2)
            if "--write-demo" in sys.argv:
                DEMO.write_text(body)
            self.assertEqual(DEMO.read_text(), body)

    def test_classroom_handoff_resumes_and_returns_to_board(self):
        with TemporaryDirectory() as temp:
            record = Path(temp) / "case.json"
            output = Path(temp) / "packet.md"
            run(record, SESSIONS[0], "--classroom")
            for session in SESSIONS[1:7]:
                run(record, session)
            run(record, ["Teacher", "DEMO-READ-01-T", "DEMO-READ-01-S",
                         "Read unfamiliar words", "2027-09-17", "Grade 3 teacher", "/save"])
            for answers, status in [
                (None, "Pending starting check"),
                (["Teacher", "2027-09-18", "2027-09-22", "/save"], "Starting check overdue"),
                (["Teacher", "2027-09-22", "12 of 20 on the common word-reading task.", "/save"], "Ready to agree"),
                (["Teacher", "2027-09-24", "16 of the starting 20 by June 16",
                  "Principal protects small-group time.", "2027-11-05",
                  "One student left and one joined. Current class: 14 of 20. "
                  "Same students with comparable scores: 13 of 19. Keep the original target."],
                 "Class target agreed on"),
            ]:
                if answers:
                    self.assertNotIn("Try again", run(record, answers))
                run(record, (), "--export", str(output))
                self.assertIn(status, output.read_text())
            for session in SESSIONS[7:]:
                self.assertNotIn("Try again", run(record, session))
            run(record, (), "--export", str(output))
            body = output.read_text()
            self.assertIn("DEMO-READ-01 → DEMO-READ-01-S → DEMO-READ-01-T", body)
            self.assertIn("Same students with comparable scores: 13 of 19", body)
            self.assertIn("77 against 79. Target missed", body)
            self.assertIn("83 against 82. Target met", body)
            self.assertIn("8. Superintendent — Lead the midyear check.", body)
            self.assertEqual(body.count("Fictional recorded action"), 2)
            self.assertIn("Committee liaison by 2028-08-18", body)


    def test_missing_and_changed_evidence(self):
        with TemporaryDirectory() as temp:
            record = Path(temp) / "case.json"
            output = Path(temp) / "packet.md"
            for session in SESSIONS[:7]:
                run(record, session)
            run(record, [*SESSIONS[7][:2], "missing", "No comparable winter count.",
                         "Data lead", "2028-02-04", *SESSIONS[7][5:]])
            run(record, [*SESSIONS[8][:2], "changed", *SESSIONS[8][3:5],
                         "A new test was used.", "Teaching and Learning", "2028-06-22",
                         *SESSIONS[8][5:]])
            run(record, (), "--export", str(output))
            body = output.read_text()
            scorecard = body.split("## Progress scorecard", 1)[1].split("## Draft minutes record", 1)[0]
            self.assertEqual(scorecard.count("Cannot judge the target"), 2)
            self.assertIn("Midyear evidence to check: No comparable winter count.", body)
            self.assertIn("Year-end evidence to check: A new test was used.", body)
            self.assertNotIn("Target met", body)

    def test_live_proposal_skips_motion_and_vote(self):
        with TemporaryDirectory() as temp:
            record = Path(temp) / "live.json"
            output = Path(temp) / "packet.md"
            run(record, ["live", "LIVE-01", *SESSIONS[0][2:]])
            run(record, [*SESSIONS[1][:-1], "pending", *SESSIONS[2][6:]])
            result = run(record, ["Board", "deferred", "2027-09-17", "Return with evidence."])
            self.assertIn("The starting number is still missing", result)
            run(record, (), "--export", str(output))
            body = output.read_text()
            self.assertIn("Status: Deferred", body)
            self.assertNotIn("Recorded vote:", body)
            self.assertNotIn("Exact motion:", body)


if __name__ == "__main__":
    unittest.main(argv=[arg for arg in sys.argv if arg != "--write-demo"])
