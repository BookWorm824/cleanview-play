"""A copy without cleaning (1.18.189, 2026-12-10; the owner: "what if someone wants to convert to
the h265 withouut scanning and also gentle clean", then "lets build just a save and gentle
cleanup button"). Nothing is checked, cut or muted; the copy is only made smaller (H.265) or its
DVD picture cleaned up. Only the processor's encoders are tried here."""
import json
import time
import tkinter as tk
import unittest
from pathlib import Path

import support
import test_timing as T
from test_smaller import video_codec, X265

import cleanview as engine


def picture_size(path):
    r = engine.cl.run([engine.cl._tool("ffprobe"), "-v", "error", "-select_streams", "v:0",
                       "-show_entries", "stream=width,height", "-of", "json", str(path)],
                      capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]
    return s["width"], s["height"]


@T.needs_ffmpeg
class CopyOnly(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dvd = support.SANDBOX / "Copy Show S01E01.mp4"
        if not cls.dvd.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc2=size=720x480:rate=24000/1001:duration=4",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=4", "-c:v", "libx264",
                     "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.dvd)
        cls.hd = support.SANDBOX / "Copy Movie HD.mp4"
        if not cls.hd.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=24:duration=3",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=3", "-c:v", "libx264",
                     "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.hd)

    def copy(self, video, picture="off", size="regular", encoders=None):
        work = engine.copy_work(video)
        st = json.loads((work / "analysis.json").read_text(encoding="utf8"))
        self.assertEqual((st["scenes"], st["mutes"], st["lines"]), ([], [], []))
        out = support.SANDBOX / "copies out"
        return engine.render(work, out, [], lines=[], words=[], quiet=[], blurs=[],
                             encoders=encoders, picture=picture, size=size, copy_only=True,
                             log=lambda m: None)

    def test_smaller(self):
        res = self.copy(self.dvd, size="smaller", encoders=X265)
        out = Path(res["out"])
        self.assertEqual(out.name, "Copy Show S01E01 (smaller).mp4")
        self.assertEqual(video_codec(out)[0], "hevc")
        self.assertAlmostEqual(video_codec(out)[2], 4.0, delta=0.25)
        self.assertTrue(res["copy"])
        self.assertFalse((out.parent / "Reports").exists())      # nothing cleaned: no report

    def test_gentle_and_smaller(self):
        res = self.copy(self.dvd, picture="gentle", size="smaller", encoders=X265)
        out = Path(res["out"])
        self.assertEqual(out.name, "Copy Show S01E01 (cleaned up, smaller).mp4")
        self.assertEqual(picture_size(out)[1], 1080)

    def test_gentle(self):
        res = self.copy(self.dvd, picture="gentle", encoders=[engine.ENCODERS[-1]])
        self.assertEqual(Path(res["out"]).name, "Copy Show S01E01 (cleaned up).mp4")
        self.assertIn("gentle", res["note"])

    def test_nothing_to_change(self):
        with self.assertRaises(engine.VideoError) as err:
            self.copy(self.hd, picture="gentle")
        self.assertIn("HD already", str(err.exception))


class CopyPage(unittest.TestCase):
    """Step 4's button and the copy page (no saving here)."""

    @classmethod
    def setUpClass(cls):
        from test_ui import ui
        cls.ui = ui
        cls.real = (ui.App._check_update, ui.App._check_every_ai)
        ui.App._check_update = lambda self, manual=False: None
        ui.App._check_every_ai = lambda self: None
        try:
            cls.app = ui.App()
        except tk.TclError as ex:
            ui.App._check_update, ui.App._check_every_ai = cls.real
            raise unittest.SkipTest(f"no screen to draw on ({ex})")
        cls.app.update()

    @classmethod
    def tearDownClass(cls):
        try:
            cls.app.destroy()
        except tk.TclError:
            pass
        cls.ui.App._check_update, cls.ui.App._check_every_ai = cls.real

    def settle(self, until=lambda: True, secs=20):
        end = time.time() + secs
        while time.time() < end:
            self.app.update()
            if until():
                break
            time.sleep(0.02)
        self.app.update()

    def texts(self, w=None, out=None):
        w = w or self.app
        out = [] if out is None else out
        try:
            out.append(str(w.cget("text")))
        except tk.TclError:
            pass
        for c in w.winfo_children():
            self.texts(c, out)
        return out

    @unittest.skip("CleanView Play has no Save to step, so no Copy without cleaning card")
    @T.needs_ffmpeg
    def test_button_to_page(self):
        CopyOnly.setUpClass()
        app = self.app
        app.reset()
        app.videos = [str(CopyOnly.dvd)]
        app._go_step(4)
        self.settle()
        self.assertIn("Just want it smaller, or a cleaner picture?", self.texts())
        app.copy_without_cleaning()
        self.settle(lambda: app.page_name == "copy")
        self.assertEqual(app.page_name, "copy")
        said = " ".join(self.texts())
        self.assertIn("Copy Show S01E01.mp4", said)
        self.assertIn("Save copy", said)
        self.assertIn("Picture as it is", app.save_how_lbl.cget("text"))
        saved = []
        app.save = lambda: saved.append(1)
        real_info = self.ui.messagebox.showinfo
        told = []
        self.ui.messagebox.showinfo = lambda *a, **k: told.append(a)
        try:
            app._save_copy()                     # As it is + Regular: says what to choose
            self.assertTrue(told and "Choose Gentle clean-up or Smaller" in told[0][1])
            app.size_var.set("smaller")
            app._size_changed()
            app._save_copy()
        finally:
            self.ui.messagebox.showinfo = real_info
            del app.save
        self.assertEqual(saved, [1])
        app.size_var.set("regular")
        app._size_changed()
        app._copy_back()
        self.assertEqual(app.page_name, "setup")


if __name__ == "__main__":
    unittest.main()
