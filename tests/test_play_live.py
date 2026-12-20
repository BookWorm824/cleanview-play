"""Bad language muted as it plays, no scan first (Play 1.0.91; the owner, 2026-12-05: "but why
cant we do what clean stream does", "where it takes language only out real time", then "Yes,
build it" to both ways: the video's own subtitles, else listening ahead). Nothing here shows a
window: the speech model is a stand-in, the real player runs hidden (no picture, its sound
written to a file, no graphics chip: --hwdec=no), and the window's player is a stand-in."""
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
import wave
from pathlib import Path
from unittest import mock

import support
import test_play

import cleanview as engine
import cvlive
import cvplay

ui = test_play.ui
OPTS = {"swearing": True, "mild": True, "deity": True, "sexref": True, "crude": True,
        "casual": True, "language": "en"}
WORDS = [("what", 40.0), ("the", 40.4), ("hell", 40.8), ("you", 74.6), ("damn", 75.0),
         ("dog", 75.4)]


def fake_hear(script=WORDS):
    """The speech model, standing in: the words of `script` in each part, as engine.transcribe
    keeps them (the overlap between parts heard once)."""
    def hear(seg, offset, first, last):
        lo = offset + (cvlive.OVERLAP / 2 if not first else -1)
        hi = offset + len(seg) / engine.SR - cvlive.OVERLAP / 2 if not last else 1e12
        end = offset + len(seg) / engine.SR
        return [{"t": t, "s": s, "e": s + 0.3} for t, s in script
                if lo <= s < hi and offset <= s < end]
    return hear


