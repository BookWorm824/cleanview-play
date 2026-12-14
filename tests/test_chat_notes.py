"""What they tell the chat to keep in mind from now on (the tester, 2026-10-30: he explained Aladdin
was different and the chat said it couldn't change what it looks for). The chat now keeps it
as a note, for that movie or show, or for everything, and later checks follow it. Also the
review page's way back to the start page without saving."""
import unittest

import support  # noqa: F401  (sets up the sandbox first)
import cleanview as engine
import cleanview_claude as cc
import cleanview_learn as learn


class Notes(unittest.TestCase):

    def setUp(self):
        for f in learn.DIR.glob("*.json"):
            f.unlink()
        # their own notes only: the built-in ones for everyone (shared_learned.json's
        # general notes, e.g. the drug store one) come first and are tested elsewhere
        gen = learn.shared()["general"]
        had = gen.pop("notes", None)
        self.addCleanup(lambda: gen.__setitem__("notes", had) if had is not None else None)

    def test_a_movie_note_is_for_that_movie(self):
        self.assertTrue(learn.add_note("_movies@kids", "The Genie's magic is fine.", "Aladdin (1992)"))
        self.assertEqual(learn.notes("_movies@kids", "Aladdin (1992)"), ["The Genie's magic is fine."])
        self.assertEqual(learn.notes("_movies@kids", "Frozen (2013)"), [])

    def test_a_show_note_is_for_every_episode(self):
        learn.add_note("gummi-bears@kids", "Cartoon bonks on the head are fine.", "Gummi Bears")
        self.assertEqual(learn.notes("gummi-bears@kids", "anything"),
                         ["Cartoon bonks on the head are fine."])
        self.assertEqual(learn.notes("made-up-show", "Made Up"), [])

    def test_a_note_for_everything_is_for_that_age(self):
        learn.add_note("_movies@kids", "Never mute 'gosh'.", "Aladdin (1992)", everywhere=True)
        self.assertEqual(learn.notes("made-up-show@kids", "Made Up"), ["Never mute 'gosh'."])
        self.assertEqual(learn.notes("_movies@kids", "Frozen (2013)"), ["Never mute 'gosh'."])
        self.assertEqual(learn.notes("made-up-show", "Made Up"), [])    # what she watches herself

    def test_checked_lessons_come_with_updates(self):
        """Lessons checked from the reports sent in ship in shared_learned.json, so every
        copy's AI follows them (a wrong scene flag can't be taught as a line)."""
        s = learn.shared()
        saved = (list(s["general"].get("notes", [])), dict(s["shows"]))
        try:
            s["general"]["notes"] = ["Two people only talking in bed is not a sex scene."]
            s["shows"]["castle"] = {"notes": ["Crime-scene bodies are graphic, not gore."]}
            s["shows"]["_movies"] = {"notes": [{"text": "The Genie's magic is fine.",
                                                "title": "Aladdin (1992)"}]}
            self.assertEqual(learn.notes("castle@kids", "Castle"),
                             ["Two people only talking in bed is not a sex scene.",
                              "Crime-scene bodies are graphic, not gore."])
            self.assertIn("The Genie's magic is fine.", learn.notes("_movies@kids", "Aladdin (1992)"))
            self.assertNotIn("The Genie's magic is fine.", learn.notes("_movies", "Frozen"))
        finally:
            s["general"]["notes"], s["shows"] = saved[0], saved[1]
            if not saved[0]:
                s["general"].pop("notes")

    def test_merge_carries_lessons(self):
        import importlib.util
        from pathlib import Path
        spec = importlib.util.spec_from_file_location(
            "merge_learned", Path(__file__).resolve().parent.parent / "tools" / "merge_learned.py")
        ml = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ml)
        shared = {"shows": {}, "general": {}}
        ml.merge(shared, {"general": {"notes": ["A rule for all."]},
                          "shows": {"castle": {"muted": [], "kept": [], "notes": ["A rule."]}}})
        self.assertEqual(shared["general"]["notes"], ["A rule for all."])
        self.assertEqual(shared["shows"]["castle"]["notes"], ["A rule."])

    def test_said_twice_kept_once(self):
        self.assertTrue(learn.add_note("made-up-show", "Slapstick is fine."))
        self.assertFalse(learn.add_note("made-up-show", "slapstick is fine."))
        self.assertEqual(len(learn.notes("made-up-show")), 1)

    def test_every_later_check_is_told(self):
        learn.add_note("_movies@kids", "The Genie's magic is fine.", "Aladdin (1992)")
        ex = learn.examples("_movies@kids", title="Aladdin (1992)")
        self.assertEqual(ex["notes"], ["The Genie's magic is fine."])
        self.assertIn("The Genie's magic is fine.", cc._examples(ex))   # dialogue + final review
        self.assertEqual(engine.title_name(r"D:\Movies\Aladdin (1992).mkv"), "Aladdin (1992)")


