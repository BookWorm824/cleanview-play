"""Shared set-up for the tests.

Every test module imports this first. It points LOCALAPPDATA at a throwaway
folder before any CleanView module is imported (they read it at import time),
so the tests never touch real settings, learned choices or reviews. It also
puts the app folder on sys.path and makes small made-up sample data, so the
tests don't depend on anyone's real videos or files."""
import atexit
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SANDBOX = Path(tempfile.mkdtemp(prefix="cleanview-tests-"))
# The repo has no bin\ folder: borrow the installed app's ffmpeg (only to run it) if
# there's none on PATH. Tests that need it skip when there's none at all.
_installed_bin = Path(os.environ.get("LOCALAPPDATA") or "") / "CleanView" / "app" / "bin"
if not shutil.which("ffmpeg") and (_installed_bin / "ffmpeg.exe").exists():
    os.environ["PATH"] = str(_installed_bin) + os.pathsep + os.environ.get("PATH", "")
FFMPEG = shutil.which("ffmpeg")
os.environ["LOCALAPPDATA"] = str(SANDBOX)
os.environ.pop("CLEANVIEW_RESUME", None)
# Never send to the real CleanView inbox (the owner's Drive): a test that sends points it
# at its own little server; anything else goes nowhere.
NO_INBOX = "http://127.0.0.1:9/exec"
os.environ["CLEANVIEW_INBOX"] = NO_INBOX
# Never take an AI model off this PC (1.18.185).
os.environ["CLEANVIEW_KEEP_OLD_MODELS"] = "1"
# Never reach the real Ollama (2026-12-10: a test whose AI questions weren't all stand-ins
# loaded Qwen 3.5 on the graphics card while CleanListen was testing on it; this PC
# blue-screens with two models on the card). Ollama's address goes nowhere and Ollama isn't
# found to be started, so a question without a stand-in fails quickly instead. Only with
# CLEANVIEW_TEST_OLLAMA=1 (and her yes first) do tests use the real one.
if os.environ.get("CLEANVIEW_TEST_OLLAMA") != "1":
    os.environ["CLEANVIEW_OLLAMA"] = "http://127.0.0.1:9"
    os.environ["PATH"] = os.pathsep.join(p for p in os.environ.get("PATH", "").split(os.pathsep)
                                         if "ollama" not in p.lower())
# "Is there internet?" (Start cleaning asks): yes, without trying. A test that wants no
# internet sets it to "0".
os.environ["CLEANVIEW_ONLINE"] = "1"
# "Is another antivirus in charge?" (the launcher asks before using its own .exe): no,
# without asking Windows. tests/test_own_exe.py asks for real.
os.environ["CLEANVIEW_ANTIVIRUS"] = ""
APP_DATA = SANDBOX / "CleanView Play"
(APP_DATA / "learned").mkdir(parents=True)
sys.path.insert(0, str(ROOT))
atexit.register(shutil.rmtree, SANDBOX, ignore_errors=True)


# Windows that tests have closed are let go here, on the main thread, after each test. Left to
# Python's collector they could be let go while a worker thread was running, and Tk stops
# Python outright when that happens ("Tcl_AsyncDelete: async handler deleted by the wrong
# thread": a whole run was lost to it, 2026-11-13).
import gc  # noqa: E402
import unittest  # noqa: E402

gc.disable()
_run_test = unittest.TestCase.run


def _run_then_collect(self, result=None):
    try:
        return _run_test(self, result)
    finally:
        gc.collect()


unittest.TestCase.run = _run_then_collect


# No test ever waits on a real message box. A test that cares what a box says puts its own
# stand-in in (and puts this one back after). Without this, a box nobody expected stopped the
# whole run until someone clicked it: for one, CleanView asks at its next start whether to
# send in a note when a window went 20 seconds without answering, which a slow test can do.
import tkinter.messagebox as _boxes  # noqa: E402

BOXES_SHOWN = []          # (kind, message) of every box a test let through to here

for _kind, _answer in (("showinfo", "ok"), ("showwarning", "ok"), ("showerror", "ok"),
                       ("askyesno", False), ("askokcancel", False), ("askyesnocancel", None),
                       ("askretrycancel", False), ("askquestion", "no")):
    def _quiet(title=None, message=None, _kind=_kind, _answer=_answer, **options):
        BOXES_SHOWN.append((_kind, message))
        return _answer
    setattr(_boxes, _kind, _quiet)



# Nothing a test does shows up on the owner's screen or makes a sound (the owner, 2026-11-13:
# "can you keep everything from keep popping up while you are making changes? only fully pop
# when absolutely necessary"; the play-only copy's run had opened five Notepads with made-up
# errors). Windows are built and measured as usual but drawn see-through, files the app would
# open (its error file in Notepad, a folder in Explorer) are only noted, and the chime is quiet.
import subprocess as _subprocess  # noqa: E402
import tkinter as _tk  # noqa: E402

OPENED = []               # what the app tried to open (a file, a folder) during a test


def _see_through(win):
    try:
        win.attributes("-alpha", 0.0)
    except Exception:
        pass


for _cls in (_tk.Tk, _tk.Toplevel):
    def _init(self, *a, _orig=_cls.__init__, **k):
        _orig(self, *a, **k)
        _see_through(self)
    _cls.__init__ = _init

