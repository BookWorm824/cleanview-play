"""The old picture models are taken off the PC once Qwen 3.5 has answered (1.18.185,
2026-12-08; the owner: "can we just replace the old model off peoples pc on update"). Never
one another CleanView install here still asks for first (CleanView Play has its own copy),
never before the new one has answered, and never in the tests (support.py), which talk to the
real Ollama on this PC. Everything here is a stand-in: no model is touched."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  (sets up the sandbox first)
import cleanview_ai as ai

NEW = "qwen3.5:9b"


class Removed(unittest.TestCase):
    def setUp(self):
        self.home = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        self.deleted = []
        env = {"LOCALAPPDATA": str(self.home)}
        self.patches = [mock.patch.dict(os.environ, env),
                        mock.patch.object(ai, "VISION_MODEL", NEW),
                        mock.patch.object(ai, "APP_DATA", self.home / "CleanView"),
                        mock.patch.object(ai.urllib.request, "urlopen", self.urlopen)]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)
        os.environ.pop("CLEANVIEW_KEEP_OLD_MODELS", None)
        os.environ.pop("CLEANVIEW_VISION_MODEL", None)

    def urlopen(self, req, timeout=None):
        self.assertEqual(req.get_method(), "DELETE")
        self.assertTrue(req.full_url.endswith("/api/delete"))
        self.deleted.append(json.loads(req.data)["model"])
        return mock.MagicMock()

    def remove(self, have):
        with mock.patch.object(ai, "_installed", lambda: set(have)):
            return ai.remove_old_pictures()

    def other_install(self, first):
        app = self.home / "CleanView Play" / "app"
        app.mkdir(parents=True)
        (app / "cleanview_ai.py").write_text(
            'VISION_MODELS = [m for m in (os.environ.get("CLEANVIEW_VISION_MODEL"), '
            f'"{first}",\n                             "qwen3-vl:8b", "qwen2.5vl:7b") if m]\n')

    def test_the_old_ones_go_once_the_new_one_is_there(self):
        gone = self.remove({NEW, "qwen3-vl:8b-instruct", "qwen3-vl:8b", "qwen3:8b",
                            "qwen3.5:4b", "gemma3:4b"})
        self.assertEqual(gone, ["qwen3-vl:8b-instruct", "qwen3-vl:8b"])
        self.assertEqual(self.deleted, ["qwen3-vl:8b-instruct", "qwen3-vl:8b"])
        log = (self.home / "CleanView" / "old_models_removed.txt").read_text()
        self.assertIn("removed qwen3-vl:8b-instruct, qwen3-vl:8b", log)

    def test_nothing_else_is_touched(self):
        self.remove({NEW, "qwen3:8b", "qwen3.5:4b", "qwen3-vl:4b-instruct", "llama3:8b"})
        self.assertEqual(self.deleted, [])                 # the dialogue model, others' models

    def test_kept_until_the_new_one_is_installed(self):
        self.remove({"qwen3-vl:8b-instruct", "qwen3:8b"})
        self.assertEqual(self.deleted, [])

    def test_kept_while_play_still_asks_for_it(self):
        self.other_install("qwen3-vl:8b-instruct")
        self.remove({NEW, "qwen3-vl:8b-instruct", "qwen3-vl:8b"})
        self.assertEqual(self.deleted, ["qwen3-vl:8b"])    # Play only wants its first

    def test_gone_once_play_has_the_new_one_too(self):
        self.other_install(NEW)
        self.remove({NEW, "qwen3-vl:8b-instruct"})
        self.assertEqual(self.deleted, ["qwen3-vl:8b-instruct"])

    def test_not_when_a_model_is_forced(self):
        with mock.patch.dict(os.environ, {"CLEANVIEW_VISION_MODEL": "qwen3-vl:8b-instruct"}):
            self.remove({NEW, "qwen3-vl:8b-instruct"})
        self.assertEqual(self.deleted, [])

    def test_not_while_an_older_one_is_in_use(self):
        with mock.patch.object(ai, "VISION_MODEL", "qwen3-vl:8b-instruct"):
            self.remove({NEW, "qwen3-vl:8b-instruct"})
        self.assertEqual(self.deleted, [])

    def test_never_in_the_tests(self):
        with mock.patch.dict(os.environ, {"CLEANVIEW_KEEP_OLD_MODELS": "1"}):
            self.remove({NEW, "qwen3-vl:8b-instruct"})
        self.assertEqual(self.deleted, [])


class AfterAnAnswer(unittest.TestCase):
    """Only a real picture answer from the new model starts it, once."""

    def setUp(self):
        p = mock.patch.object(ai, "_tidied", False)
        p.start()
        self.addCleanup(p.stop)
        self.started = []
        t = mock.patch.object(ai.threading, "Thread",
                              lambda target, daemon=None: mock.MagicMock(
                                  start=lambda: self.started.append(target)))
        t.start()
        self.addCleanup(t.stop)

    def test_once_after_the_new_models_picture_answer(self):
        ai._tidy_after_answer(NEW, ["AAAA"])
        ai._tidy_after_answer(NEW, ["BBBB"])
        self.assertEqual(self.started, [ai.remove_old_pictures])

    def test_not_after_dialogue_or_an_old_model(self):
        ai._tidy_after_answer(NEW, None)
        ai._tidy_after_answer("qwen3-vl:8b-instruct", ["AAAA"])
        self.assertEqual(self.started, [])

    def test_chat_starts_it_after_an_answer(self):
        with mock.patch.object(ai, "_saved_answer", lambda k: None), \
                mock.patch.object(ai, "_save_answer", lambda k, a: None), \
                mock.patch.object(ai, "_chat_now", lambda p, m, t: {"ok": True}), \
                mock.patch.object(ai, "VISION_MODEL", NEW):
            ai.chat("Is there blood?", images=["AAAA"])
        self.assertEqual(self.started, [ai.remove_old_pictures])

    def test_not_when_asking_fails(self):
        def fails(p, m, t):
            raise TimeoutError
        with mock.patch.object(ai, "_saved_answer", lambda k: None), \
                mock.patch.object(ai, "_chat_now", fails), \
                mock.patch.object(ai, "VISION_MODEL", NEW):
            with self.assertRaises(TimeoutError):
                ai.chat("Is there blood?", images=["AAAA"])
        self.assertEqual(self.started, [])


if __name__ == "__main__":
    unittest.main()
