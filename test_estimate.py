import unittest

from estimate import count_words, estimate


class EstimateTest(unittest.TestCase):
    def test_counts_hyphenated_and_apostrophized_words(self):
        self.assertEqual(count_words("A well-known translator's workflow."), 4)

    def test_applies_minimum_fee(self):
        result = estimate(100)
        self.assertEqual(result["estimated_fee_usd"], 25.0)
        self.assertEqual(result["estimated_business_days"], 1)

    def test_calculates_fee_and_turnaround(self):
        result = estimate(4500)
        self.assertEqual(result["estimated_fee_usd"], 225.0)
        self.assertEqual(result["estimated_business_days"], 3)

    def test_empty_text(self):
        result = estimate(0)
        self.assertEqual(result["estimated_fee_usd"], 0.0)
        self.assertEqual(result["estimated_business_days"], 0)


if __name__ == "__main__":
    unittest.main()
