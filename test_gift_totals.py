"""Tests for gift_totals.gift_total."""

import unittest

from gift_totals import gift_total


class GiftTotalTests(unittest.TestCase):
    def test_known_gifts_total_correctly(self):
        self.assertEqual(gift_total(["teddy bear", "train set", "drum"]), 79.49)

    def test_unknown_gift_raises_keyerror_naming_it(self):
        with self.assertRaises(KeyError) as ctx:
            gift_total(["teddy bear", "rocket ship"])
        self.assertIn("rocket ship", str(ctx.exception))

    def test_empty_list_totals_zero(self):
        self.assertEqual(gift_total([]), 0)


if __name__ == "__main__":
    unittest.main()