class Chat(unittest.TestCase):

    def setUp(self):
        self.asked = []
        self.real = cc.ask

        def ask(prompt, schema, stdin_text="", system=None, session=None, keep=False, **k):
            self.asked.append((prompt, schema))
            return {"reply": "OK, I'll keep the Genie's magic from now on.", "tick": [],
                    "untick": [], "mute_lines": [], "mute_words": [], "cut_scenes": [],
                    "cut_times": [],
                    "remember": [{"note": "The Genie's magic is fine.", "for": "this"},
                                 {"note": "  ", "for": "everything"}]}, "s1"
        cc.ask = ask

    def tearDown(self):
        cc.ask = self.real

    def test_the_chat_can_keep_what_they_explain(self):
        self.assertIn("remember", cc.CHAT_SCHEMA["required"])
        self.assertIn("CAN learn", cc.CHAT_HOW)
        st = {"dialogue": [{"s": 0, "e": 2, "text": "Phenomenal cosmic powers!"}],
              "scenes": [], "lines": [], "mutes": []}
        reply, acts, items, sid = cc.chat("It's Aladdin, the magic is fine", st,
                                          notes=["Never mute 'gosh'."])
        self.assertEqual(acts["remember"], [("The Genie's magic is fine.", False)])
        self.assertIn("Never mute 'gosh'.", self.asked[0][0])   # it's told the earlier ones


class Lessons(unittest.TestCase):
    """The tester (1.18.1): told it the couple in bed were only talking, the chat unticked the
    scene but kept no lesson, and the picture check had cut it for "two people in bed"."""

    def test_a_correction_is_a_lesson(self):
        self.assertIn("whenever they correct a call", cc.CHAT_HOW)
        self.assertIn("not a sex scene", cc.CHAT_HOW)

    def test_two_people_in_bed_talking_is_not_a_sex_scene(self):
        self.assertIn("in bed talking", cc.PIC_RULES)
        self.assertNotIn("a couple in bed", engine.picture_wanted({"sex": True}))


