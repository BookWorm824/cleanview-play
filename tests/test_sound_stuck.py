"""The owner, 2026-12-19 (her laptop): a whole season saved the smaller way stuck at 96% on the
last episode, twice, and nothing came of "another way" (1.18.204). A save that stops moving now
has its sound made on its own another way, and the same picture encoder goes again with it;
episodes already saved aren't saved again; and there's a note to send, also when she stops it."""
import json
import subprocess
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

import support
import test_timing as T
import test_ui

import cleanview as engine
import cvcore as cl

ui = test_ui.ui
real_popen = cl.popen


def hangs(when):
    """popen, but the saves `when` picks get to 2 s and then hang."""
    script = support.SANDBOX / "hangs_at_two.py"
    script.write_text("import time\nfor k in range(3):\n"
                      "    print(f'out_time_us={k * 1000000}', flush=True)\ntime.sleep(60)\n",
                      encoding="utf8")
    ran = []

    def popen(cmd, **kw):
        ran.append(list(cmd))
        if when(cmd):
            return real_popen([sys.executable, str(script)], **kw)
        return real_popen(cmd, **kw)
    popen.ran = ran
    return popen


def sound_of(path, track=0):
    raw = subprocess.run([cl._tool("ffmpeg"), "-v", "error", "-i", str(path), "-map",
                          f"0:a:{track}", "-af", "aresample=async=1:first_pts=0", "-ac", "1",
                          "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(float)


def beeps(x):
    """When each beep starts, in seconds."""
    loud = np.abs(x) > 1500
    at = np.flatnonzero(loud)
    if not len(at):
        return []
    return [round(at[0] / 8000, 3)] + [round(b / 8000, 3) for a, b in zip(at, at[1:])
                                       if b - a > 1600]


@T.needs_ffmpeg
class SoundAnotherWay(unittest.TestCase):
    def video(self, name, channels=2, late=0.0):
        v = support.SANDBOX / name
        if not v.exists():
            # a short beep each second
            T.ffmpeg("-f", "lavfi", "-i", "testsrc=size=64x48:rate=10:duration=12",
                     "-itsoffset", str(late), "-f", "lavfi", "-i",
                     "aevalsrc='0.5*sin(2*PI*500*t)*lt(mod(t,1),0.1)':d=11:s=48000",
                     "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-c:a", "aac",
                     "-aac_coder", "twoloop", "-ac", str(channels), v)
        return v

    def save(self, video, popen, cuts=({"s": 4.0, "e": 5.5, "cut": True},), encoders=None, **kw):
        work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        info = engine.probe(video)
        st = {"path": str(video), "info": info, "duration": info["duration"], "groups": [],
              "scenes": [], "lines": [], "notes": [], "cues": [],
              "mutes": [{"s": 1.9, "e": 2.3, "word": "x", "src": "audio"}]}
        (work / "analysis.json").write_text(json.dumps(st))
        with mock.patch.object(cl, "popen", popen), \
                mock.patch.object(engine, "SAVE_STUCK_SECS", 1.0):
            return engine.render(work, work / "Clean", list(cuts), lines=[], words=None,
                                 encoders=encoders or [engine.SMALL_ENCODERS[-1]],
                                 size="smaller", log=lambda m: None, **kw)

    def test_same_picture_encoder_again_and_the_sound_in_step(self):
        for name, ch, late in (("two.mp4", 2, 0.0), ("surround.mp4", 6, 0.0),
                               ("late.mp4", 2, 0.4)):
            with self.subTest(name):
                v = self.video(name, ch, late)
                usual = self.save(v, real_popen)
                popen = hangs(lambda c: "twoloop" in c)
                res = self.save(v, popen)
                self.assertEqual(usual["trouble"], "")
                self.assertIn("fast", res["trouble"])
                last = popen.ran[-1]
                self.assertIn("libx265", last)
                self.assertNotIn("-err_detect", last)            # not the careful way
                self.assertEqual(last[last.index("-c:a") + 1], "copy")
                self.assertEqual(engine.probe(res["out"]).get("audio_tracks"),
                                 engine.probe(usual["out"]).get("audio_tracks"))
                for track in range(2 if ch > 2 else 1):
                    a, b = (beeps(sound_of(r["out"], track)) for r in (usual, res))
                    self.assertGreater(len(a), 6)
                    self.assertEqual(len(a), len(b))
                    for x, y in zip(a, b):
                        self.assertAlmostEqual(x, y, delta=0.03)
                rep = next((Path(res["folder"]) / "Reports").glob("*.txt")).read_text("utf8")
                self.assertIn("the sound was saved another way", rep)

    @unittest.skipUnless(sys.platform == "win32", "Windows' own sound encoder")
    def test_windows_way_when_both_of_ffmpegs_hang(self):
        res = self.save(self.video("two.mp4"),
                        hangs(lambda c: "twoloop" in c or "fast" in c and "aac" in c))
        self.assertIn("Windows' way", res["trouble"])
        self.assertGreater(len(beeps(sound_of(res["out"]))), 6)

    def test_picture_stuck_goes_to_the_next_encoder_with_the_sound_kept(self):
        popen = hangs(lambda c: "hevc_nvenc" in c)
        res = self.save(self.video("two.mp4"), popen,
                        encoders=[("hevc_nvenc", []), engine.SMALL_ENCODERS[-1]])
        self.assertTrue(Path(res["out"]).exists())
        self.assertEqual(sum("-vn" in c for c in popen.ran), 1)      # the sound only once
        self.assertEqual(popen.ran[-1][popen.ran[-1].index("-c:a") + 1], "copy")

    def test_says_whats_wrong(self):
        v = self.video("two.mp4")
        with self.assertRaises(RuntimeError) as cm:
            self.save(v, hangs(lambda c: "null" not in c))
        self.assertIn("It's the sound at that spot", str(cm.exception).split("\n")[0])
        with self.assertRaises(RuntimeError) as cm:
            self.save(v, hangs(lambda c: "-vn" not in c and "null" not in c))
        self.assertIn("it's the picture there", str(cm.exception).split("\n")[0])
        with mock.patch.object(engine, "can_read_through", lambda p: False), \
                self.assertRaises(RuntimeError) as cm:
            self.save(v, hangs(lambda c: True))
        self.assertIn("The drive the video is on stopped answering",
                      str(cm.exception).split("\n")[0])

    def test_can_read_through(self):
        v = self.video("two.mp4")
        self.assertTrue(engine.can_read_through(v))
        with mock.patch.object(cl, "popen", hangs(lambda c: True)):
            t = time.time()
            self.assertFalse(engine.can_read_through(v, secs=1.0))
            self.assertLess(time.time() - t, 15)

    def test_note_while_stuck(self):
        notes = []

        def say(f, m):
            if "Stuck at" in m:
                notes.append(engine.save_note())
        with mock.patch.object(engine, "SAVE_STILL_SAY", 0.4):
            self.save(self.video("two.mp4"), hangs(lambda c: "twoloop" in c), progress=say)
        self.assertIn("Not moving for", notes[0])
        self.assertIn("Video: two.mp4", notes[0])
        self.assertIn("ffmpeg version", notes[0])


class SavedAlready(unittest.TestCase):
    def setUp(self):
        d = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        self.video, self.out, self.file = d / "v.mp4", d / "v (Clean).mp4", d / "so_far.json"
        self.video.write_bytes(b"1")
        self.out.write_bytes(b"22")
        self.job = {"cuts": [{"s": 1, "e": 2.0, "why": "x"}], "lines": [], "words": []}

    def key(self, **more):
        return engine.save_key(self.video, "out", "off", "smaller",
                               engine.save_choices(dict(self.job, **more)))

    def test_kept_until_anything_changes(self):
        engine.keep_saved(self.file, self.key(), {"out": str(self.out), "cuts": 1})
        self.assertEqual(engine.saved_already(self.file, self.key())["cuts"], 1)
        # the same review opened again (other notes on the scene) is still the same
        self.assertTrue(engine.saved_already(self.file, self.key(
            cuts=[{"s": 1.0, "e": 2.0, "thumbs": ["a"]}])))
        self.assertIsNone(engine.saved_already(self.file, self.key(cuts=[])))
        self.out.write_bytes(b"changed")
        self.assertIsNone(engine.saved_already(self.file, self.key()))
        self.out.unlink()
        self.assertIsNone(engine.saved_already(self.file, self.key()))

    def test_nothing_kept_yet(self):
        self.assertIsNone(engine.saved_already(self.file, self.key()))
        self.file.write_text("broken")
        self.assertIsNone(engine.saved_already(self.file, self.key()))


class TheWindow(unittest.TestCase):
    """A season's save stopped while stuck on the last episode, then saved again."""

    def setUp(self):
        self.d = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        self.jobs = []
        for k in range(3):
            v = self.d / f"E{k + 1}.mp4"
            v.write_bytes(b"v" * (k + 1))
            self.jobs.append({"video": str(v), "analysis": {"x": 1}, "work": str(k), "cuts": [],
                              "lines": [], "words": [], "quiet": [], "blurs": []})
        self.rendered = []
        for p in (mock.patch.object(ui, "SAVED_SO_FAR", self.d / "so_far.json"),
                  mock.patch.object(ui, "save_details", lambda text: None)):
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(engine.SAVING.clear)

    def save(self, last):
        out = []
        win = types.SimpleNamespace(jobs=self.jobs, outdir=str(self.d), cancel_flag=False,
                                    run=0, _save_size="smaller",
                                    q=types.SimpleNamespace(put=out.append))

        def render(work, *a, **k):
            self.rendered.append(work)
            if work == "2":
                last()
            f = self.d / f"{work} (Clean).mp4"
            f.write_bytes(b"clean")
            return {"out": str(f), "folder": str(self.d), "cuts": 0, "mutes": 0,
                    "cut_minutes": 0, "trouble": ""}
        with mock.patch.object(ui.engine, "render", render), \
                mock.patch.object(ui.engine, "working_encoders", lambda small: []):
            ui.App._render_now(win, 0)
        return out[-1][2]

    def test_goes_on_with_the_ones_left(self):
        def stopped():
            raise KeyboardInterrupt
        self.assertEqual(self.save(stopped), ("cancelled",))
        kind, results, failed = self.save(lambda: None)
        self.assertEqual((kind, len(results), failed), ("rendered", 3, []))
        self.assertEqual(self.rendered, ["0", "1", "2", "2"])
        self.save(lambda: None)                 # all done: saving again makes them all again
        self.assertEqual(self.rendered[4:], ["0", "1", "2"])

    def test_a_failure_keeps_the_others_too(self):
        def fails():
            raise RuntimeError("It didn't work:\nx")
        self.assertEqual(len(self.save(fails)[2]), 1)
        self.save(lambda: None)
        self.assertEqual(self.rendered, ["0", "1", "2", "2"])

    def test_another_choice_saves_them_again(self):
        def stopped():
            raise KeyboardInterrupt
        self.save(stopped)
        self.jobs[0]["cuts"] = [{"s": 1, "e": 2}]
        self.save(lambda: None)
        self.assertEqual(self.rendered, ["0", "1", "2", "0", "2"])

    def cancel(self, **saving):
        told = []
        engine.SAVING.clear()
        engine.SAVING.update(saving)
        win = types.SimpleNamespace(run=0, _saving_now=True, _work_n=14, show_setup=lambda: None,
                                    _job_seen={0: ("done",), 1: ("done",), 2: ("now",)})
        win._tell_save_failed = lambda text, what: told.append((text, what))
        win._tell_save_stopped = lambda *a: ui.App._tell_save_stopped(win, *a)
        ui.App.cancel(win)
        return told, win

    def test_stopping_a_stuck_save_offers_the_note(self):
        told, win = self.cancel(video="E14.mp4", expected=2500, sec=1200.0, way="smaller",
                                moved=time.monotonic() - 100)
        (text, what), = told
        self.assertIn("2 of 14 are already saved", text)
        self.assertIn("stuck", what)
        self.assertIn("Not moving for 100 s at 20:00", win._save_failures[0])

    def test_stopping_a_save_that_moves_says_nothing(self):
        self.assertEqual(self.cancel(video="E14.mp4", moved=time.monotonic())[0], [])


if __name__ == "__main__":
    unittest.main()
