"""The picture and file size choices are beside Save on the review page, in plain words with what
they cost or save there (1.18.188, 2026-12-10; the owner: "should we move the gentle cleanup tick
to the save part after a scan is done", "both. and make it plain english what each one does and
what it can save")."""
import json
import time
import tkinter as tk
import unittest

import support
from test_ui import ui


def every(w, kind, out=None):
    out = [] if out is None else out
    if isinstance(w, kind):
        out.append(w)
    for c in w.winfo_children():
        every(c, kind, out)
    return out


class SaveChoices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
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
        ui.App._check_update, ui.App._check_every_ai = cls.real

    def settle(self):
        end = time.time() + 0.2
        while time.time() < end:
            self.app.update()
            time.sleep(0.02)

    def open(self, height=480):
        video = support.SANDBOX / f"Show S01E0{height % 7}.mkv"
        with open(video, "wb") as f:
            f.truncate(1_150_000_000)            # 1.1 GB, nothing written
        st = support.sample_review()
        st.update(path=str(video), duration=1320.0)
        st["info"]["video"] = {"index": 0, "codec": "h264", "width": height * 3 // 2,
                               "height": height, "dar": 1.5}
        app = self.app
        app.jobs = [{"video": str(video), "work": support.write_review(), "analysis": st,
                     "error": None, "cuts": [], "lines": [], "words": []}]
        app.videos = [str(video)]
        app.chat_history, app.chat_sessions = [], {}
        app.show_review()
        self.settle()

    def texts(self):
        return [w.cget("text") for w in every(self.app, tk.Label)]

    def test_not_on_the_start_page(self):
        self.app.reset()
        self.app._go_step(4)
        self.settle()
        said = " ".join(self.texts())
        self.assertNotIn("Gentle clean-up", said)
        self.assertIn("chosen beside Save", said)

    @unittest.skip("CleanView Play saves no copy: no Picture or File size beside Play now")
    def test_beside_save_in_plain_words(self):
        self.open()
        self.assertEqual(self.app._size_mode(), "regular")
        said = self.app.save_how_lbl.cget("text")
        self.assertIn("Picture as it is", said)
        self.assertRegex(said, r"Smaller \(compressed\) would save about \d+ MB here")

    @unittest.skip("CleanView Play saves no copy: no Picture or File size beside Play now")
    def test_ovals_highlighted(self):
        # 1.18.195 (the owner: "i want to highlight the ovals a bit the gentle clean and
        # compress", then "do the ovals"): lit like the ages, the chosen one green
        self.open()
        segs = [w for w in every(self.app, ui.look.Segmented)
                if w.var in (self.app.picture_var, self.app.size_var)]
        self.assertEqual(len(segs), 2)
        for seg in segs:
            self.assertEqual(seg._on, ui.ACCENT)
            self.assertEqual(seg._on_ink, "#FFFFFF")
            self.assertEqual(seg._tray, ui.AGE_TRAY)
            self.assertEqual(seg._edge, ui.LINE)

    @unittest.skip("CleanView Play saves no copy: no Picture or File size beside Play now")
    def test_where_between_the_buttons(self):
        # 1.18.198 (the owner: the save choices "are blocking the finished screen"): "Saves
        # to" is beside the buttons, not a row of its own, so the list keeps more room
        self.open()
        self.assertIs(self.app.space_lbl.master, self.app.footer)
        self.assertIn("Saves to", self.app.space_lbl.cget("text"))
        changes = [w for w in every(self.app.footer, tk.Widget)
                   if w.winfo_class() == "TButton" and w.cget("text") == "Change…"]
        self.assertEqual([w.master for w in changes], [self.app.footer])

    @unittest.skip("CleanView Play saves no copy: no Picture or File size beside Play now")
    def test_what_each_costs_or_saves(self):
        self.open()
        self.app.picture_var.set("gentle")
        self.app._picture_changed()
        self.app.size_var.set("smaller")
        self.app._size_changed()
        said = self.app.save_how_lbl.cget("text")
        self.assertIn("made bigger (1080)", said)
        self.assertRegex(said, r"Saving takes about \d+ min longer")
        self.assertRegex(said, r"it saves about \d+ MB here")
        self.assertNotIn(". and", said)
        settings = json.loads((support.APP_DATA / "cleanview_settings.json").read_text())
        self.assertEqual((settings["picture"], settings["size"]), ("gentle", "smaller"))
        self.assertIn("About", self.app.space_lbl.cget("text"))
        self.app.picture_var.set("off")
        self.app._picture_changed()
        self.app.size_var.set("regular")
        self.app._size_changed()

    @unittest.skip("CleanView Play saves no copy: no Picture or File size beside Play now")
    def test_hd_kept(self):
        self.open(height=1080)
        self.app.picture_var.set("gentle")
        self.app._picture_changed()
        self.assertIn("HD already", self.app.save_how_lbl.cget("text"))
        self.app.picture_var.set("off")
        self.app._picture_changed()


if __name__ == "__main__":
    unittest.main()
