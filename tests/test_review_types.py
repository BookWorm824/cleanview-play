"""A line or scene the final review adds says which filter it's for (1.18.194, 2026-12-10; the
owner, of a woman's love letter to a woman shown only as "Found by AI": "you need to mark
things like this better ... this is 2 woman and its not flagged that way")."""
import unittest
from unittest import mock

import support  # noqa: F401
import cleanview as engine
import cleanview_claude as cc


def scan():
    text = ["Hello there.", "Don't hate me, Riley. You exist inside me.",
            "I watch you when you sleep,", "They knew Cheryl had an obsession with Riley.",
            "See you tomorrow.", "Nice hat, handsome.", "You too."]
    lines = [{"s": 10.0 * n, "e": 10.0 * n + 3, "text": t} for n, t in enumerate(text)]
    return {"dialogue": lines, "lines": [], "mutes": [], "scenes": [], "duration": 100.0,
            "opts": {"samesex": True, "flirt": True}, "groups": []}


class ReviewTypes(unittest.TestCase):
    def ask(self, st, answer):
        with mock.patch.object(cc, "ask", return_value=(answer, None)) as ask:
            result = cc.review(st, "- same-sex relationships")
        return result, ask.call_args[0][0]

    def test_the_filter_is_asked_for_and_kept(self):
        st = scan()
        result, prompt = self.ask(st, {
            "decisions": [], "summary": "",
            "missed_lines": [{"line": 2, "type": "samesex", "why": "a woman's love letter to "
                              "a woman"},
                             {"line": 3, "type": "Samesex (romance)", "why": "the same letter"},
                             {"line": 4, "type": "something else", "why": "her obsession"}],
            "missed_scenes": [{"from_line": 6, "to_line": 7, "type": "flirt",
                               "why": "flirting"}]})
        self.assertIn("samesex (romance, attraction", prompt)
        self.assertIn("who it's between", prompt)
        self.assertNotIn("crude (", prompt)                 # only the filters ticked
        engine.apply_review(st, result)
        by_text = {l["text"]: l for l in st["lines"]}
        letter = by_text["Don't hate me, Riley. You exist inside me."]
        self.assertEqual(letter["types"], ["samesex", "claude"])
        self.assertTrue(letter["mute"])
        self.assertEqual(by_text["I watch you when you sleep,"]["types"], ["samesex", "claude"])
        self.assertEqual(by_text["They knew Cheryl had an obsession with Riley."]["types"],
                         ["claude"])
        self.assertEqual(st["scenes"][0]["kind"], ["Flirting", "Found by AI"])
        self.assertTrue(any(k.startswith(engine.DIALOGUE_KINDS) for k in st["scenes"][0]["kind"]))

    def test_same_sex_scene(self):
        self.assertEqual(engine.review_scene_kind("samesex"),
                         ["Same-sex romance", "Found by AI"])
        self.assertEqual(engine.review_scene_kind(""), ["Found by AI"])
        self.assertEqual(engine.review_scene_kind("other"), ["Found by AI"])

    def test_older_answers_still_apply(self):
        st = scan()
        engine.apply_review(st, ({}, {}, [(1, "a love letter", "")], [
            {"from": 5, "to": 6, "why": "flirting"}], ""))
        self.assertEqual(st["lines"][0]["types"], ["claude"])
        self.assertEqual(st["scenes"][0]["kind"], ["Found by AI"])

    def test_every_type_is_a_dialogue_filter(self):
        self.assertEqual(set(cc.REVIEW_TYPES), set(engine.LINE_KINDS))
        for k in cc.REVIEW_TYPES:
            self.assertIn(k, engine.LINE_LABEL)
