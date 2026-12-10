"""Who the couple is follows what was described (1.18.187, 2026-12-10; the owner's screenshot of
an "Intimate scene · two men" card: the closer look said "A man and a woman lying in bed
together." and Claude "Shirtless man and woman in bed, morning after hookup"; "we need to tech
the model to be more accurate in labeling ... it flagged it 2 different ways")."""
import unittest
from unittest import mock

import support  # noqa: F401  (sets up the sandbox first)
import cleanview as engine
import cleanview_ai as ai


class WhoSeen(unittest.TestCase):

    def test_named_a_man_and_a_woman(self):
        for see in ("A man and a woman lying in bed together.",
                    "Shirtless man and woman in bed, morning after hookup",
                    "a woman straddling a man on the couch, kissing",
                    "The husband kisses his wife goodbye"):
            self.assertEqual(ai.who_seen("mm", see), "mf", see)
            self.assertEqual(ai.who_seen("ff", see), "mf", see)

    def test_left_as_it_was(self):
        for who, see in (("mm", "Two men kissing in a bar"),
                         ("ff", "two women in bed, one wearing a man's shirt"),
                         ("ff", "Two women kissing; she holds her girlfriend's face"),
                         ("mm", "two men in bed together, a woman's photo on the wall"),
                         ("ff", "a woman kisses her girlfriend"),
                         ("mm", ""),
                         ("mf", "two men kissing")):            # only ever towards a man & woman
            self.assertEqual(ai.who_seen(who, see), who, see)

    def test_closer_look_follows_its_own_words(self):
        answer = {"see": "A man and a woman lying in bed together.", "intimate": True,
                  "who": "two men", "clear": True}
        c = {"cat": "bed", "s": 122.0, "e": 149.0}
        with mock.patch.object(ai, "chat", lambda *a, **k: dict(answer)):
            ai.second_look([c], lambda c: ["AAAA"])
        self.assertEqual(c["verdict"]["who"], "mf")
        kiss = {"cat": "kiss", "s": 1.0, "e": 4.0}
        with mock.patch.object(ai, "chat", lambda *a, **k: {
                "see": "Two men kissing passionately", "kissing": True, "who": "two men",
                "level": "passionate", "clear": True}):
            ai.second_look([kiss], lambda c: ["AAAA"])
        self.assertEqual(kiss["verdict"]["who"], "mm")


class ConfirmedByTheCloud(unittest.TestCase):

    def test_relabelled_from_its_words(self):
        got = engine.couple_as_seen(
            ["Intimate scene · two men", "Sex scene"],
            [{"why": "Shirtless man and woman in bed, morning after hookup", "who": "n/a"}])
        self.assertEqual(got, ["Intimate scene · man & woman", "Sex scene"])

    def test_relabelled_from_its_who(self):
        got = engine.couple_as_seen(["Kiss · two women · passionate"],
                                    [{"why": "kissing on the couch", "who": "man & woman"}])
        self.assertEqual(got, ["Kiss · man & woman · passionate"])

    def test_a_same_sex_couple_stays(self):
        kinds = ["Kiss · two men · passionate"]
        self.assertEqual(engine.couple_as_seen(
            kinds, [{"why": "two men kissing", "who": "two men"}]), kinds)
        self.assertEqual(engine.couple_as_seen(kinds, [{"why": "kissing", "who": "n/a"}]), kinds)

    def test_other_kinds_untouched(self):
        kinds = ["Same-sex affection · two women", "Violence"]
        self.assertEqual(engine.couple_as_seen(
            kinds, [{"why": "a man and a woman hugging", "who": "man & woman"}]), kinds)


if __name__ == "__main__":
    unittest.main()
