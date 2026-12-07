import unittest

from scripts.update_follow_up_views import render_owner_view


class FollowUpViewsTest(unittest.TestCase):
    def test_only_open_confirmed_deadlines_become_past_due(self):
        def row(number, due, waiting="None.", closeout="Open."):
            return f"""## W{number}
- **Owner:** Principal · Secretary
- **Role tasks:**
  - Principal: Bring the results.
  - Secretary: Link the minutes.
- **Waiting for:** {waiting}
- **Staff due:** {due}. **Proposed Board review:** January 25 if ready. Otherwise, February 22.
- **Status:** Recorded. **Closed on and evidence:** {closeout}
"""

        view = render_owner_view(
            "**Status checked as of:** 2027-01-25\n\n"
            + row("01", "2027-01-22 (proposed)", "Dated results.")
            + row("02", "2027-01-22")
            + row("03", "2027-01-22", closeout="2027-01-24 · [Results](https://example.org/results).")
            + row("04", "2027-01-25")
        )
        principal, secretary = view.split("## Secretary")
        self.assertIn("Bring the results.", principal)
        self.assertNotIn("Link the minutes.", principal)
        self.assertIn("Link the minutes.", secretary)
        self.assertIn("[W04]", principal.split("### Do next")[1].split("### Waiting")[0])
        waiting = principal.split("### Waiting")[1].split("### Past due")[0]
        self.assertIn("(proposed) · Date needs review", waiting)
        self.assertIn("[W01]", waiting)
        overdue = principal.split("### Past due")[1].split("### Done")[0]
        self.assertIn("[W02]", overdue)
        self.assertIn("(confirmed)", overdue)
        self.assertNotIn("[W01]", overdue)
        self.assertNotIn("[W03]", overdue)
        self.assertIn("2027-01-24 · [Results]", principal.split("### Done")[1])
        self.assertIn("January 25 if ready. Otherwise, February 22.", view)
