"""Her Rookie clean copies scanned again for loud music (1.18.183; the owner, 2026-12-08: "I just
did a re run on a batch of clean episode for the music - and I was actually surprised how much
CleanView missed!", then "Yes, all three"). Of what the new scans found, a dozen words had been
muted but their first sound still played: with no pause before a word, its mute started only
0.15 s before where the speech recognition put it, and S1E2's "pain in my a**" was heard 0.24 s
late. "fancy-a**" wasn't on the list. And each clean copy was scanned from the start, though
its original's scan could have had just the loud music added."""
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np

import support
import cleanview as engine
import cvcore as cl
from test_timing import SR, needs_ffmpeg, write_wav
from test_reuse_scan import OPTS, old_scan
import test_add_filters as TAF
from test_add_filters import GROUPS


def words(text):
    return [cl.norm(w) for w in text.split()]


def muted(text):
    return [" ".join(words(text)[i:j]) for i, j, _ in cl.find_language(words(text), cl.CATS)]


@needs_ffmpeg
class MutesStartEarlier(unittest.TestCase):
    def test_no_pause_before_the_word(self):
        """Talking all the way up to it: the mute starts LATE_START before where it was heard
        (S1E2: heard at 2432.24 s, said from about 2432.0, muted from 2432.09 before)."""
        p = support.SANDBOX / "pain_in_my.wav"
        t = np.arange(3 * SR) / SR
        write_wav(p, [0.3 * np.sin(2 * np.pi * 180 * t)])
        s, _ = cl.snap_edges(p, 2.0, 2.3)
        self.assertAlmostEqual(s, 2.0 - cl.LATE_START, places=2)
        self.assertLessEqual(s, 1.75)

    def test_a_pause_further_back_is_used(self):
        """Silence 0.35 s before where it was heard, out of the old reach (0.25 s): the mute
        starts there, not in the middle of the talking."""
        p = support.SANDBOX / "pause_before.wav"
        t = np.arange(3 * SR) / SR
        x = 0.3 * np.sin(2 * np.pi * 180 * t)
        x[(t >= 1.5) & (t < 1.65)] = 0.0
        write_wav(p, [x])
        s, _ = cl.snap_edges(p, 2.0, 2.3)
        self.assertGreater(s, 1.55)
        self.assertLess(s, 1.67)


class OlderScans(unittest.TestCase):
    """A clean copy saved from a scan made before: its words' mutes start earlier too."""

    def test_older_mutes_start_earlier_once(self):
        old = {"s": 10.0, "e": 10.5, "src": "audio", "raw": "ass"}
        new = {"s": 20.0, "e": 20.5, "src": "audio", "raw": "ass", "early": True}
        seen = {"s": 30.0, "e": 31.0, "src": "screen", "raw": "ass"}
        got = engine.early_starts([old, new, seen])
        self.assertAlmostEqual(got[0]["s"], 10.0 - cl.START_MORE)
        self.assertTrue(got[0]["early"])
        self.assertEqual(got[1]["s"], 20.0)
        self.assertEqual(got[2]["s"], 30.0)            # written on screen: not snapped
        self.assertEqual(old["s"], 10.0, "the scan itself isn't changed")
        self.assertAlmostEqual(engine.early_starts(got)[0]["s"], 10.0 - cl.START_MORE)

    def test_render_uses_it(self):
        import inspect
        self.assertIn("early_starts(", inspect.getsource(engine.render))


class SomethingAss(unittest.TestCase):
    def test_new_ones_from_the_past_lines(self):
        for line in ("How we supposed to pay for your fancy‐ass facility and meds?",
                     "Together, married, three grown-ass kids.",
                     "On the pain-in-the-ass scale, she's ten.",
                     "So, you want us to chill here in your rank‐ass shop?",
                     "bare-ass naked in front of a bunch of minors."):
            self.assertTrue(muted(line), line)

    def test_ordinary_words(self):
        for line in ("They canvassed the whole neighborhood.", "Pass the molasses.",
                     "first-class tickets", "the sea-bass", "a glass of water", "trespassed",
                     "Frederick Douglass", "she was harassed", "the compass", "embarrassed"):
            self.assertEqual(muted(line), [], line)


