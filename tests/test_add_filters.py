"""Filters ticked after a scan are added to it (1.18.182; the owner, 2026-12-08: "there needs to be
a way I can rerun episodes with filters I forgot - example this morning I ran some episodes but
forgot the loud music and I want to run just that, but I don't want to reset all the
filters")."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support
import cleanview as engine
import cleanview_ai as ai
import test_timing as TT
from test_ui import ui
from test_reuse_scan import OPTS, old_scan

GROUPS = ("swearing", "mild")


class WhatWasAdded(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        self.video = self.work / "Forest Gump.mp4"
        (self.work / "analysis.json").write_text(json.dumps(old_scan(self.video)))

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, opts=OPTS, groups=GROUPS):
        got = engine.scan_to_add(self.work, str(self.video), opts, list(groups))
        return got and got[1]

    def test_loud_music_ticked_since(self):
        self.assertEqual(self.add(dict(OPTS, loudmusic=True)),
                         {"opts": ["loudmusic"], "groups": [], "words": []})

    def test_the_same_choices_are_not_an_addition(self):
        self.assertIsNone(self.add())             # (the scan is used as it is: saved_scan)

    def test_something_unticked_is_a_new_scan(self):
        self.assertIsNone(self.add(dict(OPTS, loudmusic=True, sexref=False)))

    def test_other_settings_changed_are_a_new_scan(self):
        self.assertIsNone(self.add(dict(OPTS, loudmusic=True, reader="claude")))
        self.assertIsNone(self.add(dict(OPTS, loudmusic=True, profile="adults")))
        self.assertIsNone(self.add(dict(OPTS, loudmusic=True), groups=("swearing",)))

    def test_word_groups_words_and_kissing(self):
        self.assertEqual(self.add(groups=GROUPS + ("deity",)),
                         {"opts": [], "groups": ["deity"], "words": []})
        self.assertEqual(self.add(dict(OPTS, mywords=["Grow some stones"]))["words"],
                         ["Grow some stones"])
        self.assertEqual(self.add(dict(OPTS, kiss_os="passionate"))["opts"], ["kiss_os"])

    def test_a_holiday_box(self):
        got = self.add(dict(OPTS, holidays=True))
        self.assertIn("holidays", got["opts"])
        self.assertIn("christmas", got["opts"])

    def test_only_whats_added_is_looked_for(self):
        o = engine.adding_opts(dict(OPTS, loudmusic=True),
                               {"opts": ["loudmusic"], "groups": [], "words": []})
        on = {k for k, v in o.items() if v is True and engine._bool_filter(k)
              and not k.startswith("religion_")}      # (only count with "religion")
        self.assertEqual(on, {"loudmusic"})
        self.assertEqual((o["kiss_os"], o["kiss_ss"]), ("off", "off"))
        self.assertEqual(o["reader"], OPTS["reader"])
        self.assertEqual(o["profile"], "kids")

    def test_no_final_review_for_loud_music_alone(self):
        """On her Rookie S1E2 (read by Claude) the final review was asked about the whole
        dialogue with nothing to judge."""
        music = {"opts": ["loudmusic"], "groups": [], "words": []}
        self.assertTrue(engine.adding_opts(dict(OPTS, loudmusic=True), music)
                        .get("no_final_review"))
        more = {"opts": ["crude", "loudmusic"], "groups": [], "words": []}
        self.assertFalse(engine.adding_opts(dict(OPTS, loudmusic=True, crude=True), more)
                         .get("no_final_review"))
        self.assertFalse(engine.adding_opts(dict(OPTS, loudmusic=True),
                                            dict(music, groups=["deity"])).get("no_final_review"))


def found_for_music():
    """What looking for only loud music finds."""
    return {"mutes": [], "lines": [], "scenes": [], "blurs": [],
            "quiet": [{"id": 1, "s": 300.0, "e": 330.0, "kind": "Loud music", "level": 0.25}],
            "notes": ["Checked with: listening to the dialogue, sound check.",
                      "Nothing picture-related was chosen, so the picture wasn't looked at.",
                      "Loud music: 0 stretch(es) of hard rock...", "Took 1 min: sound 0.5."],
            "scan": {"minutes": {"sound": 0.5}}}


class Merged(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        self.video = self.work / "Forest Gump.mp4"
        self.old = old_scan(self.video)
        self.old["scenes"] = [{"id": 1, "s": 10.0, "e": 20.0, "kind": ["Nudity"],
                               "cut": False, "thumbs": ["1_0.png"]}]
        self.old["mutes"] = [{"s": 50.0, "e": 50.4, "raw": "damn", "cat": "mild", "keep": True}]
        (self.work / "analysis.json").write_text(json.dumps(self.old))
        self.opts = dict(OPTS, loudmusic=True)
        self.added = {"opts": ["loudmusic"], "groups": [], "words": []}

    def tearDown(self):
        self.tmp.cleanup()

    def test_loud_music_added_and_her_ticks_kept(self):
        st, stills = engine.merge_added(self.old, found_for_music(), self.opts, list(GROUPS),
                                        self.added)
        self.assertEqual(len(st["quiet"]), 1)
        self.assertFalse(st["lines"][0]["mute"])            # she unticked it: still unticked
        self.assertFalse(st["scenes"][0]["cut"])
        self.assertTrue(st["mutes"][0]["keep"])
        self.assertEqual(stills, [])
        self.assertTrue(st["opts"]["loudmusic"])
        self.assertIn("Added to the earlier scan, with your ticks from before kept: "
                      "1 stretch of loud music.", st["notes"])
        self.assertFalse(any(n.startswith("Took 1 min") for n in st["notes"]))
        # the short look's notes about the whole scan aren't the earlier scan's
        self.assertNotIn("Nothing picture-related was chosen, so the picture wasn't looked at.",
                         st["notes"])
        self.assertEqual(sum(n.startswith("Checked with") for n in st["notes"]),
                         sum(n.startswith("Checked with") for n in self.old["notes"]))
        self.assertIn("Loud music: 0 stretch(es) of hard rock...", st["notes"])

    def test_next_time_it_counts_as_made_with_these_choices(self):
        st, _ = engine.merge_added(self.old, found_for_music(), self.opts, list(GROUPS),
                                   self.added)
        (self.work / "analysis.json").write_text(json.dumps(st))
        self.assertIsNotNone(engine.saved_scan(self.work, str(self.video), self.opts,
                                               list(GROUPS)))
        self.assertIsNone(engine.scan_to_add(self.work, str(self.video), self.opts,
                                             list(GROUPS)))

    def test_new_scenes_numbered_after_and_stills_made_again(self):
        new = found_for_music()
        new["scenes"] = [{"id": 1, "s": 100.0, "e": 110.0, "kind": ["Smoking"], "cut": True,
                          "thumbs": ["1_0.png"]}]
        st, stills = engine.merge_added(self.old, new, dict(self.opts, smoking=True),
                                        list(GROUPS), {"opts": ["loudmusic", "smoking"],
                                                       "groups": [], "words": []})
        self.assertEqual([sc["id"] for sc in st["scenes"]], [1, 2])
        # the look wrote its scene's stills as 1_*.png, over the earlier scene 1's
        self.assertEqual(sorted(sc["id"] for sc in stills), [1, 2])
        self.assertNotIn("thumbs", st["scenes"][1])

    def test_a_line_found_again_gets_the_filter_too(self):
        new = found_for_music()
        line = dict(self.old["lines"][0], id=1, types=["crude"], mute=True, idx=4)
        self.old["lines"][0]["idx"] = 4
        new["lines"] = [line]
        st, _ = engine.merge_added(self.old, new, dict(self.opts, crude=True), list(GROUPS),
                                   {"opts": ["crude", "loudmusic"], "groups": [], "words": []})
        self.assertEqual(len(st["lines"]), 1)
        self.assertEqual(st["lines"][0]["types"], ["crude", "sexref"])
        self.assertFalse(st["lines"][0]["mute"])            # as she left it

    def test_add_filters_saves_and_keeps_the_earlier_scan(self):
        seen = {}

        def look(path, workdir, groups=(), opts=None, **k):
            seen.update(groups=groups, opts=opts)
            st = found_for_music()
            (Path(workdir) / "analysis.json").write_text(json.dumps(st))
            return st
        with mock.patch.object(engine, "analyze", look), \
                mock.patch.object(engine, "make_thumbs", lambda *a, **k: None):
            st = engine.add_filters(str(self.video), str(self.work), list(GROUPS), self.opts,
                                    self.added)
        self.assertEqual(seen["groups"], [])
        self.assertFalse(seen["opts"]["sexref"])
        self.assertTrue(seen["opts"]["loudmusic"])
        kept = json.loads((self.work / "analysis.json").read_text())
        self.assertEqual(len(kept["quiet"]), 1)
        self.assertEqual(len(kept["dialogue"]), len(self.old["dialogue"]))
        self.assertEqual(kept["lines"][0]["types"], st["lines"][0]["types"])
        self.assertTrue((self.work / "before_adding.json").exists())

    def test_a_failed_look_leaves_the_earlier_scan(self):
        def look(path, workdir, **k):
            st = found_for_music()          # analyze() saves its own, only what it looked for
            (Path(workdir) / "analysis.json").write_text(json.dumps(st))
            return st
        with mock.patch.object(engine, "analyze", look), \
                mock.patch.object(engine, "add_new_lessons",
                                  mock.Mock(side_effect=OSError("disk full"))):
            with self.assertRaises(OSError):
                engine.add_filters(str(self.video), str(self.work), list(GROUPS), self.opts,
                                   self.added)
        kept = json.loads((self.work / "analysis.json").read_text())
        self.assertEqual(kept["lines"], self.old["lines"])
        self.assertEqual(kept["quiet"], [])


class ThroughAWholeScan(unittest.TestCase):
    """A whole analyze() (stand-ins for the slow parts), then loud music added to it."""

    @classmethod
    def setUpClass(cls):
        cls.video = support.SANDBOX / "Added Filters Movie.mp4"
        if not cls.video.exists():
            TT.ffmpeg("-f", "lavfi", "-i", "testsrc=size=64x48:rate=10:duration=20", "-f",
                     "lavfi", "-i", "sine=frequency=300:duration=20", "-c:v", "libx264",
                     "-c:a", "aac", "-shortest", cls.video)

    def run_engine(self, fn, pictures=True):
        lines = [{"s": 1.0, "e": 2.5, "text": "We're talking about five little points here."},
                 {"s": 3.0, "e": 4.0, "text": "Damn, he's on vacation."},
                 {"s": 16.0, "e": 17.5, "text": "Finally, he had to try."}]
        asr = [{"t": w, "s": 3.0 + 0.3 * k, "e": 3.2 + 0.3 * k}
               for k, w in enumerate("damn he's on vacation".split())]
        n = int(20 * engine.VISUAL_FPS)
        vis = {"version": engine.PICTURE_VERSION, "fps": engine.VISUAL_FPS,
               "classes": list(engine.KEEP), "scores": [[0.0] * len(engine.KEEP)] * n,
               "lum": [[120.0, 40.0]] * n, "lifted": [], "notes": []}
        found = [{"s": 0.5, "e": 2.0, "kind": ["Nudity"], "why": "a stand-in find"}] if pictures else []
        heard = []

        def transcribe(*a, **k):
            heard.append(1)
            return asr
        sound = {"labels": list(engine.MUSIC_SOUNDS) + list(engine.LOOK_ALIKE_SOUNDS),
                 "db": [], "windows": [], "found": []}
        music = [{"id": 1, "s": 12.0, "e": 15.0, "kind": "Loud music", "level": 0.25}]
        with mock.patch.object(ai, "start_ollama", lambda *a, **k: True), \
                mock.patch.object(ai, "choose_models", lambda: True), \
                mock.patch.object(ai, "clip_ready", lambda: False), \
                mock.patch.object(ai, "on_graphics_card", lambda model=None: True), \
                mock.patch.object(ai, "free_memory", lambda: None), \
                mock.patch.object(ai, "dialogue_lines", lambda *a, **k: [dict(l) for l in lines]), \
                mock.patch.object(ai, "romance_scenes", lambda *a, **k: []), \
                mock.patch.object(engine, "available_memory_gb", lambda: 16.0), \
                mock.patch.object(engine, "load_listeners", lambda *a: [None]), \
                mock.patch.object(engine, "transcribe", transcribe), \
                mock.patch.object(engine, "load_tagger", lambda *a, **k: None), \
                mock.patch.object(engine, "sound_scan", lambda *a, **k: sound), \
                mock.patch.object(engine, "loud_music", lambda *a, **k: [dict(m) for m in music]), \
                mock.patch.object(engine, "fetch_subtitles",
                                  lambda *a, **k: ([], "", None, "none online")), \
                mock.patch.object(engine, "visual_scan", lambda *a, **k: vis), \
                mock.patch.object(engine, "find_voices", lambda *a, **k: [{"g": "m", "spk": 1}
                                                                           for _ in lines]), \
                mock.patch.object(engine, "find_lines", lambda *a, **k: ([], "the AI helper")), \
                mock.patch.object(engine, "decide_picture_scenes",
                                  lambda *a, **k: [dict(f) for f in found]), \
                mock.patch.object(engine, "make_thumbs", lambda *a, **k: None):
            return fn(), heard

    def test_loud_music_added_to_a_whole_scan(self):
        work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        first = {"nudity": True, "sexref": True, "sex": False, "violence": False,
                 "loudmusic": False, "ai": True, "reader": "local", "autosubs": True,
                 "look": True, "profile": "adults"}
        st, _ = self.run_engine(lambda: engine.analyze(
            str(self.video), str(work), groups=["mild"], opts=first,
            progress=lambda f, m: None, log=lambda m: None))
        self.assertTrue(st["mutes"])
        st["scenes"][0]["cut"] = False                  # her untick in the review
        st["mutes"][0]["keep"] = True
        (work / "analysis.json").write_text(json.dumps(st))
        now = dict(first, loudmusic=True)
        got = engine.scan_to_add(work, str(self.video), now, ["mild"])
        self.assertEqual(got[1]["opts"], ["loudmusic"])
        merged, heard = self.run_engine(lambda: engine.add_filters(
            str(self.video), str(work), ["mild"], now, got[1], progress=lambda f, m: None,
            log=lambda m: None), pictures=False)   # (no picture filter added)
        self.assertEqual(heard, [])                      # the speech kept from before
        self.assertEqual(len(merged["quiet"]), 1)
        self.assertEqual(len(merged["scenes"]), len(st["scenes"]))
        self.assertFalse(merged["scenes"][0]["cut"])
        self.assertTrue(merged["mutes"][0]["keep"])
        self.assertEqual(len(merged["mutes"]), len(st["mutes"]))
        self.assertIsNotNone(engine.saved_scan(work, str(self.video), now, ["mild"]))


class TheQuestion(unittest.TestCase):
    def test_names(self):
        self.assertEqual(ui.added_names({"opts": ["loudmusic"], "groups": []}), "Loud music")
        self.assertEqual(ui.added_names({"opts": ["loudmusic"], "groups": ["slurs"],
                                           "words": ["x"]}),
                         "Loud music, Slurs and your own words")
        self.assertEqual(ui.added_names({"opts": ["holidays", "christmas", "easter"]}),
                         "Holidays")

    def test_the_question(self):
        q = ui.add_ask(3, 3, "Loud music")
        self.assertIn("All 3 of these videos were scanned before without Loud music", q)
        self.assertIn("your ticks, stay as they were", q)
        self.assertIn("scan again from the start", q)


class InTheWindow(unittest.TestCase):
    """Start cleaning asks, and Yes sends the worker to add just that."""

    @classmethod
    def setUpClass(cls):
        import tkinter as tk
        cls.real = (ui.App._check_update, ui.App._check_every_ai, ui.messagebox.askyesno,
                    ui.VQ.Workers, engine.online)
        ui.App._check_update = lambda self, manual=False: None
        ui.App._check_every_ai = lambda self: None
        engine.online = lambda *a, **k: True
        try:
            cls.app = ui.App()
        except tk.TclError as ex:
            cls.put_back()
            raise unittest.SkipTest(f"no screen to draw on ({ex})")
        cls.app.update()

    @classmethod
    def put_back(cls):
        (ui.App._check_update, ui.App._check_every_ai, ui.messagebox.askyesno,
         ui.VQ.Workers, engine.online) = cls.real

    @classmethod
    def tearDownClass(cls):
        try:
            cls.app.destroy()
        except Exception:
            pass
        cls.put_back()

    def test_asked_and_sent_to_the_worker(self):
        import hashlib
        import queue
        video = Path(tempfile.mkdtemp(dir=support.SANDBOX)) / "Forest Gump.mp4"
        video.write_bytes(b"x" * 100)
        key = hashlib.sha1(f"{video}:{video.stat().st_size}".encode()).hexdigest()[:16]
        work = ui.APP_DATA / "views" / key
        work.mkdir(parents=True, exist_ok=True)
        (work / "analysis.json").write_text(json.dumps(old_scan(video)))
        asked = []
        ui.messagebox.askyesno = lambda title, msg, **k: asked.append(msg) or True
        app = self.app
        app.videos, app.outdir = [str(video)], str(video.parent)
        app.scan_opts, app.groups = dict(OPTS, loudmusic=True), list(GROUPS)
        app._save_settings = lambda: None
        self.assertTrue(app._start_jobs())
        self.assertEqual(len(asked), 1)
        self.assertIn("This video was scanned before without Loud music", asked[0])
        self.assertEqual(app.jobs[0]["add"]["opts"], ["loudmusic"])
        self.assertNotIn("reuse", app.jobs[0])
        specs = []

        class Workers:
            def __init__(self, on_event):
                pass

            def start(self, k, spec):
                specs.append(spec)
                raise RuntimeError("(not run here)")

            def stop_all(self):
                pass
        ui.VQ.Workers = Workers
        app.cancel_flag = app.stop_after = False
        app.at_once = 1
        app.q = queue.Queue()
        app.scan_opts["ai"] = False          # (no AI helper started for this)
        app._run_workers(getattr(app, "run", 0), app.jobs)
        self.assertEqual(specs[0]["add"]["opts"], ["loudmusic"])
        self.assertTrue(specs[0]["opts"]["loudmusic"])


if __name__ == "__main__":
    unittest.main()
