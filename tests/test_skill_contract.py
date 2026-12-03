import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skill" / "design-deslop-review" / "scripts"))
import build_report as b  # noqa: E402


def f(rule, severity):
    return {"rule": rule, "severity": severity}


ALL_GOOD = {"palette": True, "brand": True, "visuals": True, "life": True, "consistent": True}


class SkillContractTests(unittest.TestCase):
    def test_validator_passes(self):
        result = subprocess.run([sys.executable, str(ROOT / "tools" / "validate_skill.py")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_clean_page_with_personality_gets_five_stars(self):
        self.assertEqual(b.grade([f("AI-05", "Low")], ALL_GOOD)["stars"], 5)

    def test_five_stars_needs_personality(self):
        weak = dict(ALL_GOOD, palette=False, brand=False)
        self.assertEqual(b.grade([f("AI-05", "Low")], weak)["stars"], 4)

    def test_quality_problems_do_not_cost_stars(self):
        self.assertEqual(b.grade([f("AI-10", "High")])["stars"], 5)

    def test_default_look_caps_at_two(self):
        self.assertLessEqual(b.grade([f("AI-50", "High")])["stars"], 2)

    def test_three_big_problems_hold_at_three(self):
        g = b.grade([f("AI-10", "High"), f("LAYOUT-05", "High"), f("COMP-20", "High")])
        self.assertEqual(g["stars"], 3)
        self.assertTrue(g["held"])

    def test_personality_keeps_at_least_three(self):
        many = [f("AI-05", "Medium"), f("TYPO-04", "Medium"), f("LAYOUT-01", "Medium"), f("COMP-01", "Medium"), f("AI-08", "Medium")]
        self.assertEqual(b.grade(many)["stars"], 1)
        self.assertEqual(b.grade(many, ALL_GOOD)["stars"], 3)


if __name__ == "__main__":
    unittest.main()