class SexScenesByContext(unittest.TestCase):
    """The owner (2026-10-30): in bed isn't a sex scene by itself, but a sex scene can be people
    sitting with their clothes on, so look at the context; and look for oral sex and
    touching too."""

    def test_judged_by_context_not_clothes(self):
        self.assertIn("even fully clothed", cc.PIC_RULES)
        self.assertIn("the dialogue and sounds decide", cc.PIC_RULES)
        self.assertIn("context", engine.picture_wanted({"sex": True}))

    def test_oral_sex_and_touching(self):
        for text in (cc.PIC_RULES, engine.picture_wanted({"sex": True}), cc.TYPE_TEXT["sexref"]):
            self.assertIn("oral sex", text)
        self.assertIn("private parts", cc.PIC_RULES)
        import cleanview_ai as ai
        self.assertIn("oral sex", ai.LOOK["bed"][0])
        self.assertIn("oral sex", ai.LINE_TYPES["sexref"])

    def test_what_is_said_and_heard_goes_with_the_stills(self):
        asr = [{"t": "Was", "s": 10.0}, {"t": "this", "s": 10.3}, {"t": "a", "s": 10.5},
               {"t": "bad", "s": 10.6}, {"t": "idea?", "s": 10.8}, {"t": "later", "s": 90.0}]
        cues = [{"s": 12.0, "e": 13.0, "text": "[moaning]"}]
        heard = engine.heard_between(asr, cues, 0, 40)
        self.assertEqual(heard, 'said: "Was this a bad idea?"; sounds: moaning')
        asked = []
        real = cc.ask
        cc.ask = lambda prompt, schema, images=None, **k: (asked.append((prompt, images)) or
                                                           ({"found": []}, None))
        try:
            cc.picture_review([("sheet1.jpg", 0)], "sex scenes",
                              context=lambda a, b: engine.heard_between(asr, cues, a, b))
        finally:
            cc.ask = real
        prompt, images = asked[0]
        self.assertIn('said: "Was this a bad idea?"', images[0][0])
        self.assertIn("use them as context", prompt)

    def test_picture_checks_follow_the_lessons(self):
        import inspect
        self.assertIn("wanted = pictures_wanted(path, o)", inspect.getsource(engine.look_at_picture))
        self.assertIn("wanted = pictures_wanted(path, o)", inspect.getsource(engine.whole_picture))
        self.assertIn("learn.notes(learned_key(path, o)", inspect.getsource(engine.pictures_wanted))
        self.assertEqual(engine.learned_key(r"D:\Movies\Aladdin (1992).mkv", {"profile": "kids"}),
                         "_movies@kids")


class ReligionIsNotAnExclamation(unittest.TestCase):
    """The Resident: "Thank God", "Dear God" got the whole line muted as religious talk;
    the God's-name words are muted on their own. Idioms aren't religion either."""

    def test_definitions(self):
        import cleanview_ai as ai
        for text in (cc.TYPE_TEXT["religion"], ai.LINE_TYPES["religion"]):
            self.assertIn("thank god", text.lower())
            self.assertIn("match", text)


class ViolenceCalls(unittest.TestCase):
    """The owner (2026-10-30): blood from an accident is Disturbing (The Blind Side's car
    wreck); a killing heard but not seen is Violence (Bambi's mother)."""

    def test_accident_blood_is_its_own_box(self):
        # was Disturbing; its own box since 1.18.200 (the owner: "add a tick for just blood
        # from accidents that is default off for teens adults")
        self.assertIn("from an accident", cc.PIC_RULES)
        self.assertIn("accident blood", cc.VIOLENCE_LEVELS)
        self.assertIn("accident", engine.picture_wanted({"accidents": True}))
        self.assertNotIn("accident", engine.picture_wanted({"disturbing": True,
                                                            "accidents": False}))
        self.assertNotIn("accident", engine.OPT_TEXT["disturbing"])
        self.assertIn("accident", engine.OPT_TEXT["accidents"])

    def test_off_screen_killing_is_violence(self):
        import inspect
        self.assertIn("off screen but is clearly heard", cc.PIC_RULES)
        self.assertIn("A killing heard but not seen", inspect.getsource(cc.review))


class SameSexIsTwoMenOrTwoWomen(unittest.TestCase):
    """CleanListen 1.10.1: its local AI put a man and a woman's romance under same-sex."""

    def test_a_man_and_a_woman_is_not_same_sex(self):
        import cleanview_ai as ai
        for text in (cc.TYPE_TEXT["samesex"], ai.LINE_TYPES["samesex"]):
            self.assertIn("a man and a woman together", text)


