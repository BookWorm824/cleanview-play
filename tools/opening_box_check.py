"""The "Opening ..." box (launcher.pyw's splash) with a pretend program: it keeps going while the program is slow to
start, stays in front, counts an update's files ("File 5 of 21") with a bar that fills, and starts the program once.
The box takes the front on purpose, so run it on a desktop that's never shown:
    python tools/hidden_desktop.py 90 tools/opening_box_run.py tools/opening_box_check.py <launcher.pyw> <out.txt>
then read out.txt. argv here: the launcher.pyw to try. (Transcribe's check, for CleanView Play's launcher: no arg.)"""
import importlib.machinery
import importlib.util
import os
import sys
import tempfile
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk

sys.dont_write_bytecode = True
os.environ["LOCALAPPDATA"] = tempfile.mkdtemp(prefix="splashtest")
L = importlib.machinery.SourceFileLoader("launcher_under_test", sys.argv[1])
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("launcher_under_test", L))
L.exec_module(M)
M.APP_DATA = Path(os.environ["LOCALAPPDATA"]) / "test"
M.APP_DATA.mkdir(parents=True, exist_ok=True)
M.OPENING_NOTE = M.APP_DATA / "opening.txt"     # Play's note is a path, not a function
_tk_init = tk.Tk.__init__


def see_through(self, *a, **k):     # never seen, even if the hidden desktop let one through
    _tk_init(self, *a, **k)
    try:
        self.wm_attributes("-alpha", 0.0)
    except tk.TclError:
        pass


tk.Tk.__init__ = see_through
NAME = M.SHOWN
errors, report = [], []


def ok(what, yes):
    report.append((what, bool(yes)))
    print(("ok   " if yes else "BAD  ") + what, flush=True)


# ---- what the box does, recorded
said, bars, tops, ticks = [], [], [], [0]
_set = tk.StringVar.set


def record_set(self, value):
    said.append((round(time.time() - T0[0], 1), str(value)))
    return _set(self, value)


tk.StringVar.set = record_set
_cfg = ttk.Progressbar.configure


def record_cfg(self, cnf=None, **kw):
    if kw:
        bars.append(dict(kw))
    return _cfg(self, cnf, **kw)


ttk.Progressbar.configure = ttk.Progressbar.config = record_cfg
_attr = tk.Wm.attributes


def record_attr(self, *a):
    if len(a) == 2 and a[0] == "-topmost":
        tops.append(a[1])
    return _attr(self, *a)


tk.Wm.attributes = tk.Wm.wm_attributes = record_attr
_after = tk.Misc.after


def record_after(self, ms, func=None, *a):
    ticks[0] += 1
    return _after(self, ms, func, *a)


tk.Misc.after = record_after
T0 = [time.time()]


class Child:
    pid = 4242424

    def __init__(self, window_after):
        self.window_after, self.made = window_after, time.time()

    def poll(self):
        return None


windows = {"after": 999}
M.windows_of = lambda pid=None, title=None: [1] if time.time() - CHILD[0].made > windows["after"] else []
M.family = lambda pid: [pid]
CHILD = [None]


def child(after):
    CHILD[0] = Child(after)
    windows["after"] = after
    return CHILD[0]


def reset():
    said.clear(), bars.clear(), tops.clear()
    ticks[0] = 0
    T0[0] = time.time()
    try:
        M.OPENING_NOTE.unlink()
    except OSError:
        pass


# ---- 1. the program is slow to start (its .exe being made, Windows looking it over): the box keeps going
reset()
began = []


def slow_begin():
    began.append(time.time())
    time.sleep(3)
    return child(1.0)


start = time.time()
M.splash(None, begin=slow_begin)
took = time.time() - start
ok(f"slow start: started once ({len(began)})", len(began) == 1)
ok(f"slow start: the box kept going meanwhile ({ticks[0]} checks in {took:.1f}s)", ticks[0] >= 20)
ok(f"slow start: in front, and never let go of the front ({tops})", tops and tops[0] in (True, 1, "1") and not [x for x in tops if x in (False, 0, "0")])
ok(f"slow start: it closed once the program's window was up ({took:.1f}s)", 3.5 < took < 7)

# ---- 2. an update: File n of N, a bar that fills, then opening
reset()


def quick_begin():
    def notes():
        for text, wait in ((f"{M.UPDATING} {NAME} to 9.9.9… (0 of 28)", 0.6), (f"{M.UPDATING} {NAME} to 9.9.9… (5 of 28)", 0.6),
                           (f"{M.UPDATING} {NAME} to 9.9.9… (28 of 28)", 0.6), (f"{NAME} was updated to version 9.9.9. Opening it now…", 0.8)):
            M.opening(text)
            time.sleep(wait)
        windows["after"] = 0
    threading.Thread(target=notes, daemon=True).start()
    return child(999)


M.splash(None, begin=quick_begin)
words = [w for _, w in said]
ok(f"update: says it's updating ({[w for w in words if w.startswith(M.UPDATING)][:1]})", f"{M.UPDATING} {NAME}…" in words)
counts = [w for w in words if w.startswith("File ")]
ok(f"update: counts the files ({counts})", counts == ["File 1 of 28", "File 6 of 28", "File 28 of 28"])
ok("update: the words don't repeat the count", not [w for w in words if "(5 of 28)" in w])
modes = [b.get("mode") for b in bars if "mode" in b]
values = [b.get("value") for b in bars if "value" in b and b.get("mode") is None]
ok(f"update: the bar fills ({modes}, {values})", modes[:1] == ["determinate"] and values[:3] == [0, 5, 28] and modes[-1] == "indeterminate")
ok("update: then it says it's opening", any("Opening it now" in w for w in words) and words[-1] in ("", f"Opening {NAME}…") or
   any("Opening it now" in w for w in words))

# ---- 3. it couldn't be started apart: the box goes at once
reset()
start = time.time()
M.splash(None, begin=lambda: None)
ok(f"couldn't start apart: the box closed at once ({time.time() - start:.1f}s)", time.time() - start < 2)

# ---- 4. starting it takes longer than the box ever waits: the box goes, and it's still started only once
reset()
began.clear()


def stuck_begin():
    began.append(time.time())
    time.sleep(4)
    return child(999)


start = time.time()
M.splash(None, most=2, begin=stuck_begin)
took = time.time() - start
ok(f"stuck start: the box waited for it before saying, and it was started once ({len(began)}, {took:.1f}s)", len(began) == 1 and 3.5 < took < 6)

# ---- 5. as the Start menu does it: clicked() starts it once, with the box
reset()
began.clear()
M.start_app = lambda: (began.append(1), child(0.5))[1]
M.hold = lambda *a, **k: True
M.exists = lambda *a, **k: False
os.environ.pop("CLEANVIEW_UPDATED", None)
os.environ.pop("CLEANVIEW_RESTART", None)
ok("clicked: started", M.clicked() is True and len(began) == 1)

# ---- 6. starting it fails: the box goes at once, and the error goes on as before
reset()


def boom():
    raise OSError("no exe")


M.start_app = boom
start = time.time()
try:
    M.clicked()
    raised = False
except OSError:
    raised = True
ok(f"start failed: passed on, box gone at once ({time.time() - start:.1f}s)", raised and time.time() - start < 2)
print("errors:", errors, "| this check ran as", os.getpid())
bad = [w for w, y in report if not y]
print("SPLASH OK" if not bad else f"SPLASH HAD PROBLEMS: {bad}", len(report), "checks")
