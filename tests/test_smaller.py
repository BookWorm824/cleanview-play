"""Smaller files when saving (1.18.186, 2026-12-10; the owner: "is it possible to add a
compression choice when saving a file on clean view to save disk space like hand brake does",
then "yes use regular save and add a compressed option smaller"). "Smaller" saves the picture
as H.265; "Regular" is as before. Only the processor's encoder is tried here."""
import json
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

import support
import test_timing as T

import cleanview as engine
import cvcore as cl

X265 = [engine.SMALL_ENCODERS[-1]]


def video_codec(path):
    r = cl.run([cl._tool("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries",
                "stream=codec_name,codec_tag_string:format=duration", "-of", "json", str(path)],
               capture_output=True, text=True)
    d = json.loads(r.stdout)
    return d["streams"][0]["codec_name"], d["streams"][0].get("codec_tag_string"), \
        float(d["format"]["duration"])


@T.needs_ffmpeg
class Saving(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dvd = support.SANDBOX / "Gummi S01E02 smaller.mp4"
        if not cls.dvd.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc2=size=320x240:rate=24000/1001:duration=6",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=6", "-c:v", "libx264",
                     "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.dvd)
        cls.hevc = support.SANDBOX / "Gummi S01E03 smaller hevc.mp4"
        if not cls.hevc.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc2=size=320x240:rate=24000/1001:duration=4",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=4", "-c:v", "libx265",
                     "-x265-params", "log-level=error", "-tag:v", "hvc1", "-pix_fmt", "yuv420p",
                     "-c:a", "aac", "-shortest", cls.hevc)

    def render(self, video, size, cuts=(), encoders=None, picture="off"):
        work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        info = engine.probe(video)
        st = {"path": str(video), "info": info, "duration": info["duration"],
              "groups": [], "scenes": [], "lines": [], "notes": [], "mutes": [],
              "cues": [{"s": 1.0, "e": 2.0, "text": "Hello there."}]}
        (work / "analysis.json").write_text(json.dumps(st))
        res = engine.render(work, work / "Clean", list(cuts), lines=[], words=None,
                            encoders=encoders, log=lambda m: None, picture=picture, size=size)
        rep = (work / "Clean" / "Reports" /
               f"{engine.clean_stem(video.stem)} - CleanView report.txt").read_text("utf8")
        return Path(res["out"]), rep

    def test_smaller_is_h265(self):
        out, rep = self.render(self.dvd, "smaller", encoders=X265)
        codec, tag, dur = video_codec(out)
        self.assertEqual((codec, tag), ("hevc", "hvc1"))
        self.assertAlmostEqual(dur, 6.0, delta=0.25)
        self.assertIn("Saved the smaller way", rep)

    def test_smaller_than_regular(self):
        reg, _ = self.render(self.dvd, "regular", cuts=[{"s": 2.0, "e": 3.0}],
                             encoders=[engine.ENCODERS[-1]])
        small, _ = self.render(self.dvd, "smaller", cuts=[{"s": 2.0, "e": 3.0}], encoders=X265)
        self.assertEqual(video_codec(reg)[0], "h264")
        self.assertLess(small.stat().st_size, reg.stat().st_size)
        self.assertAlmostEqual(video_codec(small)[2], 5.0, delta=0.25)

    def test_regular_without_cuts_copies(self):
        out, rep = self.render(self.dvd, "regular")
        self.assertEqual(video_codec(out)[0], "h264")
        self.assertNotIn("smaller way", rep)

    def test_already_h265_kept(self):
        with mock.patch.object(engine, "working_encoders",
                               side_effect=AssertionError("nothing to encode")):
            out, rep = self.render(self.hevc, "smaller")
        self.assertEqual(video_codec(out)[0], "hevc")
        self.assertIn("already saved the small way", rep)

    def test_usual_encoders_swapped_for_h265(self):
        asked = []

        def working(smaller=False):
            asked.append(smaller)
            return X265 if smaller else [engine.ENCODERS[-1]]
        with mock.patch.object(engine, "working_encoders", working):
            out, _ = self.render(self.dvd, "smaller", encoders=[engine.ENCODERS[-1]])
        self.assertEqual(asked, [True])
        self.assertEqual(video_codec(out)[0], "hevc")

    def test_gentle_and_smaller(self):
        out, rep = self.render(self.dvd, "smaller", encoders=X265, picture="gentle")
        self.assertEqual(video_codec(out)[0], "hevc")
        self.assertIn("gentle clean-up", rep)
        self.assertIn("Saved the smaller way", rep)


class Settings(unittest.TestCase):

    def test_size_mode(self):
        self.assertEqual(engine.size_mode("smaller"), "smaller")
        for v in (None, "", "regular", "smallest", 3):
            self.assertEqual(engine.size_mode(v), "regular")

    def test_every_small_encoder_has_a_bigger_picture_rate(self):
        self.assertEqual(set(engine.SMALL_BIG_ARGS), engine.SMALL_NAMES)
        self.assertEqual(engine.SMALL_ENCODERS[-1][0], "libx265")   # always there, last

    def test_estimate(self):
        reg = engine.clean_size(__file__, 1380, 60, 720, 480)
        small = engine.clean_size(__file__, 1380, 60, 720, 480, smaller=True)
        self.assertAlmostEqual(small / reg, engine.SMALLER_SHARE, delta=0.01)
        self.assertLess(engine.clean_size(__file__, 3600, 0, 1440, 1080, remade=True,
                                          smaller=True),
                        engine.clean_size(__file__, 3600, 0, 1440, 1080, remade=True))

    def test_not_part_of_a_scan(self):
        self.assertNotIn("size", engine.DEFAULTS)                     # a saved scan still counts


class ChosenWhenSaving(unittest.TestCase):
    """Read on the window's thread when Save is pressed, passed to every save."""

    def test_passed_to_render(self):
        import test_ui
        ui = test_ui.ui
        win = types.SimpleNamespace(
            jobs=[{"video": "a.mp4", "work": "w", "analysis": {"x": 1}, "cuts": []}],
            outdir="out", cancel_flag=False, run=0, _save_failures=[], started=[],
            q=types.SimpleNamespace(put=lambda m: None),
            size_var=types.SimpleNamespace(get=lambda: "smaller"),
            picture_var=types.SimpleNamespace(get=lambda: "off"))
        win._picture_mode = ui.App._picture_mode.__get__(win)
        win._size_mode = ui.App._size_mode.__get__(win)
        win.show_working = lambda *a: None
        win._start_work = lambda target: win.started.append(target)
        win._render_thread = object()
        ui.App.save(win)
        self.assertEqual(win._save_size, "smaller")
        asked, checked = [], []
        with mock.patch.object(ui.engine, "render",
                               lambda *a, **k: asked.append(k["size"]) or {"out": "x"}), \
                mock.patch.object(ui.engine, "working_encoders",
                                  lambda smaller=False: checked.append(smaller) or X265):
            t = threading.Thread(target=ui.App._render_now, args=(win, 0))
            t.start()
            t.join(10)
        self.assertEqual(asked, ["smaller"])
        self.assertEqual(checked, [True])


if __name__ == "__main__":
    unittest.main()
