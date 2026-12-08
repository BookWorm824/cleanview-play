"""CleanView's own name in Task Manager (the tester, 2026-11-03: it showed as "Python").
launcher.pyw makes CleanView.exe, a copy of pythonw.exe with CleanView's description and
icon, and only uses it once a test run worked."""
import ctypes
import importlib.machinery
import importlib.util
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  (must come first)

import cleanview as engine

ROOT = Path(__file__).resolve().parent.parent


def load_launcher():
    path = ROOT / "launcher.pyw"
    loader = importlib.machinery.SourceFileLoader("cv_launcher_test", str(path))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(mod)
    return mod


def description(path):
    v = ctypes.windll.version
    n = v.GetFileVersionInfoSizeW(str(path), None)
    buf = ctypes.create_string_buffer(n)
    v.GetFileVersionInfoW(str(path), 0, n, buf)
    p, size = ctypes.c_wchar_p(), ctypes.c_uint()
    v.VerQueryValueW(buf, r"\StringFileInfo\040904B0\FileDescription", ctypes.byref(p),
                     ctypes.byref(size))
    return p.value


def icon_count(path):
    return ctypes.windll.shell32.ExtractIconExW(str(path), -1, None, None, 0)


@unittest.skipUnless(os.name == "nt" and sys.prefix != sys.base_prefix
                     and (Path(sys.prefix) / "pyvenv.cfg").exists(),
                     "needs Windows and the app's venv")
