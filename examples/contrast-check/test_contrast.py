import unittest

from contrast import check, level, luminance, ratio


class ContrastTest(unittest.TestCase):
    def test_black_on_white_is_21_and_order_does_not_matter(self):
        self.assertAlmostEqual(ratio("#000000", "#ffffff"), 21.0)
        self.assertAlmostEqual(ratio("#fff", "#000"), 21.0)
        self.assertAlmostEqual(ratio("#777777", "#777777"), 1.0)

    def test_known_values(self):
        self.assertAlmostEqual(luminance("#ffffff"), 1.0)
        self.assertAlmostEqual(luminance("#000000"), 0.0)
        # #767676 on white is the usual "just passes AA" grey
        self.assertGreaterEqual(ratio("#767676", "#ffffff"), 4.5)
        self.assertLess(ratio("#777777", "#ffffff"), 4.5)

    def test_levels_for_normal_and_large_text(self):
        self.assertEqual(level(7.0), "AAA")
        self.assertEqual(level(4.5), "AA")
        self.assertEqual(level(4.49), "fail")
        self.assertEqual(level(3.0, large_text=True), "AA")
        self.assertEqual(level(4.5, large_text=True), "AAA")

    def test_checks_pairs_of_tokens(self):
        tokens = {"text": "#1a1a1a", "muted": "#9a9a9a", "background": "#ffffff"}
        found = check(tokens, [("text", "background"), ("muted", "background")])
        self.assertEqual([f.level for f in found], ["AAA", "fail"])
        with self.assertRaises(KeyError):
            check(tokens, [("text", "surface")])

    def test_refuses_what_is_not_a_hex_colour(self):
        with self.assertRaises(ValueError):
            ratio("red", "#fff")
        with self.assertRaises(ValueError):
            ratio("#12345", "#fff")


if __name__ == "__main__":
    unittest.main()
