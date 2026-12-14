"""Every click shows the opening box, and each opening's steps are timed (1.18.197; the owner,
2026-12-13, on her laptop: three double-clicks gave only "the blue spinning thing", the fourth
the box, which said "Opening" for a minute; "if its updating and delays the start it needs to
say updated with the file counter going up", "otherwise it needs fixed")."""
import os
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  (sets up the sandbox first)
import cleanview_learn as learn
from test_own_exe import load_launcher

WINDOWS = os.name == "nt"


class Log(unittest.TestCase):
    def setUp(self):
        self.lm = load_launcher()
        self.lm.OPEN_LOG.unlink(missing_ok=True)

    def test_each_step_noted(self):
        self.lm.note_open("clicked, 14.2 s after Windows was asked to start it")
        self.lm.note_open("box shown")
        lines = self.lm.OPEN_LOG.read_text(encoding="utf8").splitlines()
        self.assertEqual(len(lines), 2)
        self.assertRegex(lines[0], r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d \[\d+\] clicked, 14\.2 s")

    def test_kept_short(self):
        with mock.patch.object(self.lm, "OPEN_LOG_KEEP", 20):
            for n in range(200):
                self.lm.note_open(f"step {n}")
        lines = self.lm.OPEN_LOG.read_text(encoding="utf8").splitlines()
        self.assertLess(len(lines), 120)        # trimmed now and then, not every time
        self.assertTrue(lines[-1].endswith("step 199"))
        self.assertFalse(lines[0].endswith("step 0"))

    @unittest.skipUnless(WINDOWS, "Windows process times")
    def test_how_long_python_took_to_start(self):
        ago = self.lm._started_ago()
        self.assertIsNotNone(ago)
        self.assertLess(ago, 600)

    def test_run_app_notes_the_update_check(self):
        with mock.patch.object(self.lm, "hold", lambda n, wait=0: True), \
                mock.patch.object(self.lm, "update", lambda: None), \
                mock.patch.object(self.lm, "_shortcut_jobs", lambda: None), \
                mock.patch.object(self.lm.runpy, "run_path"):
            self.lm.run_app()
        said = self.lm.OPEN_LOG.read_text(encoding="utf8")
        self.assertIn("CleanView's part began", said)
        self.assertRegex(said, r"looked for an update in \d+\.\d s: none")
        self.assertIn("opening CleanView's window", said)


class InTheReport(unittest.TestCase):
    def setUp(self):
        self.log = learn.OPEN_LOG
        self.log.parent.mkdir(parents=True, exist_ok=True)

    def tearDown(self):
        self.log.unlink(missing_ok=True)

    def write(self, *steps):
        now = time.strftime("%Y-%m-%d %H:%M:%S")
        self.log.write_text("".join(f"{now} [1] {s}\n" for s in steps), encoding="utf8")

    def test_a_quick_opening_isnt_sent(self):
        self.write("clicked, 0.4 s after Windows was asked to start it", "box shown",
                   "looked for an update in 0.6 s: none",
                   "box closed after 4.2 s: CleanView's window is up")
        self.assertEqual(learn.slow_openings(), [])

    def test_a_slow_one_is(self):
        for slow in ("clicked, 14.2 s after Windows was asked to start it",
                     "box closed after 61.0 s: CleanView's window is up",
                     "looked for an update in 24.0 s: none",
                     "box closed after 180.0 s: gave up waiting (Opening CleanView Save…)"):
            with self.subTest(slow=slow):
                self.write("box shown", slow)
                self.assertEqual(len(learn.slow_openings()), 2)

    def test_old_ones_left_out(self):
        self.log.write_text("2020-01-01 09:00:00 [1] box closed after 90.0 s: gave up waiting\n",
                            encoding="utf8")
        self.assertEqual(learn.slow_openings(), [])


class Antivirus(unittest.TestCase):
    def setUp(self):
        self.lm = load_launcher()
        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
        self.cache = support.SANDBOX / "antivirus_test.txt"
        self.cache.write_text("checked\nAVG Antivirus\n", encoding="utf8")
        old = time.time() - 5 * 86400
        os.utime(self.cache, (old, old))

    @unittest.skipUnless(WINDOWS, "Windows only")
    def test_an_old_check_is_used_while_opening(self):
        with mock.patch("subprocess.run", side_effect=AssertionError("asked Windows")):
            self.assertEqual(self.lm.other_antivirus(self.cache, wait=False), ["AVG Antivirus"])

    @unittest.skipUnless(WINDOWS, "Windows only")
    def test_checked_again_afterwards(self):
        done = subprocess.CompletedProcess([], 0, stdout="defender=no\nNorton\n", stderr="")
        with mock.patch("subprocess.run", return_value=done) as run:
            self.assertEqual(self.lm.other_antivirus(self.cache), ["Norton"])
        run.assert_called_once()

    def test_the_opening_part_doesnt_wait(self):
        seen = []
        with mock.patch.object(self.lm, "_smart_app_control_off", lambda: True), \
                mock.patch.object(self.lm, "other_antivirus",
                                  lambda cache=None, wait=True: seen.append(wait) or []):
            self.lm._own_exe_ok()
        self.assertEqual(seen, [False])


class Waiting(unittest.TestCase):
    def setUp(self):
        self.lm = load_launcher()
        self.lm.PID_FILE.unlink(missing_ok=True)

    def test_while_the_lock_is_held(self):
        held = {"on": True}
        with mock.patch.object(self.lm, "exists", lambda n: held["on"]):
            w = self.lm.Waiting()
            self.assertIsNone(w.poll())
            held["on"] = False
            self.assertIsNotNone(w.poll())

    def test_finds_the_process_once_it_says(self):
        p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(5)"])
        try:
            with mock.patch.object(self.lm, "exists", lambda n: True):
                w = self.lm.Waiting()
                self.assertIsNone(w.poll())
                self.assertIsNone(w.pid)
                self.lm.PID_FILE.write_text(str(p.pid), encoding="utf8")
                self.assertIsNone(w.poll())
                self.assertEqual(w.pid, p.pid)
                p.kill()
                p.wait()
                self.assertIsNotNone(w.poll())
        finally:
            p.kill()

    @unittest.skipUnless(WINDOWS, "a real window")
    def test_box_follows_it(self):
        lm = self.lm
        lm.SHOWN = "CleanView Test Nothing Has This Name"     # not her real CleanView
        for name in ("_to_front", "_keep_on_top"):
            p = mock.patch.object(lm, name, lambda root: None)
            p.start()
            self.addCleanup(p.stop)
        made = lm._new_tk

        def hidden():
            root = made()
            root.withdraw()             # never drawn on her screen
            return root
        held = {"on": True}
        threading.Timer(1.5, lambda: held.update(on=False)).start()
        lm.OPEN_LOG.unlink(missing_ok=True)
        with mock.patch.object(lm, "_new_tk", hidden), \
                mock.patch.object(lm, "exists", lambda n: held["on"]):
            t = time.time()
            lm.splash(lm.Waiting())
            took = time.time() - t
        self.assertGreater(took, 1.2)
        self.assertLess(took, 5)
        self.assertIn("CleanView's part stopped", lm.OPEN_LOG.read_text(encoding="utf8"))


if __name__ == "__main__":
    unittest.main()


@unittest.skipUnless(WINDOWS, "Windows taskbar")
class TaskbarLogo(unittest.TestCase):
    def test_the_box_has_cleanviews_taskbar_name(self):
        # the owner, 2026-12-13: while the box was up "it didnt show the logo in the task bar
        # but a file picture"; the box now goes by CleanView's own name, as its window does
        code = (
            "import ctypes, sys\n"
            "sys.path.insert(0, sys.argv[1])\n"
            "from test_own_exe import load_launcher\n"
            "lm = load_launcher()\n"
            "assert lm.own_taskbar_id()\n"
            "p = ctypes.c_wchar_p()\n"
            "ctypes.windll.shell32.GetCurrentProcessExplicitAppUserModelID(ctypes.byref(p))\n"
            "print(p.value)\n")
        out = subprocess.run([sys.executable, "-c", code, str(Path(__file__).parent)],
                             capture_output=True, text=True, timeout=60)
        # CleanView Play's own name, the same as its window's, not CleanView Save's
        self.assertEqual(out.stdout.strip(), "BookWorm824.CleanViewPlay", out.stderr)
        app = (Path(__file__).parent.parent / "CleanView.pyw").read_text(encoding="utf8")
        self.assertIn('TASKBAR_ID = "BookWorm824.CleanViewPlay"', app)

    def test_set_before_the_box(self):
        src = (Path(__file__).parent.parent / "launcher.pyw").read_text(encoding="utf8")
        body = src[src.index("def splash("):]
        self.assertLess(body.index("own_taskbar_id()"), body.index("_new_tk()"))
