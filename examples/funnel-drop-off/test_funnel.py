import unittest

from funnel import Step, analyse


class FunnelTest(unittest.TestCase):
    def test_shares_losses_and_the_worst_step(self):
        report = analyse([Step("Welcome", 1000), Step("Sign up", 620), Step("Profile", 410), Step("First project", 380)])
        self.assertEqual([r.lost for r in report.rows], [0, 380, 210, 30])
        self.assertAlmostEqual(report.rows[1].of_previous, 0.62)
        self.assertAlmostEqual(report.rows[3].of_previous, 380 / 410)
        self.assertEqual(report.worst.name, "Sign up")
        self.assertAlmostEqual(report.overall, 0.38)

    def test_nobody_lost_has_no_worst_step(self):
        report = analyse([Step("A", 10), Step("B", 10)])
        self.assertIsNone(report.worst)
        self.assertEqual(report.overall, 1.0)

    def test_an_empty_step_before_gives_no_share(self):
        report = analyse([Step("A", 0), Step("B", 0)])
        self.assertIsNone(report.rows[1].of_previous)
        self.assertIsNone(report.overall)

    def test_an_empty_funnel(self):
        report = analyse([])
        self.assertEqual(report.rows, ())
        self.assertIsNone(report.overall)

    def test_a_step_cannot_grow(self):
        with self.assertRaises(ValueError):
            analyse([Step("A", 10), Step("B", 11)])
        with self.assertRaises(ValueError):
            analyse([Step("A", -1)])


if __name__ == "__main__":
    unittest.main()
