"""The video's name kept off the programs' command lines (Play 1.0.99). On the owner's laptop
(1.0.98's opening.txt) every program started with the video's name on its command line took
12.6 s (ffprobe reading it, mpv just starting, ffmpeg's first sound), while CleanView read the
file at once and the programs started without it took 0.1 s. The player gets a playlist file
and ffprobe "-/i" (the name read from a file). The real ffprobe and mpv run hidden here
(`--vo=null --hwdec=no`, sound to a file); nothing is shown."""
import os
import shutil
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from unittest import mock

import support

import cleanview as engine
import cvplay

ODD = "Show's 1-6 -- L.D.S.K. & é (1) #2.mp4"      # quotes, accents, & and # in the name


@unittest.skipUnless(cvplay.player(), "the player isn't downloaded here")
class RealPrograms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="cv-named-"))
        cls.video = cls.tmp / ODD
        subprocess.run([support.FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-i",
                        "testsrc2=s=160x90:r=24:d=4", "-f", "lavfi", "-i",
                        "aevalsrc='0.5*sin(2*PI*440*t)':s=48000:d=4", "-c:v", "libx264",
                        "-preset", "veryfast", "-c:a", "aac", str(cls.video)], check=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_probe_reads_the_name_from_a_file(self):
        seen = []
        real_run = engine.cl.run

        def run(cmd, **kw):
            seen.append(cmd)
            return real_run(cmd, **kw)
        with mock.patch.object(engine.cl, "run", run):
            info = cvplay.probe(self.video)
        self.assertEqual(info, engine.probe(self.video))
        self.assertIn("-/i", seen[0])
        self.assertNotIn(str(self.video), seen[0])
        self.assertEqual(len(seen), 1, "read once, no second try")
        self.assertAlmostEqual(info["duration"], 4.0, places=0)

    def test_an_ffprobe_without_it_is_tried_the_old_way(self):
        calls = []
        real = engine.probe

        def probe(path, language="en", named=None):
            calls.append(named)
            if named:
                raise engine.VideoError("nothing read")
            return real(path, language)
        with mock.patch.object(engine, "probe", probe):
            info = cvplay.probe(self.video)
        self.assertEqual(len(calls), 2)
        self.assertIsNone(calls[1])
        self.assertTrue(info["audio"])

    def test_the_named_check_never_opens_it(self):
        self.assertLess(cvplay.named_check(self.tmp / "not there.mp4"), 30)

    def heard(self, af):
        """Plays the video through the playlist file with cvplay.lua and this af for it."""
        import numpy as np
        out = self.tmp / "heard.wav"
        out.unlink(missing_ok=True)
        lst = cvplay.write_list([{"path": str(self.video), "af": af, "vf": "",
                                  "title": "t"}], self.tmp)
        cmd = cvplay.command(cvplay.player(), lst, [self.video],
                             playlist=cvplay.write_playlist([self.video], self.tmp))
        self.assertNotIn(str(self.video), cmd)
        cmd[-1:-1] = ["--vo=null", "--hwdec=no", "--ao=pcm", f"--ao-pcm-file={out}",
                      "--force-window=no", "--audio-format=s16", "--msg-level=all=error"]
        r = subprocess.run(cmd, env=dict(os.environ, **{cvplay.LIST_ENV: str(lst)}),
                           capture_output=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with wave.open(str(out)) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        return float(np.abs(a.astype(float)).mean()), len(a)

    def test_the_player_plays_it_from_the_playlist(self):
        loud, n = self.heard("")
        self.assertGreater(n, 48000 * 3)            # it played the whole 4 s
        self.assertGreater(loud, 1000)
        # the script found the video in its own list by the name the playlist gave
        quiet, _ = self.heard("lavfi=[volume=volume=0]")
        self.assertLess(quiet, 5)


class Started(unittest.TestCase):
    def test_play_starts_with_a_playlist_and_extras_before_it(self):
        video = support.SANDBOX / ODD
        video.write_bytes(b"")
        got = []

        class Proc:
            def __init__(self, cmd, **kw):
                got.append(cmd)

            def poll(self):
                return None
        with mock.patch.object(cvplay.subprocess, "Popen", Proc):
            cvplay.play([{"path": str(video), "af": "", "vf": ""}], exe=Path("mpv.exe"),
                        extra=["--vo=null"], start_at=(0, 5))
        cmd = got[0]
        self.assertTrue(cmd[-1].startswith("--playlist="))
        self.assertEqual(cmd[-2], "--vo=null")       # the extras go before the playlist
        self.assertIn("--vo=null", cmd)
        self.assertNotIn(str(video), cmd)
        self.assertNotIn("--", cmd)
        cvplay._playing.clear()

    def test_the_window_checks_the_name_alone(self):
        src = (Path(__file__).resolve().parent.parent / "CleanView.pyw").read_text(encoding="utf8")
        self.assertIn("cvplay.named_check(x)", src)
        self.assertIn("info = cvplay.probe(x)", src)


if __name__ == "__main__":
    unittest.main()
