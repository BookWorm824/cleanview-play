"""A bigger, sharper picture when saving (1.18.178, 2026-11-28; the owner: "is it possible to
include resolution upscaling", then "im thinking we have the gentle clean as option 1 and give
the ai texture as option 2 with tags saying how long approximately", and "inckude the ai texture
in all new update downloads"). Gentle: ffmpeg's own filters as the clean copy is made. AI:
Real-ESRGAN on the saved clean copy, a piece at a time, its sound and subtitles put back. Only a
DVD-quality picture is changed; a failure keeps the clean copy as it was."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support
import test_timing as T

import cleanview as engine
import cvcore as cl
import cvupscale as up

REPO = Path(__file__).resolve().parent.parent


def streams(path):
    r = cl.run([cl._tool("ffprobe"), "-v", "error", "-show_entries",
                "stream=codec_type,width,height,nb_frames:stream_disposition=default:"
                "format=duration", "-of", "json", str(path)], capture_output=True, text=True)
    return json.loads(r.stdout)


class Sizes(unittest.TestCase):
    def test_as_shown(self):
        self.assertEqual(up.size_for(720, 480, 32 / 27), (1920, 1080))   # a 16:9 DVD
        self.assertEqual(up.size_for(720, 480, 8 / 9), (1440, 1080))     # a 4:3 DVD
        self.assertEqual(up.size_for(640, 480), (1440, 1080))            # Gummi Bears
        self.assertEqual(up.size_for(853, 480), (1920, 1080))

    def test_only_dvd_quality(self):
        self.assertTrue(up.wanted({"width": 720, "height": 480}))
        self.assertTrue(up.wanted({"width": 720, "height": 576}))
        self.assertFalse(up.wanted({"width": 1280, "height": 720}))
        self.assertFalse(up.wanted({"width": 1920, "height": 1080}))
        self.assertFalse(up.wanted({}))

    def test_tags(self):
        self.assertEqual(up.tag("off"), "")
        self.assertEqual(up.tag("gentle"), "adds about 12 min for each hour of video")
        self.assertEqual(up.tag("ai"), "adds about 2 hours for each hour of video")
        self.assertEqual(up.tag("ai", 22 * 60), "adds about 44 min")
        self.assertEqual(up._say_minutes(90 * 60), "1 ½ hours")
        self.assertEqual(up._say_minutes(60 * 60), "1 hour")
        self.assertEqual(up.mode_of("fable"), "off")

    def test_the_bigger_picture_has_its_own_rate(self):
        for name, args in engine.ENCODERS:
            big = up.big_args(name, args)
            self.assertIn("-maxrate", big, name)
            self.assertIn("6M", big, name)
        self.assertEqual(up.big_args("h264_other", ["-x"]), ["-x"])

    def test_gentle_filters(self):
        self.assertEqual(up.gentle_filters(720, 480, 32 / 27),
                         [up.GENTLE_FILTERS, "scale=1920:1080:flags=lanczos", "setsar=1",
                          up.GENTLE_SHARPEN])


class ComesWithTheUpdate(unittest.TestCase):
    def test_gentle_only_for_now(self):
        """The owner, 2026-12-05: "Gentle option only". The AI way's files aren't shipped and
        it isn't offered, even if "ai" were saved in the settings."""
        names = json.loads((REPO / "version.json").read_text("utf8"))["files"]
        self.assertIn("cvupscale.py", names)
        for n in up.SHIPPED:
            self.assertNotIn(n, names)
        self.assertEqual(up.OFFERED, ("off", "gentle"))
        self.assertEqual([up.offered(v) for v in ("off", "gentle", "ai", None, "x")],
                         ["off", "gentle", "off", "off", "off"])
        import test_ui
        self.assertEqual([v for v, _ in test_ui.ui.App.PICTURE_CHOICES], ["off", "gentle"])
        self.assertEqual(set(test_ui.ui.App.PICTURE_SAID), {"off", "gentle"})

    @unittest.skipUnless((REPO / up.MODEL_FILES[0]).exists(), "the AI's files aren't here")
    def test_the_model_goes_where_the_program_takes_it(self):
        d = up.models_dir()
        self.assertIn("models", str(d))          # the program refuses any other folder
        for n in up.MODEL_FILES:
            self.assertEqual(up._sha(d / n), up._sha(REPO / n))


def stand_in(inp, out):
    """Four times bigger with ffmpeg, as the AI's pictures would be."""
    return [cl._tool("ffmpeg"), "-v", "error", "-y", "-i", str(Path(inp) / "%06d.png"),
            "-vf", "scale=iw*4:ih*4", "-q:v", "3", str(Path(out) / "%06d.jpg")]