class OwnExe(unittest.TestCase):
    def setUp(self):
        self.lm = load_launcher()
        self.tmp = Path(tempfile.mkdtemp(prefix="cv-own-exe-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        venv = self.tmp / "venv"
        venv.mkdir()
        shutil.copy2(Path(sys.prefix) / "pyvenv.cfg", venv / "pyvenv.cfg")
        self.folder = venv / "CleanView Play"

    def make(self):
        return self.lm.make_own_exe(self.folder, sys.base_prefix, ROOT / "cleanview.ico")

    def test_named_cleanview_with_its_icon(self):
        exe = self.make()
        self.assertEqual(exe, self.folder / "CleanView Play.exe")
        for e in (exe, self.folder / "CleanView Play-work.exe"):
            self.assertEqual(description(e), "CleanView")      # shown as CleanView (1.0.71); the file stays
            self.assertEqual(icon_count(e), 1)

    def test_made_once(self):
        exe = self.make()
        when = exe.stat().st_mtime_ns
        self.assertEqual(self.make(), exe)
        self.assertEqual(exe.stat().st_mtime_ns, when)

    def test_a_failed_try_isnt_used_or_tried_again(self):
        with mock.patch.object(self.lm, "_rename_exe", side_effect=OSError("no")):
            self.assertIsNone(self.make())
        self.assertIn("no", (self.folder / "failed.txt").read_text(encoding="utf8"))
        with mock.patch.object(self.lm, "_rename_exe") as again:
            self.assertIsNone(self.make())
            again.assert_not_called()

    def test_not_while_smart_app_control_is_on(self):
        with mock.patch.object(self.lm, "_smart_app_control_off", return_value=False), \
                mock.patch.object(self.lm, "make_own_exe") as make, \
                mock.patch.object(self.lm.sys, "executable", r"C:\venv\Scripts\pythonw.exe"):
            self.assertFalse(self.lm.as_own_exe())
            make.assert_not_called()

    def test_not_while_another_antivirus_is_in_charge(self):
        # the owner, 2026-12-08: AVG held CleanView.exe in its sandbox to check it
        for name in ("start_app", "as_own_exe"):
            with mock.patch.object(self.lm, "_smart_app_control_off", return_value=True), \
                    mock.patch.dict(os.environ, {"CLEANVIEW_ANTIVIRUS": "AVG Antivirus"}), \
                    mock.patch.object(self.lm, "make_own_exe") as make, \
                    mock.patch("subprocess.Popen") as popen, \
                    mock.patch.object(self.lm.sys, "executable", r"C:\venv\Scripts\pythonw.exe"):
                getattr(self.lm, name)()
                make.assert_not_called()
                if name == "start_app":
                    self.assertEqual(popen.call_args[0][0][0], r"C:\venv\Scripts\pythonw.exe")

    def test_which_antivirus_counts(self):
        import subprocess
        import types
        tmp = Path(tempfile.mkdtemp(prefix="cv-av-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        cache = tmp / "antivirus.txt"
        for out, want in (("defender=no\nAVG Antivirus\n", ["AVG Antivirus"]),
                          ("defender=yes\nMcAfee\n", []),       # an old trial, Defender on
                          ("defender=no\n", []), ("", []), ("oops", [])):
            cache.unlink(missing_ok=True)
            with mock.patch.dict(os.environ), \
                    mock.patch.object(subprocess, "run",
                                      return_value=types.SimpleNamespace(stdout=out)):
                os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
                self.assertEqual(self.lm.other_antivirus(cache), want, out)
        with mock.patch.object(subprocess, "run", side_effect=AssertionError("not again")), \
                mock.patch.dict(os.environ):
            os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
            cache.write_text("checked\nNorton\n", encoding="utf8")
            self.assertEqual(self.lm.other_antivirus(cache), ["Norton"])   # kept 2 days

    def test_already_cleanview_exe(self):
        with mock.patch.object(self.lm.sys, "executable", str(self.folder / "CleanView Play.exe")), \
                mock.patch.object(self.lm, "make_own_exe") as make:
            self.assertFalse(self.lm.as_own_exe())
            make.assert_not_called()



class Ran:
    def __init__(self, out):
        self.stdout = out


@unittest.skipUnless(os.name == "nt", "Windows only")
class OtherAntivirus(unittest.TestCase):
    """Where another antivirus is in charge (the owner, 2026-12-08: AVG held CleanView's .exe
    back about 10 seconds to check it), CleanView runs under Python's own pythonw.exe."""
    def setUp(self):
        self.lm = load_launcher()
        self.tmp = Path(tempfile.mkdtemp(prefix="cv-av-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.cache = self.tmp / "antivirus.txt"

    def asked(self, out):
        with mock.patch.dict(os.environ), \
                mock.patch("subprocess.run", return_value=Ran(out)) as run:
            os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
            return self.lm.other_antivirus(self.cache), run

    def test_another_one_on(self):
        names, _ = self.asked("defender=no\nAVG Antivirus\n")
        self.assertEqual(names, ["AVG Antivirus"])
        self.assertEqual(self.cache.read_text(encoding="utf8"), "checked\nAVG Antivirus\n")

    def test_windows_own_on_old_trial_listed(self):
        names, _ = self.asked("defender=yes\nMcAfee VirusScan\n")
        self.assertEqual(names, [])
        self.assertEqual(self.cache.read_text(encoding="utf8"), "checked\n")

    def test_kept_two_days(self):
        self.cache.write_text("checked\nAVG Antivirus\n", encoding="utf8")
        names, run = self.asked("defender=yes\n")
        self.assertEqual(names, ["AVG Antivirus"])
        run.assert_not_called()
        old = self.cache.stat().st_mtime - 3 * 86400
        os.utime(self.cache, (old, old))
        names, run = self.asked("defender=yes\n")
        self.assertEqual(names, [])
        run.assert_called_once()

    def test_cant_tell_is_none_and_not_kept(self):
        names, _ = self.asked("something went wrong\n")
        self.assertEqual(names, [])
        self.assertFalse(self.cache.exists())
        with mock.patch.dict(os.environ), \
                mock.patch("subprocess.run", side_effect=OSError("no powershell")):
            os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
            self.assertEqual(self.lm.other_antivirus(self.cache), [])

    def test_this_pc_for_real(self):
        """Asks Windows (hidden). This PC has Windows' own protection on."""
        with mock.patch.dict(os.environ):
            os.environ.pop("CLEANVIEW_ANTIVIRUS", None)
            names = self.lm.other_antivirus(self.cache)
        self.assertIsInstance(names, list)
        self.assertTrue(self.cache.read_text(encoding="utf8").startswith("checked\n"))

    def test_own_exe_not_made_or_used(self):
        with mock.patch.dict(os.environ, {"CLEANVIEW_ANTIVIRUS": "AVG Antivirus"}), \
                mock.patch.object(self.lm, "_smart_app_control_off", return_value=True), \
                mock.patch.object(self.lm, "make_own_exe") as make, \
                mock.patch.object(self.lm.sys, "executable", r"C:\venv\Scripts\pythonw.exe"), \
                mock.patch("subprocess.Popen") as popen:
            self.assertFalse(self.lm.as_own_exe())
            self.lm.start_app()
            make.assert_not_called()
            self.assertEqual(popen.call_args[0][0][0], r"C:\venv\Scripts\pythonw.exe")

    def test_own_exe_still_used_without_one(self):
        with mock.patch.dict(os.environ, {"CLEANVIEW_ANTIVIRUS": ""}), \
                mock.patch.object(self.lm, "_smart_app_control_off", return_value=True), \
                mock.patch.object(self.lm, "make_own_exe", return_value=None) as make, \
                mock.patch.object(self.lm.sys, "executable", r"C:\venv\Scripts\pythonw.exe"), \
                mock.patch("subprocess.Popen"):
            self.lm.start_app()
            make.assert_called_once()

@unittest.skipUnless(os.name == "nt", "Windows only")
class WorkExe(unittest.TestCase):
    def test_picture_scan_runs_as_cleanview_work(self):
        tmp = Path(tempfile.mkdtemp(prefix="cv-work-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        (tmp / "CleanView-work.exe").write_bytes(b"")
        with mock.patch.object(engine.sys, "executable", str(tmp / "CleanView.exe")):
            self.assertEqual(engine._venv_python(), str(tmp / "CleanView-work.exe"))

    def test_cleanview_play_runs_as_its_own_work_exe(self):
        tmp = Path(tempfile.mkdtemp(prefix="cv-work-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        (tmp / "CleanView Play-work.exe").write_bytes(b"")
        with mock.patch.object(engine.sys, "executable", str(tmp / "CleanView Play.exe")):
            self.assertEqual(engine._venv_python(), str(tmp / "CleanView Play-work.exe"))


if __name__ == "__main__":
    unittest.main()
