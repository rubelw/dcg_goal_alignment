import unittest

from scripts.build_dcg_policy_impacts import build, standardize_register_roles


class TaskRegisterTests(unittest.TestCase):
    def test_role_spelling_and_spacing_share_one_filter(self):
        entries = [
            {"roles": ["Activities Director"], "owner": "Activities Director"},
            {"roles": ["Activities director"], "role": "Activities director"},
            {"roles": ["Activities office"]},
            {"roles": ["Review panel", "review  panel"]},
        ]
        standardize_register_roles(entries)
        self.assertEqual(entries[0]["owner"], "Activities director")
        self.assertEqual(entries[0]["roles"], entries[1]["roles"])
        self.assertEqual(entries[2]["roles"], ["Activities office"])
        self.assertEqual(entries[3]["roles"], ["Review panel"])

    def test_repeated_actions_require_review_across_role_variants(self):
        entries = [
            {"roles": ["Activities Director"], "task": "Verify eligibility."},
            {"roles": ["activities director"], "next": "Verify eligibility"},
        ]
        with self.assertRaisesRegex(ValueError, "Duplicate register action"):
            standardize_register_roles(entries)

    def test_published_activities_role_includes_duties_rollouts_and_gaps(self):
        register = build()
        roles = register["roles"]
        self.assertEqual(len(roles), len({r.casefold() for r in roles}))
        self.assertIn("Activities director", roles)
        self.assertIn("Activities office", roles)
        for collection in ("duties", "tasks", "gap_tasks"):
            self.assertTrue(any("Activities director" in row["roles"] for row in register[collection]))
        gap = next(row for row in register["gap_tasks"] if row["id"] == "activities-winter-sports")
        task = next(row for row in register["tasks"] if row["id"] == gap["same_work_as"])
        self.assertEqual(gap["roles"], task["roles"])
        self.assertIsNotNone(task["cost"])
