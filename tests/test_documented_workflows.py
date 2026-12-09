"""Check that the worked records agree at each handoff."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
AGENDA = ROOT / "dcg-current/upcoming-agendas"
DECEMBER = AGENDA / "2026-december"
JULY = AGENDA.parent / "agenda-history/2026-july"
READING = ROOT / "analysis/guides/2027-28-start"


def section(path, heading):
    """Return a heading's content through the next heading at its level or above."""
    text = path.read_text()
    start = re.search(rf"(?m)^(#+) {re.escape(heading)}[^\n]*\n", text)
    if start is None:
        raise AssertionError(f"{path.name}: missing heading {heading!r}")
    body = text[start.end():]
    return re.split(rf"(?m)^#{{1,{len(start[1])}}} ", body, maxsplit=1)[0]


def row(path, key):
    prefix = f"| {key} |"
    rows = [line for line in path.read_text().splitlines() if line.startswith(prefix)]
    if len(rows) != 1:
        raise AssertionError(f"{path.name}: expected one row for {key}, got {len(rows)}")
    return [cell.strip() for cell in rows[0].strip("|").split("|")]


class DocumentedWorkflowTests(unittest.TestCase):
    def assert_mentions(self, record, *terms):
        for term in terms:
            self.assertIn(term.casefold(), record.casefold())

    def test_december_missing_packet_carries_finance_evidence_forward(self):
        tracker = section(ROOT / "dcg-current/open-follow-ups.md", "W04")
        owners = section(ROOT / "dcg-current/follow-ups/by-owner.md", "Business Office lead")
        checklist = section(DECEMBER / "workshop-checklist.md", "W04 · Check when")
        rehearsal = section(DECEMBER / "solo-workshop-walkthrough.md",
                            "What carries forward if the December packet is missing")
        scorecard = section(ROOT / "analysis/research/dcg-december-2026-proposed-workshop-packet.md",
                            "[SU-03]")
        self.assert_mentions(tracker, "SU-03", "**Owner:** Business Office lead",
                             "**Closed on and evidence:** Open.", "2027-02-19 (proposed)")
        self.assert_mentions(owners, "[W04]", "Closeout: Open", "February 19, 2027 (proposed)")
        for record in (tracker, owners, checklist, rehearsal, scorecard):
            self.assert_mentions(record, "January 25", "February 22", "proposed")
        for record in (tracker, rehearsal, scorecard):
            self.assert_mentions(record, "18,205.14", "FY26")
        self.assert_mentions(rehearsal, "Business Office", "through the superintendent", "W04")

    def test_board_to_classroom_miss_preserves_district_target(self):
        packet = READING / "board-packet-forms.md"
        scorecard = row(packet, "DEMO-READ-01 · Third-grade reading · **Focus this year**")
        tracker = row(ROOT / "analysis/examples/board-calendar/annual-cycle-tracker.md", "DEMO-READ-01")
        agenda = section(packet, "Agenda item cover")
        reading = section(READING / "solo-reading-practice.md", "Answer key")
        for record in (" ".join(scorecard), " ".join(tracker)):
            self.assert_mentions(record, "231 of 300", "237 of 300", "March 3, 2028", "superintendent")
            self.assertNotIn("14 of 20", record)
        self.assert_mentions(" ".join(scorecard), "246 of 300", "June 16, 2028", "word practice earlier")
        self.assert_mentions(agenda, "DEMO-READ-01", "March 3, 2028", "No vote is requested",
                             "new-member-handoff--fictional-reading")
        self.assert_mentions(reading, "DEMO-READ-01 → SCHOOL-READ-01 → CLASS-READ-01",
                             "74 of 90 against 75", "14 of 20 against 15", "word practice earlier",
                             "principal", "June targets stay in place")

    def test_november_2036_closes_w78_and_passes_w79_to_business_office(self):
        finance = JULY / "fictional-finance-handoffs-2032-36.md"
        cycle = JULY / "fictional-objectives-through-2036.md"
        self.assertEqual(row(finance, "W78")[3:5], ["November 24, 2036", "Closed"])
        self.assertEqual(row(finance, "W79")[2:5],
                         ["January 23, 2037 · proposed", "January 26, 2037 · proposed", "Open"])
        final = section(cycle, "Final owner handoff · November 24, 2036")
        self.assert_mentions(final, "Business Office", "W79", "9.2%", "January 23 → January 26, 2037",
                             "177 of 200 against 178", "Two of 22 eligible results are missing")
        annual = row(cycle, "2036")
        self.assert_mentions(annual[1], "178 → 177 of 200 · Missed")
        citation = re.search(r"\[W78\]\(([^#]+)#([^)]+)\)", annual[-1])
        self.assertIsNotNone(citation)
        target, anchor = citation.groups()
        self.assertEqual(JULY / target, finance)
        self.assertEqual(anchor, "w78--november--close-service-gaps-and-update-forecast")
        self.assert_mentions(section(finance, "W78 · November · close service gaps and update forecast"),
                             "W78 · November 24, 2036", "9.2% solvency", "no budget amendment")


if __name__ == "__main__":
    unittest.main()