if hasattr(os, "startfile"):
    os.startfile = lambda path, *a, **k: OPENED.append(str(path))

_Popen = _subprocess.Popen
OPENERS = {"explorer", "explorer.exe", "notepad", "notepad.exe", "open", "xdg-open"}


class _Opened:
    """What Popen gives back for an opener a test let through: nothing was started."""
    returncode = 0
    pid = 0

    def __init__(self, args):
        OPENED.append(" ".join(map(str, args)))

    def wait(self, timeout=None):
        return 0

    def poll(self):
        return 0

    def communicate(self, *a, **k):
        return (None, None)


class _QuietPopen(_Popen):
    def __new__(cls, args, *a, **k):
        first = args[0] if isinstance(args, (list, tuple)) and args else args
        if isinstance(first, str) and os.path.basename(first).lower() in OPENERS:
            return _Opened(args)
        return super().__new__(cls)


_subprocess.Popen = _QuietPopen

try:
    import winsound as _winsound
    _winsound.MessageBeep = lambda *a, **k: None
    _winsound.PlaySound = lambda *a, **k: None
except ImportError:
    pass
# Programs a test starts itself (a stand-in window in another Python) draw theirs
# see-through too: they put HIDE first in the code they run.
HIDE = ("import tkinter as _tk\n"
        "_i = _tk.Tk.__init__\n"
        "def _init(self, *a, **k):\n"
        "    _i(self, *a, **k)\n"
        "    self.attributes('-alpha', 0.0)\n"
        "_tk.Tk.__init__ = _init\n")


def old_learned():
    """A learned file as versions before 1.11.4 left it: anything left unticked
    was counted as "kept", so the counts snowballed (as Castle's Gore did)."""
    return {
        "muted": ["you are such a creep", "get your hands off me"],
        "kept": ["the ai said this one was fine", "she really did leave this one"],
        "scenes": {"Gore": {"cut": 0, "kept": 65}, "Kiss": {"cut": 1, "kept": 1}},
        "words": {"hell": {"muted": 3, "kept": 4}, "damn": {"muted": 7, "kept": 0}},
        "claude_muted": [], "claude_kept": ["claude thought this was fine"],
        "claude_ok_words": [],
    }


def write_learned(key, data):
    (APP_DATA / "learned" / f"{key}.json").write_text(json.dumps(data), encoding="utf8")


def sample_review():
    """A made-up analysis.json with everything the review page needs: 30 lines of
    dialogue, two flagged lines, one word to mute and two scenes."""
    dialogue = [{"s": 2.0 + 3 * i, "e": 4.0 + 3 * i, "text": f"Made-up line number {i}.",
                 "who": f"Speaker {i % 3 + 1}"} for i in range(30)]
    dialogue[4]["text"] = "Oh darn it, the cart tipped over."
    flagged = []
    for n, i in enumerate((7, 12), 1):
        d = dialogue[i]
        flagged.append({"id": n, "s": d["s"], "e": d["e"], "text": d["text"], "plain": d["text"],
                        "types": ["bullying"], "mute": True, "idx": i,
                        "claude": {"decision": "remove", "why": "made-up reason"}})
    return {
        "path": str(SANDBOX / "Sample Show S01E01.mp4"),
        "info": {"path": "", "duration": 95.0, "start": 0.0,
                 "video": {"index": 0, "codec": "h264", "width": 640, "height": 360, "dar": 1.78},
                 "audio": {"index": 1, "channels": 2, "codec": "aac", "lang": "eng",
                           "bit_rate": 128000},
                 "subs": [], "audio_tracks": 1},
        "groups": ["mild"],
        "mutes": [{"s": 14.2, "e": 14.5, "cat": "minced", "src": "asr", "word": "d**n",
                   "raw": "darn", "ctx": "Oh", "keep": False,     # an AI note, so the words
                   "claude": {"decision": "can't tell", "why": "made-up reason"}}],  # card shows it
        "scenes": [{"id": 1, "s": 30.0, "e": 38.0, "kind": ["Violence"], "why": "a fight",
                    "cut": True, "sure": True, "said": ""},
                   {"id": 2, "s": 60.0, "e": 64.0, "kind": ["Kiss"], "why": "kissing seen",
                    "cut": False, "sure": False, "said": ""}],
        "lines": flagged,
        "cues": [], "show": "sample-show", "dialogue": dialogue,
        "voices": [{"spk": d["who"], "g": "?"} for d in dialogue],
        "reader": "the AI on this PC", "reviewer": None, "notes": [],
        "asr": [[w, d["s"], d["e"]] for d in dialogue for w in d["text"].split()[:1]],
        "duration": 95.0, "words": 120, "opts": {}, "used_ai": False, "used_clip": False,
    }


def write_review():
    """Save the sample review where the app keeps its work, plus a saved session
    pointing at it ("Pick up where I left off"). Returns the work folder."""
    work = APP_DATA / "views" / "sample"
    work.mkdir(parents=True, exist_ok=True)
    st = sample_review()
    (work / "analysis.json").write_text(json.dumps(st), encoding="utf8")
    (APP_DATA / "last_review.json").write_text(json.dumps(
        {"saved": "now", "outdir": str(SANDBOX / "Clean"),
         "jobs": [{"video": st["path"], "work": str(work)}]}), encoding="utf8")
    return work
