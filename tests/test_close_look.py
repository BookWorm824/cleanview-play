"""Two stills a second where two people are close (1.18.201, 2026-12-14; the owner: "is it
possible when 2 people are together to do 2 stills per second in clean view until they are
apart", "Yes, add to 1.18.201"). The look through the whole picture (one still a second) also
marks where two people are close; those stretches are looked at again with a still every half
second, so a quick kiss like The Resident S4E7's goodbye (22:09) isn't missed between two."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import support
import cleanview as engine
import cleanview_claude as cc

KISSING = {"kiss_ss": "all", "kiss_os": "passionate", "sex": True, "nudity": True,
           "look": True, "reader": "claude"}


class CouplesComforting(unittest.TestCase):
    """S4E9's bench (1.18.202): a husband's hand on his husband's arm while they wait for news
    was "fine" by the rule that a comforting touch at a hospital is."""

    def test_rule(self):
        rules = " ".join(cc.PIC_RULES.split())
        self.assertIn("Between two people who are a couple, though, any affectionate touch "
                      "counts, comforting too", rules)
        self.assertIn("a hand on the other's arm", rules)


class Choices(unittest.TestCase):
    def test_only_for_kissing_sex_or_nudity(self):
        self.assertTrue(engine.close_wanted({"kiss_ss": "all"}))
        self.assertTrue(engine.close_wanted({"kiss_os": "passionate"}))
        self.assertTrue(engine.close_wanted({"sex": True}))
        self.assertTrue(engine.close_wanted({"implied": True}))
        self.assertFalse(engine.close_wanted({"kiss_ss": "keep", "kiss_os": "off",
                                              "sex": False, "nudity": False,
                                              "violence": True}))


class Stretches(unittest.TestCase):
    def test_padded_and_joined(self):
        got = engine.close_spans([{"s": 10, "e": 12}, {"s": 14, "e": 15},
                                  {"s": 40, "e": 41}], 100)
        self.assertEqual(got, [(9.0, 16.0), (39.0, 42.0)])

    def test_within_the_video(self):
        self.assertEqual(engine.close_spans([{"s": 0.5, "e": 99.5}], 100), [(0.0, 100.0)])

    def test_at_most(self):
        close = [{"s": k * 100.0, "e": k * 100.0 + 60} for k in range(30)]
        got = engine.close_spans(close, 3000)
        self.assertAlmostEqual(sum(b - a for a, b in got), engine.CLOSE_MOST)


class AskedOnlyWhenWanted(unittest.TestCase):
    def run_review(self, close, answer):
        seen = {}

        def ask(prompt, schema, **kw):
            seen["prompt"], seen["schema"] = prompt, schema
            return answer, None
        with mock.patch.object(cc, "ask", ask):
            finds = cc.picture_review([("a.jpg", 100.0)], "kissing", close=close)
        return finds, seen

    def test_close_stretches_kept(self):
        close = []
        _, seen = self.run_review(close, {"found": [], "close": [
            {"sheet": 1, "from_tile": 9, "to_tile": 11}]})
        self.assertIn("close", seen["schema"]["required"])
        self.assertIn("two people are close", seen["prompt"])
        self.assertEqual(close, [{"s": 107.0, "e": 111.0}])    # tiles 9-11 a second apart

    def test_not_asked_otherwise(self):
        _, seen = self.run_review(None, {"found": []})
        self.assertNotIn("close", seen["schema"]["properties"])
        self.assertNotIn("two people are close", seen["prompt"])


@unittest.skipUnless(support.FFMPEG, "no ffmpeg here")
class ThroughTheWholeLook(unittest.TestCase):
    """A 60 s video: the first look marks 30-33 s as close; the second look, a still every
    half second, sees the kiss at 31.5 s."""

    def test_quick_kiss_found(self):
        work = Path(tempfile.mkdtemp())
        video = work / "v.mp4"
        subprocess.run([support.FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-i",
                        "testsrc=size=160x120:rate=10:duration=60", str(video)], check=True,
                       capture_output=True)
        asked = []

        def ask(prompt, schema, images=None, **kw):
            asked.append((prompt, schema, images))
            if "close" in schema["properties"]:          # the first look
                found = {"found": [], "close": []}
                for k, (label, p) in enumerate(images, 1):
                    if "0:00:20 to 0:00:40" in label:
                        found["close"] = [{"sheet": k, "from_tile": 11, "to_tile": 14}]
                return found, None
            # the closer look: 28-35 s (29-34 padded), 4 big stills a sheet half a second
            # apart: sheet 2 is 30-32 s, its tile 4 is 31.5 s
            return {"found": [{"sheet": 2, "from_tile": 4, "to_tile": 4, "what": "kissing",
                               "who": "two men", "level": "light", "why": "a quick kiss"}]}, None
        with mock.patch.object(cc, "ask", ask), \
                mock.patch.object(engine, "pictures_wanted", lambda p, o: "kissing"):
            finds, n = engine.whole_picture(video, work, 60, KISSING, [], [])
        self.assertEqual(len(asked), 2)
        self.assertIn("one every 0.5 seconds", asked[1][0])
        self.assertIn("2 across and 2 down", asked[1][0])
        sheets = sorted((work / "close_sheets").glob("*.jpg"))
        self.assertEqual(len(sheets), 4)                   # 28-35 s: 14 stills, 4 a sheet
        (kiss,) = finds
        self.assertLessEqual(kiss["s"], 31.5)
        self.assertGreaterEqual(kiss["e"], 31.5)
        self.assertLess(kiss["e"] - kiss["s"], 2)
        self.assertTrue(kiss["label"].startswith("Kiss"))
        self.assertEqual(n, 3 * 20 + 4 * 4)

    def test_no_closer_look_without_kissing(self):
        work = Path(tempfile.mkdtemp())
        video = work / "v.mp4"
        subprocess.run([support.FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-i",
                        "testsrc=size=160x120:rate=10:duration=30", str(video)], check=True,
                       capture_output=True)
        asked = []

        def ask(prompt, schema, images=None, **kw):
            asked.append(schema)
            return {"found": []}, None
        o = {"kiss_ss": "off", "kiss_os": "off", "sex": False, "nudity": False,
             "implied": False, "violence": True}
        with mock.patch.object(cc, "ask", ask), \
                mock.patch.object(engine, "pictures_wanted", lambda p, o: "fights"):
            engine.whole_picture(video, work, 30, o, [], [])
        self.assertEqual(len(asked), 1)
        self.assertNotIn("close", asked[0]["properties"])


if __name__ == "__main__":
    unittest.main()
