from decimal import Decimal
import unittest
from model import scenario


class PricingTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual({n: v for n, v, _ in scenario()},
                         {'Partner': 120.5, 'Retail': -711, 'Employer': Decimal('-1386.20')})

    def test_baseline(self):
        self.assertTrue(all(v == t == 0 for _, v, t in scenario(0, 0)))

    def test_loss_making_price(self):
        self.assertTrue(all(t is None for _, _, t in scenario(100, 10)))

    def test_retail_crosses_threshold(self):
        self.assertEqual({n for n, v, _ in scenario(5, 15) if v > 0}, {'Partner', 'Retail'})
