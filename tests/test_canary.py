import unittest
from canary import plan, rate


def bounds(old, new, budget):
    result = plan(dict(baseline=dict(requests=100, errors=old),
                       candidate=dict(requests=100, errors=new), budget_bps=budget))
    return result["minimum_candidate_percent"], result["maximum_candidate_percent"]


class PlanningTests(unittest.TestCase):
    def test_inclusive_limit(self):
        self.assertEqual(bounds(0, 5, 100), (0, 20))

    def test_cleaner_candidate(self):
        self.assertEqual(bounds(5, 0, 100), (80, 100))

    def test_neither_feasible(self):
        self.assertEqual(bounds(4, 3, 100), (None, None))

    def test_equal_rates(self):
        self.assertEqual(bounds(1, 1, 100), (0, 100))

    def test_round_down(self):
        self.assertEqual(bounds(0, 3, 100), (0, 33))

    def test_bad_counts(self):
        for total, errors in [(0, 0), (5, 6), (False, 0), (4, -1)]:
            with self.subTest(total=total, errors=errors), self.assertRaises(ValueError):
                rate(dict(requests=total, errors=errors))
