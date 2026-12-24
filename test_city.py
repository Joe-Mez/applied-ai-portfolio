import unittest

from city import Sale, city, estimate


class CityTests(unittest.TestCase):
    def test_noiseless_market(self):
        # Three quarters of park homes and one quarter of other homes renovated.
        rows = [Sale(p, r, 100 + 24*r + 8*p)
                for p in (0, 1) for r in (0, 1)
                for _ in range(3 if p == r else 1)]
        raw, adjusted = estimate(rows)
        self.assertAlmostEqual(raw, 20)
        self.assertAlmostEqual(adjusted, 8)

    def test_balanced_groups(self):
        rows = [Sale(p, r, 100 + 24*r + 8*p) for p in (0, 1) for r in (0, 1)]
        self.assertEqual(estimate(rows), (8, 8))

    def test_perfect_confounding(self):
        with self.assertRaises(ValueError):
            estimate([Sale(0, 0, 100), Sale(1, 1, 132)])

    def test_single_exposure(self):
        with self.assertRaises(ValueError):
            estimate([Sale(0, 0, 100), Sale(0, 1, 124)])

    def test_zero_effect_over_multiple_markets(self):
        fits = [estimate(city(seed, 0)) for seed in range(100)]
        self.assertAlmostEqual(sum(a for a, _ in fits) / len(fits), 12, delta=0.5)
        self.assertAlmostEqual(sum(b for _, b in fits) / len(fits), 0, delta=0.5)

    def test_row_order(self):
        rows = city()
        for a, b in zip(estimate(rows), estimate(reversed(rows))):
            self.assertAlmostEqual(a, b)
