"""A man and a woman flirting called same-sex (1.18.201, 2026-12-14; the owner: "it mislablled
man and woman talking as same sex"). The readers are shown a man/woman guess for every voice;
when both guesses are wrong the small model calls a man and a woman "two women" (The Resident
S3E17: Doll to a male doctor, "Hold on, handsome", both voices guessed a woman's). A same-sex
find is now asked about once more from the words alone, and only an answer that quotes words
showing a man and a woman changes it."""
import unittest
from unittest import mock

import support  # noqa: F401
import cleanview as engine
import cleanview_ai as ai
import cleanview_claude as cc

DOLL = [{"s": 740.0, "e": 742.0, "text": "Doctor, you have to see this."},
        {"s": 745.0, "e": 747.0, "text": "He's on his way, Doll."},
        {"s": 749.0, "e": 750.5, "text": "Hold on, handsome."},
        {"s": 751.0, "e": 755.0, "text": "I will serenade you with Dolly's hit."}]
WOMEN = ["woman", "woman", "woman", "woman"]
COUPLE = [{"s": 1.0, "e": 2.0, "text": "Hi, babe! I thought you were in surgery."},
          {"s": 3.0, "e": 4.0, "text": "I just wanted to hear your voice."},
          {"s": 5.0, "e": 6.0, "text": "I love you."},
          {"s": 7.0, "e": 8.0, "text": "I love you, too."}]


def fake(words_answer, quote="handsome"):
    """The AI helper: finds same-sex flirting, then answers the words-only question."""
    asked = []

    def chat(prompt, *a, schema=None, **k):
        props = (schema or {}).get("properties", {})
        if "words" in props and "between" in props:
            asked.append(prompt)
            return words_answer
        if "quote" in props:
            return {"romance": True, "between": "two women", "lines": [3], "quote": quote,
                    "what": "Speaker 2 flirts with Speaker 1"}
        if "flags" in props:
            return {"flags": [{"line": 3, "type": "samesex", "words": "Hold on, handsome"}]}
        if "fits" in props:
            return {"fits": True}
        return {"romance": True, "between": "two women"}
    return chat, asked


class WordsSayManAndWoman(unittest.TestCase):
    def test_conversation_isnt_same_sex(self):
        chat, asked = fake({"between": "a man and a woman", "words": "Hold on, handsome."})
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(DOLL, WOMEN)
        self.assertEqual(f["between"], "mf")
        self.assertEqual(engine.flirt_scenes([f]), [])
        self.assertTrue(asked)
        self.assertNotIn("woman's voice", asked[0])      # no voice guesses in that question

    def test_line_isnt_same_sex(self):
        chat, _ = fake({"between": "a man and a woman", "words": "handsome"})
        with mock.patch.object(ai, "chat", chat):
            found = ai.classify_dialogue(DOLL, ["samesex"], genders=WOMEN)
        self.assertEqual(found, {})

    def test_the_line_keeps_its_other_kind(self):
        chat, _ = fake({"between": "a man and a woman", "words": "handsome"})

        def both(prompt, *a, schema=None, **k):
            if "flags" in (schema or {}).get("properties", {}):
                return {"flags": [{"line": 3, "type": "samesex", "words": "Hold on, handsome"},
                                  {"line": 3, "type": "flirt", "words": "Hold on, handsome"}]}
            return chat(prompt, *a, schema=schema, **k)
        with mock.patch.object(ai, "chat", both):
            found = ai.classify_dialogue(DOLL, ["samesex", "flirt"], genders=WOMEN)
        self.assertEqual(found, {2: {"flirt"}})


class RealCouplesStay(unittest.TestCase):
    def test_cant_tell_keeps_it(self):
        chat, _ = fake({"between": "can't tell", "words": ""}, "I love you")
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(COUPLE, WOMEN)
        chat, _ = fake({"between": "can't tell", "words": ""})
        with mock.patch.object(ai, "chat", chat):
            found = ai.classify_dialogue(DOLL, ["samesex"], genders=WOMEN)
        self.assertEqual(f["between"], "ff")
        self.assertEqual(found, {2: {"samesex"}})

    def test_a_guess_with_no_words_keeps_it(self):
        # small models lean to "a man and a woman" when they can't tell: it must quote words
        for words in ("", "I love you.", "They seem like a couple"):
            chat, _ = fake({"between": "a man and a woman", "words": words}, "I love you")
            with mock.patch.object(ai, "chat", chat):
                (f,) = ai.romance_scenes(COUPLE, WOMEN)
            self.assertEqual(f["between"], "ff", words)

    def test_words_say_two_women(self):
        chat, _ = fake({"between": "two women", "words": "her wife"}, "I love you")
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(COUPLE, WOMEN)
        self.assertEqual(f["between"], "ff")

    def test_a_name_she_was_told_counts(self):
        people = {"Doll": "woman"}
        self.assertTrue(ai._shows_who("Doll", people))
        self.assertTrue(ai._shows_who("Hold on, handsome", {}))
        self.assertTrue(ai._shows_who("He's on his way", {}))
        self.assertFalse(ai._shows_who("I love you", {}))

    def test_ai_trouble_changes_nothing(self):
        def chat(prompt, *a, schema=None, **k):
            if "words" in (schema or {}).get("properties", {}):
                raise RuntimeError("no answer")
            return fake({})[0](prompt, *a, schema=schema, **k)
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(DOLL, WOMEN)
        self.assertEqual(f["between"], "ff")


class ClaudeIsTold(unittest.TestCase):
    def test_handsome_rule(self):
        self.assertIn("handsome", cc.TYPE_TEXT["samesex"])
        self.assertIn("can't tell both are men", cc.TYPE_TEXT["samesex"])
        self.assertIn("a woman flirting with a man is never samesex",
                      cc.review_types({"samesex": True}))

if __name__ == "__main__":
    unittest.main()
