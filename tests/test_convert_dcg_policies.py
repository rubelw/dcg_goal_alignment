from collections import Counter
import unittest

from scripts.convert_dcg_policies import render_page


class PolicyMarkdownTest(unittest.TestCase):
    def test_graphical_bullet_and_wrapped_item(self):
        source = (
            "Certified employees will be required to:\n"
            "      Demonstrate instructional skill and support\n"
            "      district goals.\n"
            "      Engage in professional growth.\n"
            "The teaching staff shall be evaluated.\n"
        )
        bullets = Counter({"Demonstrate instructional skill and support": 1,
                           "Engage in professional growth.": 1})
        self.assertEqual(
            render_page(source, bullets),
            "Certified employees will be required to:\n\n"
            "- Demonstrate instructional skill and support district goals.\n"
            "- Engage in professional growth.\n\n"
            "The teaching staff shall be evaluated.",
        )

    def test_ordered_and_nested_lists(self):
        source = "Requirements:\n1. Start here.\n    • Substep.\n2. Finish here.\n"
        self.assertEqual(render_page(source), "Requirements:\n\n1. Start here.\n    - Substep.\n2. Finish here.")

    def test_one_space_offset_does_not_break_a_wrapped_paragraph(self):
        source = " An indented first line wraps across\nthe next line.\n"
        self.assertEqual(render_page(source), "An indented first line wraps across the next line.")

    def test_aligned_form_keeps_spacing(self):
        source = "Name: ________    Date: ________\nGrade: _______    Room: _______\n"
        self.assertEqual(render_page(source), "~~~text\n" + source.rstrip() + "\n~~~")


if __name__ == "__main__":
    unittest.main()
