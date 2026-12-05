"""Run a Python script on a desktop of its own that's never shown, and watch that nothing new shows on the
real one. Usage: hidden_desktop.py seconds script [args]"""
import ctypes
import subprocess
import sys
import time
from ctypes import wintypes as w

user, kernel = ctypes.WinDLL("user32", use_last_error=True), ctypes.WinDLL("kernel32", use_last_error=True)
user.CreateDesktopW.restype = ctypes.c_void_p
user.CreateDesktopW.argtypes = (w.LPCWSTR, ctypes.c_void_p, ctypes.c_void_p, w.DWORD, w.DWORD, ctypes.c_void_p)


class SI(ctypes.Structure):
    _fields_ = [("cb", w.DWORD), ("r", w.LPWSTR), ("desktop", w.LPWSTR), ("title", w.LPWSTR), ("x", w.DWORD), ("y", w.DWORD),
                ("xs", w.DWORD), ("ys", w.DWORD), ("xc", w.DWORD), ("yc", w.DWORD), ("fill", w.DWORD), ("flags", w.DWORD),
                ("show", w.WORD), ("cb2", w.WORD), ("r2", ctypes.c_void_p), ("i", w.HANDLE), ("o", w.HANDLE), ("e", w.HANDLE)]


class PI(ctypes.Structure):
    _fields_ = [("process", w.HANDLE), ("thread", w.HANDLE), ("pid", w.DWORD), ("tid", w.DWORD)]


def shown():
    """What's showing on the real desktop: (window, the program's number, its kind). Never its title."""
    out = set()
    cb = ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)

    @cb
    def one(h, _):
        if user.IsWindowVisible(h):
            kind = ctypes.create_unicode_buffer(100)
            user.GetClassNameW(h, kind, 100)
            pid = w.DWORD()
            user.GetWindowThreadProcessId(h, ctypes.byref(pid))
            out.add((h, pid.value, kind.value))
        return True
    user.EnumWindows(one, 0)
    return out


most = float(sys.argv[1])
desk = user.CreateDesktopW("CleanViewPlayTest", None, None, 0, 0x10000000, None)
if not desk:
    sys.exit("no hidden desktop: %d" % ctypes.get_last_error())
si, pi = SI(), PI()
si.cb, si.desktop, si.flags, si.show = ctypes.sizeof(SI), "WinSta0\\CleanViewPlayTest", 0, 0
line = ctypes.create_unicode_buffer(subprocess.list2cmdline([sys.executable, "-B", *sys.argv[2:]]))
was = shown()
if not kernel.CreateProcessW(None, line, None, None, False, 0x08000000, None, None, ctypes.byref(si), ctypes.byref(pi)):
    sys.exit("couldn't start: %d" % ctypes.get_last_error())
end, new = time.time() + most, set()
code = w.DWORD(259)
while time.time() < end and code.value == 259:
    new |= shown() - was
    kernel.GetExitCodeProcess(pi.process, ctypes.byref(code))
    time.sleep(0.1)
if code.value == 259:
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(pi.pid)], capture_output=True)
    print("IT TOOK TOO LONG, so it was closed")
print("finished with", code.value, "| new windows on the real desktop:",
      sorted((k, pid) for _, pid, k in new) or "none", "| started:", pi.pid)
user.CloseDesktop.argtypes = (ctypes.c_void_p,)
user.CloseDesktop(desk)
