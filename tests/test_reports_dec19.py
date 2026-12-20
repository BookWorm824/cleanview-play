"""What the owner's Tracker S2-S4 and The Rookie S5 reports showed (1.18.204, 2026-12-19)."""
import json
import unittest
from pathlib import Path

import support  # noqa: F401  (must come first)
import cleanview as engine
import cleanview_learn as learn
import cvcore as cl

SHOWS = json.loads((Path(engine.__file__).parent / "shared_learned.json")
                   .read_text("utf8"))["shows"]


def found(text, *cats):
    words = [cl.norm(w) for w in text.split()]
    return [" ".join(words[a:b]) for a, b, _ in cl.find_language(words, set(cats))]


def listed(kind, text):
    return [m.group(0) for m in engine.LINE_WORDS[kind].finditer(text)]


class Drunk(unittest.TestCase):
    """The final review unticked "drunk" 14 times of 14 as not on their list."""

    def after(self, why, crude=True, **more):
        word = dict({"s": 1.0, "e": 1.4, "raw": "drunk", "word": "d***k", "cat": "crude"}, **more)
        st = {"dialogue": [], "lines": [], "scenes": [], "mutes": [word],
              "opts": {"crude": crude}, "groups": []}
        engine.apply_review(st, ({"W1": ("word", word)}, {"W1": ("not an issue", why, "")},
                                 [], [], ""))
        return not word.get("keep")

    def test_stays_muted(self):
        self.assertTrue(self.after("'drunk' isn't on their list"))
        self.assertTrue(self.after("not crude humor, plain talk of a drunk driver"))

    def test_misheard_goes(self):
        self.assertFalse(self.after("misheard: he says 'trunk'"))

    def test_crude_humor_off(self):
        self.assertFalse(self.after("plain talk", crude=False))

    def test_another_word_still_goes(self):
        self.assertFalse(self.after("a kids' word", raw="poop"))

    def test_her_own_choice_stands(self):
        self.assertFalse(self.after("plain talk", by_you=True, keep=True))


class Words(unittest.TestCase):
    def test_mild(self):
        for text in ("if they really wanted to screw with the police,",
                     "Let's just say she screwed a lot of people over.",
                     "The feed goes fubar at 4:00 a.m."):
            self.assertTrue(found(text, "mild"), text)
        for text in ("screw the lid over the jar", "screw a lot of them in tight"):
            self.assertFalse(found(text, "mild"), text)

    def test_minced(self):
        for text in ("would I scare the bejesus out of him?", "Fork me.", "Mm. Shoot."):
            self.assertTrue(found(text, "minced"), text)
        for text in ("his name will be Jesus.", "fork over the money", "fork me over a sausage", "mm shoot him"):
            self.assertFalse(found(text, "minced"), text)

    def test_nerve(self):
        self.assertTrue(found("This guy don't have the balls.", "crudewords"))
        for text in ("We don't have the balls in the truck", "I don't have the stones with me",
                     "he didn't have the ball"):
            self.assertFalse(found(text, "crudewords"), text)

    def test_taking_a_leak(self):
        for text in ("He just took off for a second to take a leak.", "Stopped to take a whiz"):
            self.assertTrue(listed("crude", text), text)
        for text in ("there's a leak in the roof", "to take a leak test", "she's a computer whiz"):
            self.assertFalse(listed("crude", text), text)

    def test_handsy(self):
        self.assertTrue(listed("sexref", "Dayvion's handsy. Get someone else."))
        self.assertTrue(listed("sexref", "Hot little number."))

    def test_false_alarms(self):
        for text in ("Two-time felon looking at 20-plus years", "It happens two times a year",
                     "the first two times I was brought back to life"):
            self.assertFalse(listed("casual", text), text)
        self.assertTrue(listed("casual", "that he was two-timing me with"))
        self.assertTrue(listed("casual", "He'd never two-time her"))
        self.assertFalse(listed("sexref", "a rotten leg over chicken waffle bits?"))
        self.assertTrue(listed("sexref", "he got his leg over"))


class CutOff(unittest.TestCase):
    """Swears cut off at the end of a subtitle."""

    def cut(self, *texts, step=2.0):
        cues = [{"s": step * i, "e": step * i + 1, "text": t} for i, t in enumerate(texts)]
        sw, at = [], []
        for i, c in enumerate(cues):
            for w in engine.spoken_words(c["text"]):
                if cl.norm(w):
                    sw.append(w)
                    at.append(i)
        return [" ".join(cl.norm(w) for w in sw[a:b])
                for a, b, _ in engine.cut_off_swears(sw, at, cues)]

    def test_caught(self):
        self.assertEqual(self.cut("You son of a", "Shame on you!"), ["son of a"])
        self.assertEqual(self.cut("Oh. Oh, f...", "Relax."), ["f"])
        self.assertEqual(self.cut("Holy --", "His throat had been cut."), ["holy"])
        self.assertEqual(self.cut("Holy", "Get down!"), ["holy"])
        self.assertEqual(self.cut("great pleasure in shoving this up your --", "Okay."),
                         ["shoving this up your"])

    def test_left_alone(self):
        for texts in (("He's the son of a", "preacher man."), ("SON OF A", "PREACHER MAN"),
                      ("Holy, holy, holy", "Lord God"), ("Holy", "night, silent night"),
                      ("He got an F.", "Again."), ("That place is holy", "Be quiet."),
                      ("What's up, your...", "Honor?"), ("Give me your --", "No.")):
            self.assertEqual(self.cut(*texts), [], texts)


class Taught(unittest.TestCase):
    def test_lines(self):
        for show, text, kind in (
                ("the-rookie", "He used to talk directly to my chest.", "sexref"),
                ("the-rookie", "The question is, why don't I want to move in?", "oppsex"),
                ("tracker", "when I'd go there to make out with guys.", "sexref"),
                ("tracker", "Her and Gray just had a huge fight.", "samesex")):
            n = learn.norm(text)
            self.assertIn(n, SHOWS[show]["muted"])
            self.assertEqual(SHOWS[show]["muted_for"][n], kind)

    def test_did_you_two_ever(self):
        lines = ("Nice to meet you. Yeah. You, too.", "She's pretty. Did you two ever...?",
                 "Oh, once in high school, but I was an idiot.", "Anyway, we should go.")
        talk = [{"s": 760 + 3 * i, "e": 762 + 3 * i, "text": t} for i, t in enumerate(lines)]
        (sc,) = learn.title_scenes("the-rookie@teens", "The Rookie", talk, ["sexref"],
                                   episode=(5, 15))
        self.assertTrue(sc["mute_only"])
        self.assertLess(sc["e"], 769.5)
        self.assertEqual(learn.title_scenes("the-rookie@teens", "The Rookie", talk, ["sexref"],
                                            episode=(5, 14)), [])


if __name__ == "__main__":
    unittest.main()
