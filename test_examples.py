import unittest
from decimal import Decimal

from examples import Action, Review, TASKS, grade, next_step, reduction


class EvaluationTests(unittest.TestCase):
    def test_correct_verdict_can_mask_bad_explanation(self):
        self.assertEqual(grade(Review("pass", "old"), "pass", {"new"}), (True, False))

    def test_supported_cause_does_not_prove_verdict(self):
        self.assertEqual(grade(Review("fail", "new"), "pass", {"new"}), (False, True))

    def test_no_cause(self):
        self.assertEqual(grade(Review("pass", None), "pass", set()), (True, False))

    def test_measured_totals(self):
        self.assertEqual(reduction(TASKS), Decimal("71.6"))

    def test_weight_by_cost(self):
        self.assertEqual(reduction({"a": (100, 0), "b": (900, 900)}), Decimal("10.0"))

    def test_more_expensive(self):
        self.assertEqual(reduction({"a": (100, 130)}), Decimal("-30.0"))

    def test_invalid_data(self):
        for rows in [{}, {"a": (0, 1)}, {"a": (100, -1)}]:
            with self.assertRaises(ValueError):
                reduction(rows)

    def test_wrong_place_before_readability(self):
        self.assertEqual(next_step("A-12", "B-12", False), Action.EXCLUDE)

    def test_readable_is_not_verified(self):
        self.assertEqual(next_step("A-12", "A-12", True), Action.AUDIT)

    def test_recoverable(self):
        self.assertEqual(next_step("A-12", "A-12", False), Action.EXTRACT)

    def test_unknown_requires_review(self):
        for value in [None, "", " "]:
            self.assertEqual(next_step("A-12", value, True), Action.REVIEW)