class CountedOnce(unittest.TestCase):

    def setUp(self):
        for f in learn.DIR.glob("*.json"):
            f.unlink()

    def test_leaving_and_coming_back_counts_each_choice_once(self):
        sc = {"kind": ["Sex scene"], "_shown": True}
        w = {"word": "damn", "_shown": False}
        for _ in range(3):                         # back to start, pick up, back again...
            learn.record("castle", [], [], [], [sc], [False], [], [w], [True])
        d = learn.load("castle")
        self.assertEqual(d["scenes"]["Sex scene"], {"cut": 0, "kept": 1})
        self.assertEqual(d["words"]["damn"], {"muted": 1, "kept": 0})
        learn.record("castle", [], [], [], [sc], [True], [], [w], [True])   # she changed it
        d = learn.load("castle")
        self.assertEqual(d["scenes"]["Sex scene"], {"cut": 1, "kept": 0})


class PictureCheckFollowsNotes(unittest.TestCase):
    """The tester, 2026-11-04: he corrects scenes in the chat to teach the AI on this PC, so the
    local picture check gets what the chat was told too."""

    def look(self, notes):
        import cleanview_ai as ai
        asked, real = [], ai.chat
        ai.chat = lambda prompt, images=None, schema=None, **k: (
            asked.append(prompt) or {"see": "a crime scene", "level": "blood", "clear": True})
        try:
            c = {"cat": "gore", "frames": [1.0]}
            ai.second_look([c], lambda c: ["frame"], notes=notes)
        finally:
            ai.chat = real
        return asked[0], c["verdict"]

    def test_notes_go_to_the_picture_check(self):
        prompt, verdict = self.look(["Crime scenes with blood are Graphic, not Gore."])
        self.assertIn("Crime scenes with blood are Graphic, not Gore.", prompt)
        self.assertEqual(verdict["level"], "graphic")

    def test_no_notes_same_question_as_before(self):
        import cleanview_ai as ai
        prompt, _ = self.look([])
        self.assertNotIn("The family has told", prompt)
        self.assertTrue(prompt.startswith(ai.PREFACE + ai.LOOK["gore"][0] + ai.CLEAR_ASK))

    def test_analyze_passes_them(self):
        import inspect
        src = inspect.getsource(engine.analyze)
        self.assertIn("told = learn.notes(", src)
        self.assertEqual(src.count("notes=told"), 3,
                         "the closer look, the nudity check and the flirting check")


class BackToStart(unittest.TestCase):

    def test_back_to_start_keeps_the_review(self):
        from test_ui import Window, ui
        Window.setUpClass()
        try:
            app = Window.app
            support.write_review()
            self.assertTrue(app._resume())
            app.update()
            texts = [w.cget("text") for w in app.footer.winfo_children()
                     if isinstance(w, ui.ttk.Button)]
            self.assertIn("\u25c0 Back to start", texts)
            app._forget_session()
            learned = []
            real = ui.learn.record
            ui.learn.record = lambda key, *a, **k: learned.append((key, k.get("video")))
            try:
                app._back_to_start()
            finally:
                ui.learn.record = real
            app.update()
            self.assertEqual(app.page_name, "setup")
            self.assertTrue(app.SESSION.exists(), "Pick up where I left off opens it again")
            self.assertTrue(learned, "her ticks are learned without saving a copy")
            self.assertTrue(all(v for _, v in learned), "for that video too (its scenes)")
        finally:
            Window.tearDownClass()

    def test_the_videos_name_is_on_the_review_page(self):
        """The tester: after cleaning you don't know which movie it was."""
        from test_ui import Window, ui
        Window.setUpClass()
        try:
            app = Window.app
            support.write_review()
            self.assertTrue(app._resume())
            app.update()
            texts = [w.cget("text") for w in app.page.winfo_children()
                     if isinstance(w, ui.tk.Label)]
            self.assertIn("Sample Show S01E01", texts)
        finally:
            Window.tearDownClass()

    def test_questions_chime(self):
        from test_ui import ui
        import inspect
        src = inspect.getsource(ui.App._send_in)
        self.assertLess(src.index("chime()"), src.index("askyesno"))


if __name__ == "__main__":
    unittest.main()