def make_video(path, secs):
    subprocess.run([support.FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-i",
                    f"testsrc2=s=160x90:r=10:d={secs}", "-f", "lavfi", "-i",
                    f"aevalsrc='0.5*sin(2*PI*(200+50*floor(t))*t)':s=48000:d={secs}",
                    "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(path)],
                   check=True)


def wait_for(cond, secs=60):
    until = time.monotonic() + secs
    while time.monotonic() < until:
        if cond():
            return True
        time.sleep(0.05)
    return False


class Words(unittest.TestCase):
    """The same words CleanView finds, with its guards and its hard rule."""
    def test_from_the_subtitles(self):
        cues = [{"s": 10.0, "e": 12.0, "text": "What the hell is going on?"},
                {"s": 20.0, "e": 22.0, "text": "Detective Dern, over here."},
                {"s": 30.0, "e": 33.0, "text": "He's having an affair with a stripper."},
                {"s": 40.0, "e": 42.0, "text": "I need paint stripper for the floor."},
                {"s": 50.0, "e": 52.0, "text": "Who farted?"}]
        ms = cvlive.subtitle_mutes(cues, OPTS)
        raw = [m["raw"] for m in ms]
        self.assertIn("what the hell", raw)
        self.assertIn("affair", raw)
        self.assertIn("stripper", raw)
        self.assertIn("farted", raw)                             # the hard rule
        self.assertFalse([m for m in ms if 40 <= m["s"] < 42], "paint stripper is fine")
        self.assertFalse([m for m in ms if 20 <= m["s"] < 22], "a name isn't muted")
        for m in ms:                     # inside its own line, a little wide
            c = next(c for c in cues if c["s"] <= m["s"] < c["e"])
            self.assertLessEqual(m["e"], c["e"])

    def test_cut_off_ones_from_the_subtitles(self):
        """Swears cut off before their last word, as CleanView finds them (1.0.115)."""
        cues = [{"s": 10.0, "e": 12.0, "text": "You son of a--"},
                {"s": 12.5, "e": 14.0, "text": "Shame on you!"},
                {"s": 20.0, "e": 22.0, "text": "Oh, my G-- All official!"},
                {"s": 30.0, "e": 32.0, "text": "Shoot. You know what? I got to go."},
                {"s": 40.0, "e": 42.0, "text": "He's the son of a"},
                {"s": 42.0, "e": 44.0, "text": "preacher man."}]
        opts = dict(OPTS, minced=True)
        raw = [m["raw"] for m in cvlive.subtitle_mutes(cues, opts)]
        self.assertEqual(raw, ["son of a", "oh my g", "shoot"])
        raw = [m["raw"] for m in cvlive.subtitle_mutes(cues, {"crude": True})]
        self.assertEqual(raw, [])

    def test_what_isnt_ticked_isnt_muted(self):
        cues = [{"s": 1.0, "e": 2.0, "text": "Who farted? What the hell."}]
        raw = [m["raw"] for m in cvlive.subtitle_mutes(cues, {"swearing": True})]
        self.assertNotIn("farted", raw, "crude humor isn't ticked")

    def test_from_what_was_heard(self):
        words, t = [], 5.0
        for line in ("what the hell is going on", "she had a damn condom",
                     "paint stripper for the floor"):
            for w in line.split():
                words.append({"t": w, "s": round(t, 2), "e": round(t + 0.3, 2)})
                t += 0.4
            t += 2.0
        ms, done = cvlive.heard_mutes(words, OPTS, snap=False)
        raw = [m["raw"] for m in ms]
        self.assertEqual(raw, ["what the hell", "damn", "condom"])
        self.assertEqual(ms[0]["s"], 5.0)
        self.assertGreater(done, 14.0)

    def test_only_what_starts_in_the_new_part(self):
        words = [{"t": w, "s": s, "e": s + 0.3} for w, s in WORDS]
        ms, _ = cvlive.heard_mutes(words, OPTS, snap=False, since=50.0, upto=80.0)
        self.assertEqual([m["raw"] for m in ms], ["damn"])

    def test_english_and_something_ticked(self):
        self.assertTrue(cvlive.wanted(OPTS))
        self.assertFalse(cvlive.wanted(dict(OPTS, language="es")))
        self.assertFalse(cvlive.wanted(dict(OPTS, live=False)), "the box unticked")
        self.assertFalse(cvlive.wanted({"language": "en"}), "nothing ticked to mute")
        self.assertTrue(cvlive.wanted({"mywords": ["grow some stones"]}))


class Filters(unittest.TestCase):
    def test_silent_until_something_is_checked(self):
        self.assertEqual(cvlive.af([], [], 100), "lavfi=[volume=volume=0]")
        self.assertEqual(cvlive.SILENT, cvplay.LIVE_SILENT)

    def test_silent_wherever_it_isnt_checked_and_over_each_word(self):
        f = cvlive.af([(1, 2), (5, 6)], [(0, 30)], 100)
        self.assertEqual(f, "lavfi=[volume=volume=0:enable='not(between(t,0.000,30.000))',"
                            "volume=volume=0:enable='between(t,1.000,2.000)+"
                            "between(t,5.000,6.000)']")

    def test_checked_to_the_end_only_the_words(self):
        self.assertEqual(cvlive.af([(1, 2)], [(0, 200)], 100),
                         "lavfi=[volume=volume=0:enable='between(t,1.000,2.000)']")

    def test_where_it_may_play_on(self):
        checked = [(0, 30), (50, 80)]
        self.assertEqual(cvlive.checked_to(checked, 10), 30)
        self.assertEqual(cvlive.checked_to(checked, 40), 40, "not checked: no further")
        self.assertEqual(cvlive.next_unchecked(checked, 10, 100), 30)
        self.assertEqual(cvlive.next_unchecked(checked, 55, 100), 80)
        self.assertIsNone(cvlive.next_unchecked([(0, 200)], 55, 100))


@unittest.skipUnless(support.FFMPEG, "needs ffmpeg")
class Listening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="cv-live-"))
        cls.video = cls.tmp / "tone.mp4"
        make_video(cls.video, 100)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def live(self, **kw):
        lw = cvlive.LiveWords(self.video, OPTS, hear=fake_hear(), workdir=self.tmp / "work",
                              **kw).start()
        self.addCleanup(lw.stop)
        return lw

    def test_listens_ahead_and_mutes_what_it_hears(self):
        lw = self.live()
        self.assertTrue(wait_for(lambda: cvlive.next_unchecked(lw.checked, 0, lw.end) is None))
        self.assertEqual(lw.how, "listening")
        self.assertIsNone(lw.failed)
        raw = [m["raw"] for m in lw.mutes]
        self.assertEqual(raw, ["what the hell", "damn"])
        hell, damn = lw.mutes
        self.assertLessEqual(hell["s"], 40.0)
        self.assertGreaterEqual(hell["e"], 41.1)
        self.assertLessEqual(damn["s"], 75.0)
        self.assertGreaterEqual(damn["e"], 75.3)
        self.assertNotIn("not(", lw.af(), "all of it checked")

    def test_a_short_piece_first_where_the_viewer_waits(self):
        """1.0.96 (the owner: "cleanstream is just a second"): the first 8 s are heard on their
        own, so the video may start before a whole 30 s piece is heard."""
        sizes = []
        inner = fake_hear()

        def hear(seg, offset, first, last):
            sizes.append(round(len(seg) / engine.SR))
            return inner(seg, offset, first, last)
        lw = cvlive.LiveWords(self.video, OPTS, hear=hear, workdir=self.tmp / "work").start()
        self.addCleanup(lw.stop)
        self.assertTrue(wait_for(lambda: cvlive.next_unchecked(lw.checked, 0, lw.end) is None))
        self.assertEqual(sizes[0], cvlive.FIRST_CHUNK)
        self.assertEqual(sizes[1], cvlive.CHUNK)
        self.assertEqual([m["raw"] for m in lw.mutes], ["what the hell", "damn"],
                         "the same words found")

    def test_the_speech_model_is_loaded_once(self):
        loads = []
        with mock.patch.object(cvlive.cl, "DEFAULT_MODEL", self.tmp), \
                mock.patch.object(cvlive.cl, "load_recognizer",
                                  lambda *a: loads.append(a) or object()), \
                mock.patch.dict(cvlive._model, {"rec": None}):
            cvlive.warm()
            self.assertTrue(wait_for(lambda: cvlive._model["rec"] is not None))
            first = cvlive.recognizer()
            self.assertIs(cvlive.recognizer(), first)
        self.assertEqual(len(loads), 1)

    def test_says_which_step_its_on(self):
        lw = self.live()
        self.assertTrue(wait_for(lambda: lw.ready(0.0)))
        self.assertEqual(lw.stage, cvlive.LISTENING)
        steps = [line.split(" s  ", 1)[1] for line in lw.log]
        self.assertEqual(steps[:3], ["starting", steps[1], "listening"])
        self.assertTrue(steps[1].startswith("getting the listening ready (sound track"))

    def test_waits_when_far_enough_ahead_and_follows_a_jump(self):
        with mock.patch.object(cvlive, "AHEAD", 20.0):
            lw = self.live()
            self.assertTrue(wait_for(lambda: lw.ready(0)))
            time.sleep(1.0)
            self.assertLess(cvlive.checked_to(lw.checked, 0), 60, "not the whole video yet")
            self.assertFalse(lw.ready(70))
            lw.at(70.0)                 # the viewer jumped ahead
            self.assertTrue(wait_for(lambda: lw.ready(70)))
            # a short piece first (1.0.96), then on past "damn" at 75 s
            self.assertTrue(wait_for(lambda: cvlive.checked_to(lw.checked, 70) > 77))
        self.assertIn("damn", [m["raw"] for m in lw.mutes])
        self.assertNotIn("what the hell", [m["raw"] for m in lw.mutes], "jumped past it")
        self.assertIn("not(", lw.af(), "what it skipped stays silent")

    def with_subs(self, lines):
        """A copy of the video with a .srt beside it: {line number: its words}, the rest
        "Hello there.", a line every 5 seconds from 0:05."""
        folder = Path(tempfile.mkdtemp(dir=self.tmp))
        video = folder / "Movie.mp4"
        shutil.copy(self.video, video)
        cues = "".join(f"{n}\n00:00:{n * 5:02d},000 --> 00:00:{n * 5 + 2:02d},000\n"
                       f"{lines.get(n, 'Hello there.')}\n\n" for n in range(1, 12))
        (folder / "Movie.en.srt").write_text(cues, encoding="utf8")
        return video

    def listen_to(self, video, script, **kw):
        lw = cvlive.LiveWords(video, OPTS, hear=fake_hear(script), workdir=self.tmp / "work",
                              **kw).start()
        self.addCleanup(lw.stop)
        self.assertTrue(wait_for(lambda: cvlive.next_unchecked(lw.checked, 0, lw.end) is None
                                 and lw._subs is not None))
        self.assertTrue(wait_for(lambda: len(lw._extra) == len(lw._subs)))
        return lw

    def test_subtitles_add_a_word_listening_missed(self):
        # "hell" misheard as "hello": the line lined up with what was heard (what, the), so
        # its word is muted, placed in its line; "Oh my God" at 0:30 wasn't heard there at all
        # (subtitles out of time), so it isn't
        video = self.with_subs({3: "What the hell?", 6: "Oh my God."})
        lw = self.listen_to(video, [("what", 15.2), ("the", 15.5), ("hello", 15.8),
                                    ("nice", 30.2), ("weather", 30.6)])
        self.assertEqual(lw.how, "listening")
        self.assertEqual([(m["raw"], m["src"]) for m in lw.mutes],
                         [("what the hell", "subtitles-estimated")])
        m = lw.mutes[0]
        # in its line, its edges moved out into silence a little (as CleanView does)
        self.assertTrue(14.5 <= m["s"] <= 15.2 and 16.0 <= m["e"] <= 17.5, (m["s"], m["e"]))

    def test_a_line_heard_as_other_words_between_two_in_time(self):
        # Person of Interest S03E01, 16:42: nothing of the line itself heard as written, the
        # lines either side in time
        video = self.with_subs({3: "What the hell?"})
        lw = self.listen_to(video, [("hello", 10.2), ("there", 10.5), ("who", 15.2),
                                    ("is", 15.5), ("this", 15.8), ("hello", 20.2),
                                    ("there", 20.5)])
        self.assertEqual([(m["raw"], m["src"]) for m in lw.mutes],
                         [("what the hell", "subtitles-estimated")])

    def test_two_longer_words_heard_line_it_up(self):
        heard = [(50.2, "running"), (50.5, "late"), (50.8, "again")]
        self.assertTrue(cvlive.lined_up(["we", "are", "running", "so", "very", "late"], heard,
                                        50.0, 52.0))
        self.assertFalse(cvlive.lined_up(["we", "are", "so", "is", "the", "running"],
                                         [(50.2, "is"), (50.4, "the"), (50.6, "we")], 50.0, 52.0),
                         "little words only")

    def test_a_word_heard_is_muted_where_it_was_heard_once(self):
        video = self.with_subs({3: "What the hell?"})
        lw = self.listen_to(video, [("what", 15.2), ("the", 15.5), ("hell", 15.8)])
        self.assertEqual([(m["raw"], m["src"]) for m in lw.mutes], [("what the hell", "audio")])

    def test_without_the_speech_model_the_subtitles_alone(self):
        video = self.with_subs({3: "What the hell?"})
        with mock.patch.object(cvlive.cl, "DEFAULT_MODEL", self.tmp / "no model"):
            lw = cvlive.LiveWords(video, OPTS, workdir=self.tmp / "work").start()
            self.addCleanup(lw.stop)
            self.assertTrue(wait_for(lambda: lw.how == "subtitles" and lw.ready(0)))
        self.assertTrue(lw.ready(99))
        self.assertEqual([m["raw"] for m in lw.mutes], ["what the hell"])

    def test_no_speech_model_said_plainly(self):
        with mock.patch.object(cvlive.cl, "DEFAULT_MODEL", self.tmp / "no model"):
            lw = cvlive.LiveWords(self.video, OPTS, workdir=self.tmp / "work").start()
            self.addCleanup(lw.stop)
            self.assertTrue(wait_for(lambda: lw.failed is not None))
        self.assertEqual(lw.failed, "The language couldn't be checked as it plays.")
        self.assertIn("speech model", lw.details)
        self.assertEqual(lw.af(), cvlive.SILENT, "silent, never as it is")


