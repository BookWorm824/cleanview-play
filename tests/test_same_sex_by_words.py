"""A man and a woman flirting called same-sex (1.18.201, 2026-12-14; the owner: "it mislablled
man and woman talking as same sex"). The readers are shown a man/woman guess for every voice;
when both guesses are wrong the small model calls a man and a woman "two women" (Free Willy's
"Speaker 49 (a woman) compliments Speaker 47 (a woman)"). A same-sex
find is now asked about once more from the words alone, and only an answer that quotes words
showing a man and a woman changes it."""
import unittest
from unittest import mock

import support  # noqa: F401
import cleanview as engine
import cleanview_ai as ai
import cleanview_claude as cc

NORA = [{"s": 740.0, "e": 742.0, "text": "Doctor, you have to see this."},
        {"s": 745.0, "e": 747.0, "text": "He's on his way, Nora."},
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
            (f,) = ai.romance_scenes(NORA, WOMEN)
        self.assertEqual(f["between"], "mf")
        self.assertEqual(engine.flirt_scenes([f]), [])
        self.assertTrue(asked)
        self.assertNotIn("woman's voice", asked[0])      # no voice guesses in that question

    def test_line_isnt_same_sex(self):
        chat, _ = fake({"between": "a man and a woman", "words": "handsome"})
        with mock.patch.object(ai, "chat", chat):
            found = ai.classify_dialogue(NORA, ["samesex"], genders=WOMEN)
        self.assertEqual(found, {})

    def test_the_line_keeps_its_other_kind(self):
        chat, _ = fake({"between": "a man and a woman", "words": "handsome"})

        def both(prompt, *a, schema=None, **k):
            if "flags" in (schema or {}).get("properties", {}):
                return {"flags": [{"line": 3, "type": "samesex", "words": "Hold on, handsome"},
                                  {"line": 3, "type": "flirt", "words": "Hold on, handsome"}]}
            return chat(prompt, *a, schema=schema, **k)
        with mock.patch.object(ai, "chat", both):
            found = ai.classify_dialogue(NORA, ["samesex", "flirt"], genders=WOMEN)
        self.assertEqual(found, {2: {"flirt"}})


class RealCouplesStay(unittest.TestCase):
    def test_cant_tell_keeps_it(self):
        chat, _ = fake({"between": "can't tell", "words": ""}, "I love you")
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(COUPLE, WOMEN)
        chat, _ = fake({"between": "can't tell", "words": ""})
        with mock.patch.object(ai, "chat", chat):
            found = ai.classify_dialogue(NORA, ["samesex"], genders=WOMEN)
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
        people = {"Nora": "woman"}
        self.assertTrue(ai._shows_who("Nora", people))
        self.assertTrue(ai._shows_who("Hold on, handsome", {}))
        self.assertTrue(ai._shows_who("He's on his way", {}))
        self.assertFalse(ai._shows_who("I love you", {}))

    def test_ai_trouble_changes_nothing(self):
        def chat(prompt, *a, schema=None, **k):
            if "words" in (schema or {}).get("properties", {}):
                raise RuntimeError("no answer")
            return fake({})[0](prompt, *a, schema=schema, **k)
        with mock.patch.object(ai, "chat", chat):
            (f,) = ai.romance_scenes(NORA, WOMEN)
        self.assertEqual(f["between"], "ff")


class DollIsAMan(unittest.TestCase):
    """The Resident S3E17's Doll E. Wood is a man performing in drag (1.18.202; 1.18.201 called
    him a woman, so his flirting with male doctors read as a man and a woman)."""

    def test_claude_told(self):
        text = " ".join(cc.TYPE_TEXT["samesex"].split())
        self.assertNotIn("Doll, a woman", text)
        self.assertIn("a man performing in drag", text)
        self.assertIn("IS samesex", text)
        self.assertIn("a man in drag is a man",
                      " ".join(cc.review_types({"samesex": True}).split()))


class CoupleScenes(unittest.TestCase):
    """S4E9 (1.18.202): a proven same-sex couple's scenes together go whole."""

    def test_review_told(self):
        said = " ".join(cc.review_types({"samesex": True}).split())
        self.assertIn("every scene where the two of them are together is removed whole", said)
        self.assertIn("samesex missed_scene", said)
        self.assertNotIn("Couples:", cc.review_types({"sexref": True}))

    def test_a_couple_scene_is_cut(self):
        st = {"dialogue": [{"s": 10.0 * i, "e": 10.0 * i + 3, "text": f"line {i}"}
                           for i in range(10)],
              "lines": [], "scenes": [], "mutes": [], "duration": 100.0, "opts": {}}
        items = {}
        engine.apply_review(st, (items, {}, [], [{"from": 2, "to": 5, "why": "the husbands "
                                                  "waiting together", "type": "samesex"}], ""))
        (sc,) = st["scenes"]
        self.assertEqual((sc["s"], sc["e"]), (19.0, 54.0))
        self.assertTrue(sc["cut"])
        self.assertEqual(sc["kind"][0], "Same-sex romance")


class ScrewupCounts(unittest.TestCase):
    """S4E9 (1.18.202): Claude's final review called "I wasn't a screwup" a false alarm (a
    failure, not "screw you"), which unticks it; she mutes it."""

    def test_review_told(self):
        import inspect
        src = " ".join(inspect.getsource(cc.review).split())
        self.assertIn("'screwup' meaning a mess or a failure", src.replace('" "', ""))


class ClaudeIsTold(unittest.TestCase):
    def test_handsome_rule(self):
        self.assertIn("handsome", cc.TYPE_TEXT["samesex"])
        self.assertIn("can't tell both are men", cc.TYPE_TEXT["samesex"])
        self.assertIn("a woman flirting with a man is never samesex",
                      cc.review_types({"samesex": True}))

if __name__ == "__main__":
    unittest.main()
