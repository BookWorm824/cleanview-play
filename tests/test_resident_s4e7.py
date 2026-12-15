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


# S4E9, Doors Opening, Doors Closing (1.18.202, 2026-12-14; the owner: "still spots in the
# cleaned copy - hand holding", "18:59", "19:12"). Jake and Gregg on the bench waiting for
# Tina: leaning together while Kit talks, then his hand on Jake's arm (19:10-19:13 in her
# copy), hands too small in Claude's stills. Lines as in her first scan of it.
BENCH = [{"s": 1175.3, "e": 1177.3, "text": "she told them she's pregnant.", "who": ""},
         {"s": 1192.48, "e": 1194.61, "text": "Why is it taking so long? Hey, hey.", "who": ""},
         {"s": 1198.49, "e": 1200.82, "text": "Tell you what. Why don't I go and see", "who": ""},
         {"s": 1203.37, "e": 1204.37, "text": "Thanks.", "who": ""},
         {"s": 1208.0, "e": 1211.0, "text": "Her blood pressure's dropping.", "who": ""}]


class BenchS4E9(unittest.TestCase):
    def placed(self, ticked, episode=(4, 9)):
        return learn.title_scenes("the-resident@adults", "The Resident", BENCH, ticked,
                                  episode=episode)

    def test_cut_with_same_sex_ticked(self):
        (sc,) = self.placed({"samesex"})
        self.assertEqual(sc["kind"], ["Same-sex affection · two men"])
        self.assertLessEqual(sc["s"], 1192.48)          # from "Hey, hey"
        self.assertGreaterEqual(sc["e"], 1208.5)         # through the hand on his arm
        self.assertLess(sc["e"] - sc["s"], 20)

    def test_not_otherwise(self):
        self.assertEqual(self.placed({"sex", "nudity"}), [])
        self.assertEqual(self.placed({"samesex"}, (4, 8)), [])


# S3E17, Doll E. Wood (1.18.202, 2026-12-14; the owner: "another episode good for teaching").
# Doll is a man (Joseph) performing in drag; 1.18.201 wrongly told Claude Doll was a woman.
DOLL = [{"s": 741.0, "e": 743.0, "text": "You know what Dolly always said.", "who": ""},
        {"s": 743.0, "e": 745.0, "text": "Don't rent it, don't lease it, own it.", "who": ""},
        {"s": 745.0, "e": 749.0, "text": "I'm… sorry for intruding. I see you're in very good hands, so--", "who": ""},
        {"s": 749.1, "e": 750.5, "text": "Hold on, handsome.", "who": ""},
        {"s": 751.0, "e": 755.0, "text": "I will serenade you with Dolly's hit, Kiss It And Make It All Better.", "who": ""},
        {"s": 755.5, "e": 757.0, "text": "Um… maybe later.", "who": ""},
        {"s": 760.0, "e": 762.0, "text": "We're gonna order some more tests, and we'll be right back.", "who": ""}]


class DollS3E17(unittest.TestCase):
    def test_flirting_cut_with_same_sex_ticked(self):
        (sc,) = learn.title_scenes("the-resident@adults", "The Resident", DOLL, {"samesex"},
                                   episode=(3, 17))
        self.assertLessEqual(sc["s"], 749.1)
        self.assertGreaterEqual(sc["e"], 757.0)
        self.assertLessEqual(sc["e"], 760.0)
        self.assertEqual(learn.title_scenes("the-resident@adults", "The Resident", DOLL,
                                            {"sexref"}, episode=(3, 17)), [])

    def test_his_lines_taught(self):
        import json
        from pathlib import Path
        shared = json.loads((Path(__file__).parent.parent / "shared_learned.json")
                            .read_text(encoding="utf8"))["shows"]["the-resident"]
        for line in ("me me yes you mr handsome", "you better give me some sugar"):
            self.assertIn(line, shared["muted"])
            self.assertEqual(shared["muted_for"][line], "samesex")


if __name__ == "__main__":
    unittest.main()