@unittest.skipUnless(support.FFMPEG and cvplay.player(), "needs ffmpeg and the player")
class RealPlayer(unittest.TestCase):
    """The real mpv with cvplay.lua, hidden: a live video waits paused and silent, then plays
    with what it's given muted (a tone whose pitch says which second is playing)."""
    RATE = 48000

    def test_held_then_played_with_the_mutes(self):
        import numpy as np
        tmp = Path(tempfile.mkdtemp(prefix="cv-live-real-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        video, out = tmp / "tone.mp4", tmp / "heard.wav"
        make_video(video, 8)
        e = cvplay.live_entry(video, {"audio": {"index": 1}, "duration": 8.0})
        proc = cvplay.play([e], cvplay.player(), extra=[
            "--vo=null", "--hwdec=no", "--ao=pcm", f"--ao-pcm-file={out}", "--force-window=no",
            "--audio-format=s16", "--msg-level=all=error"])
        r = cvplay.Remote(proc.pipe, proc)
        self.addCleanup(r.close)
        self.assertTrue(r.ready.wait(15))
        self.assertTrue(wait_for(lambda: test_play.ui.cvplay_same(
            r.state.get("user-data/cvplay/live")) == test_play.ui.cvplay_same(video), 15),
            "the script says it's loaded")
        time.sleep(0.5)
        self.assertTrue(r.state.get("pause"), "held at the start")
        r.send("set", "af", cvlive.af([(2.0, 3.0)], [(0.0, 6.0)], 8.0))
        r.send("seek", 0, "absolute+exact")
        r.send("set", "pause", "no")
        proc.wait(60)
        with wave.open(str(out)) as w:
            ch = w.getnchannels()
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        a = a.reshape(-1, ch)[:, 0].astype(float) / 32768

        def loud(t):
            x = a[int(t * self.RATE):int((t + 0.1) * self.RATE)]
            return bool(len(x)) and float(np.sqrt(np.mean(x ** 2))) > 0.01
        self.assertTrue(loud(0.1) and loud(1.8), "from the very start")
        self.assertFalse(loud(2.1) or loud(2.8), "the word")
        self.assertTrue(loud(3.2) and loud(5.8))
        self.assertFalse(loud(6.2) or loud(7.5), "not checked: silent")


class FakeLive:
    def __init__(self, path, opts, info=None):
        self.path, self.opts, self.info = path, opts, info
        self.version, self.ok, self.failed, self.details, self.pos = 1, False, None, None, None
        self.stopped = False
        self.stage, self.log, self.how = cvlive.LISTENING, ["   0.0 s  listening"], "listening"
        self.checked, self.mutes, self._thread = [], [], None
        import threading
        self._lock = threading.Lock()

    def start(self):
        FakeLive.made.append(self)
        return self

    def stop(self):
        self.stopped = True

    def at(self, t):
        self.pos = t

    def af(self):
        return f"filters v{self.version}"

    def ready(self, t, lead=cvlive.LEAD):
        return self.ok


@unittest.skipUnless(support.FFMPEG, "needs ffmpeg")
class InTheWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        test_play.OnTheReviewPage.setUpClass.__func__(cls)
        cls.tmp = Path(tempfile.mkdtemp(prefix="cv-live-ui-"))
        cls.video = cls.tmp / "Some Show S01E01.mp4"
        make_video(cls.video, 20)

    @classmethod
    def tearDownClass(cls):
        test_play.OnTheReviewPage.tearDownClass.__func__(cls)
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        self.app.show_setup()
        self.app.update()
        FakeLive.made = []
        self.app.live_words.set(True)
        for k in ("swearing", "mild", "deity"):
            if k in self.app.opts:
                self.app.opts[k].set(True)

    def tearDown(self):
        w = getattr(self.app, "watching", None)
        if w is not None and w.winfo_exists():
            w.finish()
        self.app.update()

    def watch(self, paths=None):
        played = []

        def play(entries, exe=None, wid=None, extra=(), start_at=None, sharpen=None):
            played.append(entries)
            return test_play.FakeProc()
        with mock.patch.object(ui.cvplay, "player", lambda: Path("mpv.exe")), \
                mock.patch.object(ui.cvplay, "play", play), \
                mock.patch.object(ui.cvplay, "Remote", test_play.FakeRemote):
            self.app.watch_files(paths or [str(self.video)])
            for _ in range(2000):
                self.app.update()
                w = getattr(self.app, "watching", None)
                if played and w is not None and w.remote is not None:
                    break
                self.app.after(10)
        return played

    def test_the_box_on_the_card(self):
        self.assertTrue(self.app._live_words_on(), "on unless unticked")

    def test_a_new_video_plays_with_its_language_muted(self):
        played = self.watch()
        e, = played[0]
        self.assertTrue(e["live"])
        self.assertEqual(e["af"], cvplay.LIVE_SILENT, "silent until checked")
        self.assertFalse(e["own_subs"], "its own subtitles would show the words")
        self.assertEqual(e["audio_index"], 1)
        self.assertAlmostEqual(e["duration"], 20.0, delta=0.5)

    def test_unticked_it_plays_as_it_is(self):
        self.app.live_words.set(False)
        e, = self.watch()[0]
        self.assertFalse(e.get("live"))
        self.assertEqual(e["af"], "")
        self.assertFalse(self.app.live_words.get())

    def test_music_and_unreadable_files_play_as_they_are(self):
        odd = self.tmp / "Not a video.mkv"
        odd.write_bytes(b"x" * 10)
        e, = self.watch([str(odd)])[0]
        self.assertFalse(e.get("live"))

    def test_held_until_checked_then_played_and_held_again_after_a_jump(self):
        with mock.patch.object(ui.cvlive, "LiveWords", FakeLive):
            self.watch()
            w = self.app.watching
            r = w.remote
            w._tick()
            self.assertEqual(w.time_lbl.cget("text"),
                             "Checking the language ahead… (waiting for the player)")
            lw, = FakeLive.made
            self.assertTrue(lw.opts.get("swearing"), "the ticks for cleaning")
            self.assertEqual(r.sent, [], "nothing until the script says it's loaded")
            r.state.update({"user-data/cvplay/live": str(self.video).replace("\\", "/"),
                            "time-pos": 0.0, "pause": True, "duration": 20.0})
            w._tick()
            self.assertEqual(r.sent, [("set", "af", "filters v1")])
            self.assertEqual(w.time_lbl.cget("text"), "Checking the language ahead… (listening)")
            lw.ok = True
            w._tick()
            self.assertEqual(r.sent[1:], [("seek", 0.0, "absolute+exact"),
                                          ("set", "pause", "no")])
            r.state.update({"pause": False, "time-pos": 5.0})
            lw.version = 2                      # more checked
            w._tick()
            self.assertEqual(r.sent[3:], [("set", "af", "filters v2")])
            self.assertEqual(lw.pos, 5.0)
            self.assertEqual(w.time_lbl.cget("text"), "0:05 / 0:20")
            lw.ok = False                       # jumped ahead of what's checked
            r.state["time-pos"] = 15.0
            w._tick()
            self.assertEqual(r.sent[4:], [("set", "pause", "yes")])
            self.assertEqual(w.time_lbl.cget("text"), "Checking the language ahead… (listening)")
        w.finish()
        self.assertTrue(lw.stopped, "listening stops with the player")
        # each step of opening is kept for the owner to send (1.0.97)
        steps = ui.Watching.OPENING_LOG.read_text(encoding="utf8")
        for step in ("player window up", "looking for a past cleaning", "read what's in the video",
                     "found the player", "starting the player", "player started",
                     "the player has the video loaded: True", "checked far enough: playing"):
            self.assertIn(step, steps)

    def test_held_too_long_is_noted_once(self):
        """1.0.95: on the owner's laptop a video waited for good; what it was doing is noted
        for the problem note offered next time."""
        notes = []
        with mock.patch.object(ui.cvlive, "LiveWords", FakeLive),                 mock.patch.object(ui, "_add_problem_note", notes.append):
            self.watch()
            w = self.app.watching
            r = w.remote
            r.state.update({"user-data/cvplay/live": str(self.video), "time-pos": 0.0,
                            "pause": True, "duration": 20.0})
            w._tick()
            lw, = FakeLive.made
            lw.stage = cvlive.LOADING
            w._tick()
            self.assertEqual(w.time_lbl.cget("text"),
                             "Checking the language ahead… (getting the listening ready)")
            self.assertEqual(notes, [], "not yet")
            w._live_waits -= w.LIVE_STUCK + 1
            w._tick()
            w._tick()
        self.assertEqual(len(notes), 1, "once")
        self.assertIn("Some Show S01E01.mp4", notes[0])
        self.assertIn("Step: getting the listening ready", notes[0])
        self.assertIn("same: True", notes[0])

    def test_it_says_plainly_if_it_cant(self):
        shown = []

        class Broken(FakeLive):
            def start(self):
                self.failed = "The language couldn't be checked as it plays."
                return self
        with mock.patch.object(ui.cvlive, "LiveWords", Broken), \
                mock.patch.object(ui.messagebox, "showerror",
                                  lambda title, msg, **k: shown.append(msg)), \
                mock.patch.object(ui, "save_details", lambda *a, **k: None):
            self.watch()
            w = self.app.watching
            w._tick()
        self.assertTrue(w.closing)
        self.assertEqual(shown, ["Couldn't mute the language as it plays. The language couldn't "
                                 "be checked as it plays. Start cleaning checks it fully "
                                 "instead."])


class Shipped(unittest.TestCase):
    def test_goes_out_with_updates(self):
        files = json.loads((Path(cvplay.HERE) / "version.json").read_text("utf8"))["files"]
        self.assertIn("cvlive.py", files)


if __name__ == "__main__":
    unittest.main()
