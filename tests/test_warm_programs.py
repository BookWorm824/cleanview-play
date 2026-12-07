"""The helper programs started once, hidden, as CleanView opens (Play 1.0.98). On the owner's
laptop the first video after opening CleanView took about 30 s (opening.txt): reading the video,
starting the player and the listening's first sound each took 12.5 s, the first time each
program ran; a second video took about 4 s."""
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import support

import cvplay

REPO = Path(__file__).resolve().parent.parent


class Warm(unittest.TestCase):
    def setUp(self):
        self.saved = dict(cvplay._warm)
        cvplay._warm.update(when=None, took={})

    def tearDown(self):
        cvplay._warm.clear()
        cvplay._warm.update(self.saved)

    def run_warm(self, have_player=True):
        got = []

        def fake_run(cmd, **kw):
            got.append((cmd, kw))

        exe = Path("C:/x/mpv.exe") if have_player else None
        with mock.patch.object(cvplay.subprocess, "run", fake_run), \
                mock.patch.object(cvplay, "player", lambda: exe), \
                mock.patch.object(cvplay.engine.cl, "_tool", lambda n: f"C:/x/{n}.exe"):
            cvplay.warm_programs()
            for t in [t for t in threading.enumerate() if t.name.startswith("warm ")]:
                t.join(5)
        return got

    def test_each_started_once_hidden(self):
        got = self.run_warm()
        names = sorted(Path(c[0]).stem for c, _ in got)
        self.assertEqual(names, ["ffmpeg", "ffprobe", "mpv"])
        for cmd, kw in got:
            self.assertEqual(kw["creationflags"], 0x08000000)       # no window
            self.assertTrue(any(a in cmd for a in ("-version", "--version")))
        self.assertIn("--no-config", next(c for c, _ in got if Path(c[0]).stem == "mpv"))
        said = cvplay.warm_said()
        self.assertTrue(said.startswith("programs started early: "), said)
        for name in ("ffprobe", "ffmpeg", "player"):
            self.assertIn(name, said)

    def test_not_again_soon(self):
        self.assertEqual(len(self.run_warm()), 3)
        self.assertEqual(self.run_warm(), [])
        cvplay._warm["when"] = time.monotonic() - cvplay.WARM_AGAIN - 1
        self.assertEqual(len(self.run_warm()), 3)

    def test_no_player_yet(self):
        got = self.run_warm(have_player=False)
        self.assertEqual(sorted(Path(c[0]).stem for c, _ in got), ["ffmpeg", "ffprobe"])

    def test_said_before_and_while_starting(self):
        self.assertEqual(cvplay.warm_said(), "programs not started early")
        cvplay._warm.update(when=time.monotonic(), took={"ffprobe": None, "ffmpeg": 12.4,
                                                          "player": "failed (OSError)"})
        self.assertEqual(cvplay.warm_said(), "programs started early: ffprobe still starting, "
                         "ffmpeg 12.4 s, player failed (OSError)")

    def test_a_failure_is_noted_not_raised(self):
        def boom(cmd, **kw):
            raise OSError("blocked")
        with mock.patch.object(cvplay.subprocess, "run", boom), \
                mock.patch.object(cvplay, "player", lambda: None), \
                mock.patch.object(cvplay.engine.cl, "_tool", lambda n: f"C:/x/{n}.exe"):
            cvplay.warm_programs()
            for t in [t for t in threading.enumerate() if t.name.startswith("warm ")]:
                t.join(5)
        self.assertIn("ffprobe failed (OSError)", cvplay.warm_said())

    def test_the_window_starts_them(self):
        src = (REPO / "CleanView.pyw").read_text(encoding="utf8")
        self.assertIn("self._warm_id = self.after(1500, self._warm_programs)", src)
        self.assertIn("cvplay.warm_said()", src)
        picker = src.index('title="Choose what to watch"')
        self.assertIn("self._warm_programs()", src[picker - 800:picker])


if __name__ == "__main__":
    unittest.main()
