"""The Resident S4E7, Hero Moments (1.18.201, 2026-12-14; the owner: "resident S4 e7 -
Cleanview missed 2 men kissing", "22:09"). Jake and Gregg's goodbye kiss ("All right. I'll
see you at home." / "Okay. Bye. Okay?") is under a second, between the stills both picture
checks look at (Claude's every 2 s, 22:08 and 22:10; this PC's every second, kiss 0.05 at
22:09). Taught as a cut for that episode, for "Same-sex kissing: cut all" only: taught
scenes can now be for a kissing choice (`taught_ticks`, "kiss_ss:all")."""
import unittest

import support  # noqa: F401
import cleanview as engine
import cleanview_learn as learn

DIALOGUE = [{"s": 1319.94, "e": 1321.94, "text": "He had to retire because of me.", "who": ""},
            {"s": 1327.08, "e": 1328.83, "text": "All right. I'll see you at home.", "who": ""},
            {"s": 1328.91, "e": 1330.08, "text": "Okay. Bye. Okay?", "who": ""},
            {"s": 1341.59, "e": 1343.13, "text": "Hi.", "who": ""},
            {"s": 1350.5, "e": 1352.3, "text": "Yeah. You must be Jake's husband.", "who": ""}]


def placed(kiss_ss, episode=(4, 7)):
    o = {"kiss_ss": kiss_ss, "kiss_os": "passionate", "violence": True}
    return learn.title_scenes("the-resident@adults", "The Resident", DIALOGUE,
                              engine.taught_ticks(o), episode=episode)


class GoodbyeKiss(unittest.TestCase):
    def test_cut_with_cut_all(self):
        (sc,) = placed("all")
        self.assertEqual(sc["kind"], ["Kiss · two men"])
        self.assertLessEqual(sc["s"], 1327.08)           # "I'll see you at home" too
        self.assertGreaterEqual(sc["e"], 1330.0)
        self.assertLess(sc["e"] - sc["s"], 4)            # not Bell's coffee after it
        self.assertTrue(sc["sure"])

    def test_not_a_passionate_one(self):
        self.assertEqual(placed("passionate"), [])
        self.assertEqual(placed("keep"), [])

    def test_only_that_episode(self):
        self.assertEqual(placed("all", (4, 8)), [])


class KissingChoices(unittest.TestCase):
    def test_couple_talk_is_same_sex(self):
        import cleanview_ai as ai
        import cleanview_claude as cc
        self.assertIn("I'll see you at home", ai.LINE_TYPES["samesex"])
        self.assertIn("I'll see you at home", cc.TYPE_TEXT["samesex"])

    def test_ticks(self):
        on = engine.taught_ticks({"sex": True, "implied": False, "kiss_os": "passionate",
                                  "kiss_ss": "all", "profile": "adults"})
        self.assertEqual(on, {"sex", "kiss_os:passionate", "kiss_ss:all"})
        self.assertEqual(engine.taught_ticks({"kiss_os": "keep"}), set())


if __name__ == "__main__":
    unittest.main()
