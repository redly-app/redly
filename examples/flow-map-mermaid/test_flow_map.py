import unittest

from flow_map import Arrow, Screen, to_mermaid


class FlowMapTest(unittest.TestCase):
    def test_groups_screens_by_flow_and_draws_arrows(self):
        screens = [Screen("welcome", "Welcome", "Onboarding"), Screen("signup", "Sign up", "Onboarding"), Screen("home", "Home", "Main")]
        text = to_mermaid(screens, [Arrow("welcome", "signup", 620), Arrow("signup", "home")])
        self.assertEqual(
            text.split("\n"),
            [
                "flowchart LR",
                '  subgraph g0["Onboarding"]',
                '    s0["Welcome"]',
                '    s1["Sign up"]',
                "  end",
                '  subgraph g1["Main"]',
                '    s2["Home"]',
                "  end",
                "  s0 -->|620| s1",
                "  s1 --> s2",
            ],
        )

    def test_labels_cannot_break_the_diagram(self):
        text = to_mermaid([Screen("a", 'Say "hi"\nnow', "Flow")], [], direction="TB")
        self.assertIn("flowchart TB", text)
        self.assertIn('s0["Say \'hi\' now"]', text)

    def test_refuses_an_arrow_to_nowhere_and_duplicate_ids(self):
        with self.assertRaises(ValueError):
            to_mermaid([Screen("a", "A", "F")], [Arrow("a", "b")])
        with self.assertRaises(ValueError):
            to_mermaid([Screen("a", "A", "F"), Screen("a", "A again", "F")], [])
        with self.assertRaises(ValueError):
            to_mermaid([], [], direction="RL")


if __name__ == "__main__":
    unittest.main()
