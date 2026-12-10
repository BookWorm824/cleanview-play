"""Asking a can't-tell scene again with the picture AI's thinking on: built, tried on the card
and left off (2026-12-10; it took 95 s a scene and lost real scenes). These keep the switch
working should it be tried again."""
import unittest

import support  # noqa: F401
import cleanview_ai as ai


class ThinkAgain(unittest.TestCase):
    def setUp(self):
        self.asked, self.old = [], (ai.chat, ai.VISION_MODEL, ai.THINK_AGAIN)
        ai.VISION_MODEL, ai.THINK_AGAIN = "qwen3.5:9b", True

    def tearDown(self):
        ai.chat, ai.VISION_MODEL, ai.THINK_AGAIN = self.old

    def look(self, answers):
        def chat(prompt, images=None, schema=None, timeout=300, model=None, most=None,
                 think=False):
            self.asked.append(think)
            return answers[len(self.asked) - 1]
        ai.chat = chat
        c = {"cat": "gore", "s": 1.0, "e": 9.0, "peak": 1.0, "who": {}, "frames": [2, 5]}
        ai.second_look([c], lambda _c: ["img"])
        return c["verdict"]

    def test_cant_tell_is_asked_again_thinking(self):
        v = self.look([{"see": "a dark car", "visible": ["blood"], "medical": False,
                        "clear": False},
                       {"see": "a charred body in a burned car",
                        "visible": ["a burned or charred body or body part"],
                        "medical": False, "clear": True}])
        self.assertEqual(self.asked, [False, True])
        self.assertTrue(v["keep"])
        self.assertEqual(v["level"], "gore")
        self.assertTrue(v.get("thought"))
        self.assertNotIn("unclear", v)

    def test_still_cant_tell_stays_unticked(self):
        unsure = {"see": "a dark car", "visible": ["blood"], "medical": False, "clear": False}
        v = self.look([unsure, unsure])
        self.assertEqual(self.asked, [False, True])
        self.assertTrue(v["unclear"])

    def test_clear_answers_asked_once(self):
        v = self.look([{"see": "a bloody wound on his arm", "visible": ["a bloody wound or cut"],
                        "medical": False, "clear": True}])
        self.assertEqual(self.asked, [False])
        self.assertEqual(v["level"], "graphic")

    def test_off_as_released(self):
        ai.THINK_AGAIN = self.old[2]
        self.assertFalse(ai.THINK_AGAIN)
        unsure = {"see": "a dark car", "visible": ["blood"], "medical": False, "clear": False}
        self.assertTrue(self.look([unsure])["unclear"])
        self.assertEqual(self.asked, [False])

    def test_thinking_only_on_the_question_that_asks_for_it(self):
        payload = {"model": "qwen3.5:9b", "think": True}
        try:
            ai._chat_now(payload, "qwen3.5:9b", 0.001)
        except Exception:
            pass
        self.assertTrue(payload["think"])
