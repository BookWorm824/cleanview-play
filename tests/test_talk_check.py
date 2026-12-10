"""Qwen 3.5 reads the dialogue, with less strict wording and the conversation checks (1.18.186,
2026-12-10; the owner: "Qwen 3.5 for dialogue", "can we change the wording for 3.5", "Yes, test
it", "Fix it, test again", "can we make it better still", "Offer them unticked", "Thorough +
words"). On 8 episodes Claude had read, the AI helper caught 100 of the 289 lines Claude muted
(12 before). What only the conversation checks find is offered unticked; every answer is capped
so a model that keeps writing can't hold the graphics card (two ran 15 and 27 minutes)."""
import inspect
import json
import unittest
from unittest import mock

import support  # noqa: F401  (sets up the sandbox first)
import cleanview as engine
import cleanview_ai as ai
import cvcore as cl


def said(texts, gap=1.0):
    out, t = [], 0.0
    for x in texts:
        out.append({"s": t, "e": t + 2.0, "text": x})
        t += 2.0 + gap
    return out


AFFAIR = said(["So where were you on Tuesday night?",
               "Look, it's not what you think.",
               "I was with Karen. We've been seeing each other for months.",
               "Does your wife know?",
               "No. Please don't tell her.",
               "We'll need her address."])


class FakeChat:
    """Stands in for ai.chat: answers by the kind of question, and keeps what it was asked."""

    def __init__(self, talks=(), lines=(), fits=True):
        self.talks, self.lines, self.fits, self.asked = list(talks), list(lines), fits, []

    def __call__(self, prompt, images=None, schema=None, timeout=300, model=None, most=None):
        self.asked.append({"prompt": prompt, "most": most, "schema": schema})
        props = (schema or {}).get("properties", {})
        if "talks" in props:
            return {"talks": self.talks}
        if "lines" in props and "kind" in json.dumps(schema):
            kind = props["lines"]["items"]["properties"]["kind"]["enum"][0]
            return {"lines": [x for x in self.lines if x["kind"] == kind]}
        if "fits" in props:
            return {"fits": self.fits(prompt) if callable(self.fits) else self.fits}
        return {}


class TalkCheck(unittest.TestCase):

    def test_affair_stretch_found_with_a_quote_in_it(self):
        fake = FakeChat(talks=[{"about": "affair", "from": 3, "to": 5,
                                "words": "been seeing each other"}])
        with mock.patch.object(ai, "chat", fake):
            got = ai.talk_check(AFFAIR, ["casual"])
        self.assertEqual(got, {2: {"casual"}, 3: {"casual"}, 4: {"casual"}})

    def test_a_quote_not_in_the_stretch_is_a_guess(self):
        fake = FakeChat(talks=[{"about": "affair", "from": 3, "to": 5,
                                "words": "she slept with the pool boy"}])
        with mock.patch.object(ai, "chat", fake):
            self.assertEqual(ai.talk_check(AFFAIR, ["casual"]), {})

    def test_the_second_question_must_agree(self):
        fake = FakeChat(talks=[{"about": "affair", "from": 3, "to": 5,
                                "words": "been seeing each other"}], fits=False)
        with mock.patch.object(ai, "chat", fake):
            self.assertEqual(ai.talk_check(AFFAIR, ["casual"]), {})

    def test_only_the_topics_ticked_are_asked(self):
        fake = FakeChat(talks=[{"about": "affair", "from": 3, "to": 5,
                                "words": "been seeing each other"}])
        with mock.patch.object(ai, "chat", fake):
            self.assertEqual(ai.talk_check(AFFAIR, ["samesex"]), {})
        self.assertEqual(fake.asked, [])

    def test_case_talk_stretch_skipped(self):
        case = said(["So you're saying she was raped?", "It could have been a rape,",
                     "but my best guess is she knew the guy."])
        fake = FakeChat(talks=[{"about": "sex", "from": 1, "to": 3,
                                "words": "she was raped"}])
        with mock.patch.object(ai, "chat", fake):
            got = ai.talk_check(case, ["sexref"], skip_stretch=lambda k, t: "rape" in t)
        self.assertEqual(got, {})

    def test_each_line_kind_asked_on_its_own(self):
        # asked about several kinds at once, Qwen 3.5 found none of Gummi Bears' name-calling
        lines = said(["Face it, small fry!", "You're too weak to be one of the king's men!",
                      "I'll be a knight.", "You'll see."])
        fake = FakeChat(lines=[{"kind": "bullying", "line": 2,
                                "words": "You're too weak to be one"}])
        with mock.patch.object(ai, "chat", fake):
            got = ai.talk_check(lines, ["crude", "bullying", "flirt"])
        self.assertEqual(got, {1: {"bullying"}})
        kinds = [q["schema"]["properties"]["lines"]["items"]["properties"]["kind"]["enum"]
                 for q in fake.asked if "lines" in (q["schema"] or {}).get("properties", {})]
        self.assertEqual(kinds, [["crude"], ["bullying"], ["flirting"]])

    def test_every_answer_is_capped(self):
        fake = FakeChat(talks=[{"about": "affair", "from": 3, "to": 5,
                                "words": "been seeing each other"}],
                        lines=[{"kind": "sexual", "line": 3, "words": "seeing each other"}])
        with mock.patch.object(ai, "chat", fake):
            ai.talk_check(AFFAIR, ["casual", "sexref"])
        self.assertTrue(fake.asked)
        self.assertTrue(all(q["most"] for q in fake.asked), fake.asked)


