import unittest
from optimizer import estimate_tokens, estimate_cost, compare_models

class OptimizerTests(unittest.TestCase):
    def test_empty_prompt(self):
        self.assertEqual(estimate_tokens("   "), 0)

    def test_estimate_tokens(self):
        self.assertEqual(estimate_tokens("12345678"), 2)

    def test_cost_calculation(self):
        self.assertAlmostEqual(estimate_cost("Economy Model", 1_000_000, 1_000_000), 0.75)

    def test_comparison_sorted(self):
        rows = compare_models(1000, 500)
        self.assertEqual(rows[0]["model"], "Economy Model")

if __name__ == "__main__":
    unittest.main()
