"""Underwear judged by context (1.18.181, 2026-12-08; the owner, of The Rookie S1E1: "there is
scene of bra and panties - this normally not necessarily an issue, but its implying a intimate
relationship happened...it did good and removed the scene after, but it did leave that scene",
"immodest clothing filter would remove no matter context - no immodest filter, CleanView needs
to look at context"). She cut 25:18-25:30 herself; it's taught for that episode, and the
picture rules say underwear after or before intimacy is part of the sex scene."""
import unittest

import support  # noqa: F401  (must come first)

import cleanview as engine
import cleanview_ai as ai
import cleanview_claude as cc
import cleanview_learn as learn

VIDEO = r"D:\Disney+\The Rookie\S01\The Rookie_S01E01_Pilot.mp4"

# her copy's lines around the cut (start, end, text)
LINES = [(1497.8, 1500.5, "Oh, let the Jameson sink in"),
         (1500.5, 1502.4, "I'll drink to that"),
         (1503.8, 1507.2, "Don't let the bastards get you down"),
         (1512.5, 1515.4, "Hey, hey Everybody put your glasses up, and I'll drink to that"),
         (1515.4, 1517.8, "Yeah, yeah, yeah, yeah"),
         (1519.7, 1521.7, "Yeah, yeah, yeah, yeah I'll drink to that"),
         (1531.0, 1533.2, "Tell me again why we can't go out for breakfast?"),
         (1533.2, 1536.2, "Because someone from the station might see us,")]


def dialogue():
    return [{"s": s, "e": e, "text": t} for s, e, t in LINES]


class TaughtScene(unittest.TestCase):
    def test_her_cut_with_sex_scenes_ticked(self):
        key = engine.learned_key(VIDEO, {"profile": "teens"})
        got = learn.title_scenes(key, engine.title_name(VIDEO), dialogue(), ["sex"],
                                 episode=engine.episode_of(VIDEO))
        self.assertEqual(len(got), 1)
        self.assertAlmostEqual(got[0]["s"], 1518.0, delta=0.1)
        self.assertAlmostEqual(got[0]["e"], 1530.0, delta=0.1)
        self.assertEqual(got[0]["kind"], ["Sex scene"])

    def test_not_without_the_filters(self):
        key = engine.learned_key(VIDEO, {"profile": "adults"})
        self.assertEqual(learn.title_scenes(key, "The Rookie", dialogue(), ["violence"],
                                            episode=(1, 1)), [])

    def test_only_that_episode(self):
        self.assertEqual(learn.title_scenes("the-rookie", "The Rookie", dialogue(), ["sex"],
                                            episode=(1, 2)), [])


class ContextRule(unittest.TestCase):
    def test_cloud_rules_say_underwear_by_context(self):
        self.assertIn("underwear (bra and panties", cc.PIC_RULES)
        self.assertIn("whether or not immodest clothing is removed", cc.PIC_RULES)
        self.assertIn("only immodest clothing, not a sex scene", cc.PIC_RULES)

    def test_local_question_asks_it(self):
        self.assertIn("someone in underwear or half-dressed with their partner",
                      ai.LOOK["bed"][0])


if __name__ == "__main__":
    unittest.main()