class OriginalsScan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=support.SANDBOX)
        self.folder = Path(self.tmp.name) / "The Rookie" / "S01"
        (self.folder / "Clean").mkdir(parents=True)
        self.orig = self.folder / "The Rookie_S01E02_Crash Course.m4v"
        self.orig.write_bytes(b"x" * 100)
        self.copy = self.folder / "Clean" / "The Rookie_S01E02_Crash Course (Clean).mp4"
        self.copy.write_bytes(b"y" * 80)

    def tearDown(self):
        self.tmp.cleanup()

    def keep_scan(self, name):
        import hashlib
        key = hashlib.sha1(f"{name}:{self.orig.stat().st_size}".encode()).hexdigest()[:16]
        work = engine.ai.APP_DATA / "views" / key
        work.mkdir(parents=True, exist_ok=True)
        (work / "analysis.json").write_text(json.dumps(old_scan(self.orig)))
        return work

    def test_the_original_is_found(self):
        self.assertEqual(engine.original_of(self.copy), self.orig)
        self.assertIsNone(engine.original_of(self.orig))
        self.assertIsNone(engine.original_of(self.folder / "Clean" / "Other (Clean).mp4"))
        beside = self.folder / "The Rookie_S01E02_Crash Course (Clean).mp4"
        beside.write_bytes(b"z")
        self.assertEqual(engine.original_of(beside), self.orig)

    def test_its_scan_with_loud_music_added(self):
        work = self.keep_scan(self.orig.as_posix())      # chosen with Choose files: "/"
        name, got_work, how, added = engine.original_scan(
            str(self.copy), dict(OPTS, loudmusic=True), list(GROUPS))
        self.assertEqual((name, Path(got_work), how), (self.orig.as_posix(), work, "add"))
        self.assertEqual(added["opts"], ["loudmusic"])

    def test_dropped_and_the_same_choices(self):
        work = self.keep_scan(str(self.orig))            # dropped: "\\"
        name, got_work, how, st = engine.original_scan(str(self.copy), OPTS, list(GROUPS))
        self.assertEqual((name, Path(got_work), how), (str(self.orig), work, "reuse"))

    def test_not_when_nothing_fits(self):
        self.keep_scan(self.orig.as_posix())
        self.assertIsNone(engine.original_scan(str(self.copy), dict(OPTS, sexref=False),
                                               list(GROUPS)))
        self.assertIsNone(engine.original_scan(str(self.orig), OPTS, list(GROUPS)))


class TheQuestion(unittest.TestCase):
    def test_words(self):
        from test_ui import ui
        one = ui.original_ask(1, 1)
        self.assertIn("This is a clean copy, and its original was", one)    # Play's words
        self.assertIn("the original is played instead", one)
        self.assertIn("Press No to scan the clean copy from the start.", one)
        self.assertIn("\n\n", one)
        self.assertIn("All 20 of these are clean copies", ui.original_ask(20, 20))
        self.assertIn("3 of these 5 videos are clean copies", ui.original_ask(3, 5))


class CleanCopyInTheWindow(TAF.InTheWindow):
    """Start cleaning with a clean copy picked: asked once, and the job is the original's,
    with the loud music to add."""

    def test_asked_and_sent_to_the_worker(self):
        from test_ui import ui
        tmp = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        orig = tmp / "Forest Gump.mp4"
        orig.write_bytes(b"x" * 100)
        (tmp / "Clean").mkdir()
        copy = tmp / "Clean" / "Forest Gump (Clean).mp4"
        copy.write_bytes(b"y" * 90)
        import hashlib
        key = hashlib.sha1(f"{orig.as_posix()}:100".encode()).hexdigest()[:16]
        work = ui.APP_DATA / "views" / key
        work.mkdir(parents=True, exist_ok=True)
        (work / "analysis.json").write_text(json.dumps(old_scan(orig)))
        asked = []
        ui.messagebox.askyesno = lambda title, msg, **k: asked.append(msg) or True
        app = self.app
        app.videos, app.outdir = [copy.as_posix()], None
        app.scan_opts, app.groups = dict(OPTS, loudmusic=True), list(GROUPS)
        app._save_settings = lambda: None
        self.assertTrue(app._start_jobs())
        self.assertEqual(len(asked), 1, asked)
        self.assertIn("This is a clean copy", asked[0])
        job = app.jobs[0]
        self.assertEqual(job["video"], orig.as_posix())
        self.assertEqual(Path(job["work"]), work)
        self.assertEqual(job["add"]["opts"], ["loudmusic"])
        self.assertEqual(app.videos, [orig.as_posix()])
        self.assertEqual(Path(app.outdir), tmp / "Clean", "saved over the clean copy")

    def test_no_means_the_copy_is_scanned(self):
        from test_ui import ui
        tmp = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        orig = tmp / "Forest Gump.mp4"
        orig.write_bytes(b"x" * 100)
        (tmp / "Clean").mkdir()
        copy = tmp / "Clean" / "Forest Gump (Clean).mp4"
        copy.write_bytes(b"y" * 90)
        import hashlib
        key = hashlib.sha1(f"{orig.as_posix()}:100".encode()).hexdigest()[:16]
        work = ui.APP_DATA / "views" / key
        work.mkdir(parents=True, exist_ok=True)
        (work / "analysis.json").write_text(json.dumps(old_scan(orig)))
        ui.messagebox.askyesno = lambda title, msg, **k: False
        app = self.app
        app.videos, app.outdir = [copy.as_posix()], None
        app.scan_opts, app.groups = dict(OPTS, loudmusic=True), list(GROUPS)
        app._save_settings = lambda: None
        self.assertTrue(app._start_jobs())
        self.assertEqual(app.jobs[0]["video"], copy.as_posix())
        self.assertNotIn("add", app.jobs[0])


if __name__ == "__main__":
    unittest.main()