class OfferedUnticked(unittest.TestCase):

    def run_find(self, talk, classify=None, o=None):
        o = engine.full_opts(dict({"casual": True, "sexref": False, "crude": False,
                                   "bullying": False, "flirt": False, "samesex": False},
                                  **(o or {})))
        with mock.patch.object(ai, "classify_dialogue", lambda *a, **k: dict(classify or {})), \
                mock.patch.object(ai, "sexual_talk", lambda *a, **k: set()), \
                mock.patch.object(ai, "talk_check", lambda *a, **k: dict(talk)):
            out, how = engine.find_lines(AFFAIR, o, True)
        return {l["idx"]: l for l in out}

    def test_only_the_checks_found_it_unticked(self):
        got = self.run_find({2: {"casual"}, 3: {"casual"}})
        self.assertFalse(got[2]["mute"])
        self.assertEqual(got[2]["hint"], engine.TALK_UNTICKED)
        self.assertFalse(got[3]["mute"])

    def test_the_reader_found_it_too_ticked(self):
        got = self.run_find({2: {"casual"}, 3: {"casual"}}, classify={2: {"casual"}})
        self.assertTrue(got[2]["mute"])
        self.assertNotIn("hint", got[2])
        self.assertFalse(got[3]["mute"])

    def test_case_talk_is_told_to_skip(self):
        seen = {}

        def talk_check(lines, wanted, progress=None, cancel=None, skip_stretch=None):
            seen["skip"] = skip_stretch
            return {}
        o = engine.full_opts({"sexref": True, "forensic": False})
        with mock.patch.object(ai, "classify_dialogue", lambda *a, **k: {}), \
                mock.patch.object(ai, "sexual_talk", lambda *a, **k: set()), \
                mock.patch.object(ai, "talk_check", talk_check):
            engine.find_lines(AFFAIR, o, True)
        self.assertTrue(seen["skip"]("sexref", "So you're saying she was raped?"))
        self.assertFalse(seen["skip"]("sexref", "He paid her for sex."))
        self.assertFalse(seen["skip"]("casual", "So you're saying she was raped?"))

    def test_not_run_when_claude_read_it(self):
        called = []
        o = engine.full_opts({"casual": True})
        with mock.patch.object(ai, "talk_check", lambda *a, **k: called.append(1) or {}):
            engine.find_lines(AFFAIR, o, True, claude_found={})
        self.assertEqual(called, [])


class ReaderAndModel(unittest.TestCase):

    def test_qwen35_reads_the_dialogue_first(self):
        self.assertEqual([m for m in ai.TEXT_MODELS if m != support_env()][:2],
                         ["qwen3.5:9b", "qwen3:8b"])

    def test_less_strict_wording(self):
        src = inspect.getsource(ai.classify_dialogue).split('"""')[2]    # past the docstring
        self.assertNotIn("must NOT be flagged", src)
        self.assertNotIn("not sure, do not flag it", src)
        self.assertIn("Flag every line that fits", src)
        self.assertIn("Include jokes, innuendo and double meanings", src)

    def test_most_goes_to_ollama(self):
        sent = []

        def fake_now(payload, model, timeout):
            sent.append(payload)
            return {"fits": True}
        with mock.patch.object(ai, "_chat_now", fake_now), \
                mock.patch.object(ai, "_saved_answer", lambda k: None), \
                mock.patch.object(ai, "_save_answer", lambda k, a: None):
            ai.chat("Is this fine?", schema={"type": "object"}, most=20)
            ai.chat("Is this fine?", schema={"type": "object"})
        self.assertEqual(sent[0]["options"]["num_predict"], 20)
        self.assertNotIn("num_predict", sent[1]["options"])


def support_env():
    import os
    return os.environ.get("CLEANVIEW_TEXT_MODEL")


class NameCalling(unittest.TestCase):
    """Gummi Bears' name-calling on the rude-words list (1.18.186)."""

    def found(self, text):
        toks = [cl.norm(w) for w in text.split()]
        return [" ".join(toks[a:b]) for a, b, _ in cl.find_language(toks, ["rude"])]

    def test_caught(self):
        for text, want in (("Make your wish, Pip Squeak.", ["pip squeak"]),
                           ("So, fat one, you would eat gifts left for me!", ["fat one"]),
                           ("You little shrimp. I'm gonna crush you.", ["little shrimp"]),
                           ("Small fry.", ["small fry"]),
                           ("Come on, you big bully.", ["you big bully"]),
                           ("Come out and fight like a man, you puny pipsqueak page!",
                            ["puny", "pipsqueak"])):
            self.assertEqual(self.found(text), want, text)

    def test_left_alone(self):
        for text in ("My kung pao shrimp has made grown men weep,",
                     "to stay away from the shrimp puffs.",
                     "Oh, it's that bully Unwin.",
                     "I've decided we will not let a bully destroy us"):
            self.assertEqual(self.found(text), [], text)


if __name__ == "__main__":
    unittest.main()
