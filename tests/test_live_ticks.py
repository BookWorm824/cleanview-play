"""The age and word boxes under "Mute bad language as it plays" on step 1's Just want to watch
card (Play 1.0.94; the owner: "should we have a small tick box like cleanstream right next to
turning on?", then "Yes, linked"): they are step 2's own ticks, so a change in either place is
the same change. The window is see-through (support.py); nothing plays."""
import os
import time
import unittest

import support  # noqa: F401  (see-through windows, no sounds)
import test_play

ui = test_play.ui


def ticks_in(w, out=None):
    out = [] if out is None else out
    for c in w.winfo_children():
        if isinstance(c, ui.ttk.Checkbutton):
            out.append(c)
        ticks_in(c, out)
    return out


class LinkedTicks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        test_play.OnTheReviewPage.setUpClass.__func__(cls)

    @classmethod
    def tearDownClass(cls):
        test_play.OnTheReviewPage.tearDownClass.__func__(cls)

    def setUp(self):
        self.app.show_setup()
        self.app.update()
        self.app.live_words.set(True)

    def boxes(self):
        return {str(t.cget("text")): t for t in ticks_in(self.app.live_box)}

    def test_every_word_box_is_there_by_its_short_name(self):
        self.assertEqual(set(self.boxes()), {label for _, label in ui.LIVE_WORD_BOXES})
        for key, _ in ui.LIVE_WORD_BOXES:
            self.assertIn(key, self.app.opts, f"{key} is one of step 2's boxes")

    def test_a_tick_here_is_a_tick_on_step_2_and_back(self):
        box = self.boxes()["Soft substitutes"]
        var = self.app.opts["minced"]
        self.assertEqual(str(box.cget("variable")), str(var), "the very same tick")
        var.set(False)
        box.invoke()
        self.assertTrue(var.get())
        self.assertTrue(self.app._current_opts()["minced"], "what Start cleaning and watching use")
        var.set(False)
        self.app.update()
        self.assertNotIn("selected", box.state())

    def test_the_age_is_step_2s_age(self):
        old = self.app.profile
        try:
            self.app.opts["rude"].set(True)
            self.app.profile_var.set("adults" if old != "adults" else "teens")
            self.app._profile_changed()
            self.app.update()
            self.assertEqual(self.app.profile, self.app.profile_var.get())
            want = ui.PRESETS[self.app.profile]["rude"]
            self.assertEqual(self.app.opts["rude"].get(), self.app.profiles[self.app.profile]
                             .get("rude", want), "that age's own ticks show")
        finally:
            self.app.profile_var.set(old)
            self.app._profile_changed()

    def test_greyed_while_the_main_box_is_unticked(self):
        self.app.live_words.set(False)
        self.app.update()
        for t in self.boxes().values():
            self.assertIn("disabled", t.state())
        self.app.live_words.set(True)
        self.app.update()
        for t in self.boxes().values():
            self.assertNotIn("disabled", t.state())

    def test_built_again_at_another_text_size(self):
        old = self.app.text_size
        other = next(n for n in ui.TEXT_SIZES if n != old)
        try:
            self.app._set_text_size(other)
            self.app.update()
            self.assertEqual(len(self.boxes()), len(ui.LIVE_WORD_BOXES))
        finally:
            self.app._set_text_size(old)
            self.app.update()

    def test_the_card_fits_at_every_text_size(self):
        """Nothing on the card squeezed narrower than it needs (an age row beside the buttons
        pushed them half off the card)."""
        old = self.app.text_size
        self.app.geometry("940x800")        # the usual size; bigger text grows it
        try:
            for name in ui.TEXT_SIZES:
                self.app._set_text_size(name)
                self.app._go_step(1)
                for _ in range(3):
                    self.app.update()
                for w in (self.app.live_box, self.app.watch_btn.master):
                    inside = None
                    while w is not None and w is not self.app:
                        if isinstance(w, ui.tk.Canvas):     # a card or a scroll area
                            if inside is not None:
                                self.assertLessEqual(inside.winfo_width(), w.winfo_width() + 1,
                                                     f"{name}: {inside} runs past its edge")
                        else:
                            self.assertGreaterEqual(w.winfo_width() + 1, w.winfo_reqwidth(),
                                                    f"{name}: {w} is squeezed")
                        inside, w = w, w.master
                    btn = self.app.watch_btn
                    card = btn.master.master.master             # buttons, top, the card's body
                    self.assertLessEqual(btn.winfo_rootx() + btn.winfo_width(),
                                         card.winfo_rootx() + card.winfo_width() + 1,
                                         f"{name}: Watch a video... runs off the card")
        finally:
            self.app._set_text_size(old)
            self.app.update()

    def test_the_update_notes_timer_leaves_the_small_print(self):
        """Its label was first named "said", as the update note's is in the same function, and
        the note's timer took it away instead of the note."""
        def labels(w):
            out = [str(w.cget("text"))] if isinstance(w, ui.tk.Label) else []
            for c in w.winfo_children():
                out += labels(c)
            return out
        saved = ui.UPDATED_SHOWN_SECS
        try:
            ui.UPDATED_SHOWN_SECS = 0.3
            os.environ["CLEANVIEW_UPDATED"] = "CleanView was updated to version 9.9.9."
            self.app.show_setup()
            end = time.time() + 1.5
            while time.time() < end:
                self.app.update()
                time.sleep(0.02)
            shown = " | ".join(labels(self.app))
            self.assertIn(ui.LIVE_SAID, shown)
            self.assertNotIn("updated to version 9.9.9", shown)
        finally:
            ui.UPDATED_SHOWN_SECS = saved
            os.environ.pop("CLEANVIEW_UPDATED", None)


if __name__ == "__main__":
    unittest.main()
