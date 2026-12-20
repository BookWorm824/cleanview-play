"""Innuendo Claude missed in the owner's The Rookie S4 report (1.18.204; "Teach the lines"):
two lines taught, and two exchanges whose lines are too short to teach muted as a stretch of
that episode only."""
import json
import unittest
from pathlib import Path

import support  # noqa: F401  (must come first)
import cleanview as engine
import cleanview_learn as learn

ROOKIE = json.loads((Path(engine.__file__).parent / "shared_learned.json")
                    .read_text("utf8"))["shows"]["the-rookie"]


def talk(start, *lines):
    return [{"s": start + 2 * i, "e": start + 2 * i + 1.6, "text": t}
            for i, t in enumerate(lines)]


# the odd hyphens are how her subtitles write them
DINNER = talk(1614.8, "Don't call us. Uh, of course.", "All right.", "So...",
              "...what shall we do first?", "Order food, or...", "...make out?",
              "Order first and make out while we wait.", "See, that's what I like about you.",
              "You're always thinking.")
TREE = talk(130.3, "Well, while I like the sound of that,", "it's really ‐‐ really not necessary.",
            "I mean, that's one of the many built‐in perks", "of being in a healthy relationship.",
            "Which, by the way, do you still feel", "you're terrible at intimacy?",
            "I may have graduated to mediocre.", "Oh, I'd say you're at least intermediate,",
            "if not proficient.", "Oh.", "By the way,", "Henry's supposed to call this morning.")


class Stretches(unittest.TestCase):
    def scenes(self, dialogue, episode, ticked=("sexref",)):
        return learn.title_scenes("the-rookie@teens", "The Rookie", dialogue, list(ticked),
                                  episode=episode)

    def test_make_out_s4e3(self):
        (sc,) = self.scenes(DINNER, (4, 3))
        self.assertTrue(sc["mute_only"])
        self.assertAlmostEqual(sc["s"], DINNER[4]["s"] - 0.3, places=2)
        self.assertAlmostEqual(sc["e"], DINNER[7]["s"] - 0.2, places=2)

    def test_intimacy_s4e9(self):
        (sc,) = self.scenes(TREE, (4, 9))
        self.assertTrue(sc["mute_only"])
        self.assertAlmostEqual(sc["s"], TREE[4]["s"] - 0.3, places=2)
        self.assertAlmostEqual(sc["e"], TREE[8]["e"] + 0.5, places=2)

    def test_only_when_ticked_and_only_there(self):
        self.assertEqual(self.scenes(DINNER, (4, 3), ("samesex",)), [])
        self.assertEqual(self.scenes(DINNER, (4, 9)), [])
        self.assertEqual(self.scenes(TREE, (4, 3)), [])


class Lines(unittest.TestCase):
    def test_taught_with_their_filter(self):
        for text, kind in (("I think that I have a girl crush.", "samesex"),
                           ("Yeah. Can't wait to get horizontal.", "sexref")):
            self.assertIn(learn.norm(text), ROOKIE["muted"])
            self.assertEqual(ROOKIE["muted_for"][learn.norm(text)], kind)

    def test_not_taught(self):
        # an officer knocked down, a car film fan, a van: not innuendo
        for text in ("Embarrassed he got on top of me so fast.",
                     "with a \"Fast & Furious\" fetish doesn't really fit our model."):
            self.assertNotIn(learn.norm(text), ROOKIE["muted"])


if __name__ == "__main__":
    unittest.main()
