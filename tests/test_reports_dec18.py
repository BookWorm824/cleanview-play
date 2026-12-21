"""What the owner's The Rookie S2, Tracker S1 and Night at the Museum reports showed (1.18.204)."""
import unittest

import support  # noqa: F401  (must come first)
import cleanview as engine
import cvcore as cl


def found(text, *cats):
    words = [cl.norm(w) for w in text.split()]
    return [" ".join(words[a:b]) for a, b, _ in cl.find_language(words, set(cats))]


def subtitles(*lines):
    cues = [{"s": 2.0 * i, "e": 2.0 * i + 1.6, "text": t} for i, t in enumerate(lines)]
    sw, sw_cue = [], []
    for i, t in enumerate(lines):
        for w in t.split():
            sw.append(w)
            sw_cue.append(i)
    return sw, sw_cue, cues


class Screwed(unittest.TestCase):
    def test_found(self):
        for t in ("Maybe your T. O. isn't screwed after all.", "he was s screwed"):
            self.assertEqual(found(t, "mild"), ["screwed"], t)

    def test_not_hardware(self):
        for t in ("The lid isn't screwed on.", "It wasn't screwed into the wall.",
                  "They aren't screwed down."):
            self.assertEqual(found(t, "mild"), [], t)


class Shoot(unittest.TestCase):
    def lone(self, *lines):
        sw, sc, cues = subtitles(*lines)
        return any(engine.lone_shoot(sw, sc, cues, k) for k in range(len(sw)))

    def test_oath(self):
        self.assertTrue(self.lone("Man on P. A.: Dr. Sawyer to ER.",
                                  "Shoot. You know what? I got to go."))
        self.assertTrue(self.lone("And it smelled bad.", "Shoot. Fox is looking for me."))
        self.assertTrue(self.lone("Shoot."))

    def test_go_ahead_or_guns(self):
        self.assertFalse(self.lone("Can I ask you something?", "Shoot. You're part of the team."))
        self.assertFalse(self.lone("Put the gun down.", "Shoot. I dare you."))
        self.assertFalse(self.lone("Don't shoot.", "Hold it."))
        self.assertFalse(self.lone("Shoot him!"))
        self.assertFalse(self.lone("You're open. Pass the ball.", "Shoot."))


class CutOffGod(unittest.TestCase):
    def test_cut_off(self):
        for t in ("Oh, my G\u2010\u2010 All official!", "Oh my Go\u2014", "Oh, my G..."):
            sw = t.split()
            self.assertTrue(any(engine.cut_off_god(sw, k) for k in range(len(sw))), t)

    def test_others(self):
        for t in ("Oh, my good friend", "Oh, my G-rated movie".replace("-", ""),
                  "my G-- my gun", "Oh my goodness..."):
            sw = t.split()
            self.assertFalse(any(engine.cut_off_god(sw, k) for k in range(len(sw))), t)


class Names(unittest.TestCase):
    def test_start_of_a_name(self):
        self.assertTrue(engine.starts_name("suck", "Sacagawea"))
        for heard, name in (("damn", "Teddy"), ("hell", "Larry"), ("suck", "Octavius"),
                            ("hell", "Al"), ("ass", "Jed")):
            self.assertFalse(engine.starts_name(heard, name), name)


class Squat(unittest.TestCase):
    def after(self, why):
        word = {"s": 1.0, "e": 1.4, "raw": "squat", "word": "squat", "cat": "minced"}
        st = {"dialogue": [], "lines": [], "scenes": [], "mutes": [word], "opts": {}, "groups": []}
        engine.apply_review(st, ({"W1": ("word", word)}, {"W1": ("not an issue", why, "")},
                                 [], [], ""))
        return not word.get("keep")

    def test_stays_unless_misheard(self):
        self.assertTrue(self.after("'Squat' isn't a swear"))
        self.assertFalse(self.after("misheard: they say 'squad'"))


class LikeCleanListen(unittest.TestCase):
    """CleanListen 1.17.118 left these alone; so does CleanView now (2026-12-21)."""

    def test_left_alone(self):
        for t in ("his kinky black curls", "the ship's screw churned the water",
                  "a wicked old screw, pursued the woman", "He turned the last screw. Tim said so.",
                  "a screwed up piece of paper", "his eyes screwed up against the sun",
                  "my own small fry are asleep", "her soft warm fat one, and led her",
                  "with all his puny might", "putz around the house"):
            self.assertEqual(found(t, "mild", "rude", "sexwords"), [], t)

    def test_still_muted(self):
        for t in ("I was once a small fry like you", "So, fat one, you would eat",
                  "I screwed up. Open the door.", "Screw Tim.", "you puny pipsqueak",
                  "What a putz", "It sounds very kinky"):
            self.assertTrue(found(t, "mild", "rude", "sexwords"), t)


if __name__ == "__main__":
    unittest.main()
