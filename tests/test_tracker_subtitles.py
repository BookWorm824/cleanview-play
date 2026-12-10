"""Two shows of the same name (1.18.193, 2026-12-10; her Tracker S1 report: 8 of 13 episodes
got the 2001 show's subtitles, 2-7% lined up, so none were used; the 2024 show's line up 91%)."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import support  # noqa: F401
import cleanview as engine
import cleanview_ai as ai

HAVE = importlib.util.find_spec("subliminal") is not None


class Sub:
    def __init__(self, year, hi, name, matches=("series", "season", "episode", "country")):
        self.movie_year, self.hearing_impaired, self.name = year, hi, name
        self.movie_name = name
        self.matches = set(matches)
        self.provider_name = "opensubtitles"

    def get_matches(self, video):
        return set(self.matches)


class Kept(unittest.TestCase):
    def setUp(self):
        self.old = ai.APP_DATA
        ai.APP_DATA = Path(tempfile.mkdtemp(dir=support.SANDBOX))

    def tearDown(self):
        ai.APP_DATA = self.old

    def test_year_remembered_from_where_they_came_from(self):
        engine.remember_show_year("Tracker", "hearing-impaired subtitles (2024) downloaded "
                                             "from opensubtitles")
        self.assertEqual(engine.show_years(), {"tracker": 2024})
        engine.remember_show_year("Castle", "subtitles in the video")     # no year: nothing
        self.assertEqual(engine.show_years(), {"tracker": 2024})

    def test_kept_subtitles_of_the_other_show_are_looked_up_again(self):
        work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        why = work / "downloaded.txt"
        why.write_text("hearing-impaired subtitles (2001) downloaded from opensubtitles",
                       encoding="utf8")
        path = r"D:\Amazon\Tracker\S01\Tracker_S01E02_Missoula.mp4"
        self.assertFalse(engine.other_show(path, why))          # nothing remembered yet
        engine.remember_show_year("Tracker", "subtitles (2024) downloaded from opensubtitles")
        self.assertTrue(engine.other_show(path, why))
        why.write_text("subtitles (2024) downloaded from opensubtitles", encoding="utf8")
        self.assertFalse(engine.other_show(path, why))
        self.assertFalse(engine.other_show(r"D:\Movies\Tracker (2001).mp4", why))   # a movie


@unittest.skipUnless(HAVE, "the subtitle finder isn't installed")
class Order(unittest.TestCase):
    def setUp(self):
        import subliminal
        self.old = ai.APP_DATA
        ai.APP_DATA = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        self.video = subliminal.Episode("Tracker.S01E01.mp4", "Tracker", 1, 1)
        # as the site listed them: the 2001 show scored higher ("year" matches)
        self.subs = [Sub(2001, True, "2001 a", ("series", "season", "episode", "country", "year")),
                     Sub(2001, True, "2001 b", ("series", "season", "episode", "country", "year")),
                     Sub(2024, True, "2024 a"), Sub(2024, True, "2024 b"),
                     Sub(2024, False, "2024 regular")]

    def tearDown(self):
        ai.APP_DATA = self.old

    def order(self, episode=True):
        return [s.name for s in engine.subtitle_order(
            self.subs, lambda s: engine.hi_first_score(s, self.video), episode)]

    def test_each_show_tried_before_a_second_of_the_same(self):
        got = self.order()
        self.assertEqual(got[:2], ["2001 a", "2024 a"])

    def test_remembered_show_first(self):
        engine.remember_show_year("Tracker", "subtitles (2024) downloaded from opensubtitles")
        got = self.order()
        self.assertTrue(got[0].startswith("2024"))
        score = lambda s: engine.hi_first_score(s, self.video)       # noqa: E731
        self.assertGreater(score(self.subs[4]), score(self.subs[0]))    # its regular one too

    def test_movies_still_by_name_and_year(self):
        self.assertEqual(len(engine.subtitle_order(
            self.subs, lambda s: 1)), 5)


class ScanRemembers(unittest.TestCase):
    def test_analyze_remembers_after_lining_up(self):
        import inspect
        src = inspect.getsource(engine.analyze)
        self.assertIn("remember_show_year(", src)