def broken(inp, out):
    return [cl._tool("ffmpeg"), "-v", "error", "-i", str(Path(inp) / "nothing-%06d.png"),
            str(Path(out) / "x.jpg")]


@T.needs_ffmpeg
class Saving(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dvd = support.SANDBOX / "Gummi S01E01 upscale.mp4"
        if not cls.dvd.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc=size=160x120:rate=24000/1001:duration=6",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=6", "-c:v", "libx264",
                     "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.dvd)
        cls.hd = support.SANDBOX / "Castle S01E01 upscale.mp4"
        if not cls.hd.exists():
            T.ffmpeg("-f", "lavfi", "-i", "testsrc=size=1280x720:rate=10:duration=2",
                     "-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-c:v", "libx264",
                     "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.hd)

    def render(self, video, picture, cuts=(), **kw):
        work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        info = engine.probe(video)
        st = {"path": str(video), "info": info, "duration": info["duration"],
              "groups": [], "scenes": [], "lines": [], "notes": [], "mutes": [],
              "cues": [{"s": 1.0, "e": 2.0, "text": "Hello there."}]}
        (work / "analysis.json").write_text(json.dumps(st))
        said = []
        res = engine.render(work, work / "Clean", list(cuts), lines=[], words=None,
                            encoders=[engine.ENCODERS[-1]], log=lambda m: None,
                            progress=lambda f, m: said.append((f, m)), picture=picture, **kw)
        rep = (work / "Clean" / "Reports" /
               f"{engine.clean_stem(video.stem)} - CleanView report.txt").read_text("utf8")
        self.assertFalse((work / "sharper").exists())          # its pieces are tidied away
        return Path(res["out"]), rep, said, work

    def check(self, out, size, dur=6.0):
        d = streams(out)
        v = [s for s in d["streams"] if s["codec_type"] == "video"]
        self.assertEqual((v[0]["width"], v[0]["height"]), size)
        self.assertAlmostEqual(float(d["format"]["duration"]), dur, delta=0.25)
        kinds = [s["codec_type"] for s in d["streams"]]
        self.assertIn("audio", kinds)
        self.assertIn("subtitle", kinds)                       # kept
        return d

    def test_as_it_is(self):
        out, rep, _, _ = self.render(self.dvd, "off")
        self.check(out, (160, 120))
        self.assertNotIn("picture", rep.split("Times:")[0].lower())

    def test_gentle(self):
        out, rep, _, _ = self.render(self.dvd, "gentle")
        self.check(out, (1440, 1080))
        self.assertIn("made bigger (1080 high) with the gentle clean-up", rep)

    def test_gentle_with_a_cut(self):
        out, rep, _, _ = self.render(self.dvd, "gentle", cuts=[{"s": 3.0, "e": 4.0}])
        self.check(out, (1440, 1080), dur=5.0)

    def test_ai(self):
        with mock.patch.object(up, "_upscale_dir", stand_in), \
                mock.patch.object(up, "ready", lambda: True), \
                mock.patch.object(up, "CHUNK", 40):           # several pieces
            out, rep, said, _ = self.render(self.dvd, "ai")
        d = self.check(out, (1440, 1080))
        v = [s for s in d["streams"] if s["codec_type"] == "video"][0]
        self.assertAlmostEqual(int(v["nb_frames"]), 144, delta=2)    # none lost or doubled
        self.assertIn("made bigger and sharper by the AI sharpener (1440x1080)", rep)
        self.assertTrue(any("Making the picture sharper (AI)" in m for f, m in said))
        self.assertEqual(said[-1][0], 1.0)
        self.assertTrue(all(0 <= f <= 1 for f, m in said))

    def test_ai_with_a_cut(self):
        with mock.patch.object(up, "_upscale_dir", stand_in), \
                mock.patch.object(up, "ready", lambda: True), mock.patch.object(up, "CHUNK", 50):
            out, rep, _, _ = self.render(self.dvd, "ai", cuts=[{"s": 2.0, "e": 3.5}])
        self.check(out, (1440, 1080), dur=4.5)

    def test_ai_that_fails_keeps_the_clean_copy(self):
        with mock.patch.object(up, "_upscale_dir", broken), \
                mock.patch.object(up, "ready", lambda: True):
            out, rep, _, _ = self.render(self.dvd, "ai")
        self.check(out, (160, 120))
        self.assertIn("couldn't be made sharper", rep)
        self.assertIn("the clean copy has the picture as it was", rep)

    def test_ai_not_here_yet(self):
        with mock.patch.object(up, "HERE", support.SANDBOX / "no-such-app"):
            out, rep, _, _ = self.render(self.dvd, "ai")
        self.check(out, (160, 120))
        self.assertIn("comes with the next update", rep)

    def test_cancel(self):
        calls = []

        def cancel():
            calls.append(1)
            return any("sharper" in str(p) for p in support.SANDBOX.glob("*/sharper/out1"))
        with mock.patch.object(up, "_upscale_dir", stand_in), \
                mock.patch.object(up, "ready", lambda: True), mock.patch.object(up, "CHUNK", 30):
            with self.assertRaises(KeyboardInterrupt):
                self.render(self.dvd, "ai", cancel=cancel)
        self.assertFalse(list(support.SANDBOX.glob("*/sharper")))

    def test_hd_kept(self):
        out, rep, _, _ = self.render(self.hd, "ai")
        self.check(out, (1280, 720), dur=2.0)
        self.assertIn("HD already, so it was kept as it is", rep)

    # only when asked for: this PC has crashed with graphics-memory errors (0x10E)
    @unittest.skipUnless(os.name == "nt" and os.environ.get("CLEANVIEW_TEST_GPU") == "1"
                         and up.ready(), "the real AI sharpener (set CLEANVIEW_TEST_GPU=1)")
    def test_the_real_sharpener(self):
        """The shipped program on this PC's graphics card (no window), on 6 seconds."""
        out, rep, _, _ = self.render(self.dvd, "ai")
        if "couldn't be made sharper" in rep and "graphics" in rep:
            self.skipTest("no graphics card for it here")
        self.check(out, (1440, 1080))
        self.assertIn("by the AI sharpener (1440x1080)", rep)


class ChosenWhenSaving(unittest.TestCase):
    """The choice is read once on the window's own thread when Save is pressed; the save, in
    the background, uses that and never reads the window's box (the first try did, and the
    stand-in windows of test_cancel_at_once and test_save_fails had no such box)."""

    class Box:
        def __init__(self, value):
            self.value, self.reads = value, []

        def get(self):
            import threading
            self.reads.append(threading.current_thread() is threading.main_thread())
            return self.value

    def window(self, choice):
        import types
        import test_ui
        win = types.SimpleNamespace(
            jobs=[{"video": "a.mp4", "work": "w", "analysis": {"x": 1}, "cuts": []}],
            outdir="out", cancel_flag=False, run=0, _save_failures=[], started=[],
            q=types.SimpleNamespace(put=lambda m: None), picture_var=self.Box(choice),
            size_var=self.Box("regular"))
        win._picture_mode = test_ui.ui.App._picture_mode.__get__(win)
        win._size_mode = test_ui.ui.App._size_mode.__get__(win)
        mock.patch.object(up, "OFFERED", up.MODES).start()     # (as when the AI is offered)
        self.addCleanup(mock.patch.stopall)
        win.show_working = lambda *a: None
        win._start_work = lambda target: win.started.append(target)
        win._render_thread = object()
        return test_ui.ui, win

    def test_noted_at_save_and_used_in_the_background(self):
        ui, win = self.window("gentle")
        ui.App.save(win)
        self.assertEqual(win._save_picture, "gentle")
        self.assertEqual(win.picture_var.reads, [True])          # on the window's thread
        win.picture_var.value = "ai"                             # changed while saving
        asked = []
        import threading
        with mock.patch.object(ui.engine, "render",
                               lambda *a, **k: asked.append(k["picture"]) or {"out": "x"}), \
                mock.patch.object(ui.engine, "working_encoders",   # (no encoder is tried)
                                  lambda *a: [engine.ENCODERS[-1]]):
            t = threading.Thread(target=ui.App._render_now, args=(win, 0))
            t.start()
            t.join(10)
        self.assertEqual(asked, ["gentle"])
        self.assertEqual(win.picture_var.reads, [True])          # not read again

    def test_a_window_without_the_choice_saves_as_it_is(self):
        ui, win = self.window("ai")
        del win.picture_var
        asked = []
        with mock.patch.object(ui.engine, "render",
                               lambda *a, **k: asked.append(k["picture"]) or {"out": "x"}):
            ui.App._render_now(win, 0)
        self.assertEqual(asked, ["off"])


class SizeEstimate(unittest.TestCase):
    def test_remade(self):
        big = engine.clean_size(__file__, 3600, 0, 1440, 1080, remade=True)
        self.assertEqual(big, int(up.BIG_RATE / 8 * 3600))       # about 1.8 GB an hour
        self.assertLess(engine.clean_size(__file__, 3600, 0, 1440, 1080),
                        big / 1000)                     # copied: the original's size


if __name__ == "__main__":
    unittest.main()
