"""Sharpening low-quality videos while they play (Play 1.0.90; the owner, 2026-11-30): a cartoon
and a live-action sharpener, off unless chosen. Nothing here starts the player, opens a window
or uses the graphics card: how it looks and whether it plays smoothly has to be seen."""
import ast
import json
import os
import unittest
from pathlib import Path
from unittest import mock

import support

import cvplay

REPO = Path(__file__).resolve().parent.parent


class Sharpen(unittest.TestCase):
    def started(self, **kw):
        video = support.SANDBOX / "Sample Show S01E01.mp4"
        video.write_bytes(b"")
        got = []

        class Proc:
            def __init__(self, cmd, env=None, **k):
                got.append((cmd, env))

            def poll(self):
                return 0
        with mock.patch.object(cvplay.subprocess, "Popen", Proc):
            cvplay.play([cvplay.entry(support.sample_review())], exe=Path("mpv.exe"), **kw)
        cvplay._playing.clear()
        return got[0]

    def test_off_unless_chosen(self):
        # nor one left over from outside
        with mock.patch.dict(os.environ, {cvplay.SHARPEN_ENV: "something.glsl"}):
            for kw in ({}, {"sharpen": None}, {"sharpen": "off"}, {"sharpen": "nonsense"}):
                cmd, env = self.started(**kw)
                self.assertNotIn(cvplay.SHARPEN_ENV, env)
                self.assertFalse([c for c in cmd if "glsl" in c])

    def test_the_one_chosen_is_given_to_the_script(self):
        for key, path in cvplay.SHARPENERS.items():
            self.assertEqual(self.started(sharpen=key)[1][cvplay.SHARPEN_ENV], str(path))

    def test_a_missing_file_still_plays(self):
        with mock.patch.dict(cvplay.SHARPENERS, {"live": REPO / "not here.glsl"}):
            self.assertNotIn(cvplay.SHARPEN_ENV, self.started(sharpen="live")[1])

    def test_both_files_go_out_with_their_licences(self):
        files = json.loads((REPO / "version.json").read_text("utf8"))["files"]
        for path, who in ((cvplay.SHARPENERS["cartoon"], "bloc97"),
                          (cvplay.SHARPENERS["live"], "Joao Chrisostomo")):
            self.assertIn(path.name, files)
            text = path.read_text("utf8")
            self.assertIn("MIT License", text)
            self.assertIn(who, text)
            self.assertIn("//!HOOK", text)

    def test_only_low_quality_videos(self):
        lua = cvplay.SCRIPT.read_text("utf8")
        self.assertIn(f'os.getenv("{cvplay.SHARPEN_ENV}")', lua)
        self.assertIn("TALLEST = 576", lua)

    def test_the_windows_choices(self):
        tree = ast.parse((REPO / "CleanView.pyw").read_text("utf8"))
        names = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                     and getattr(n.targets[0], "id", "") == "SHARPEN_NAMES")
        self.assertEqual(list(names), ["off", *cvplay.SHARPENERS])
        self.assertEqual(names["off"], "Off")


if __name__ == "__main__":
    unittest.main()
