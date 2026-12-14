"""Subtitles found whatever the title (1.18.199; the owner, 2026-12-14, after "X-Men - The Last
Stand" got the first X-Men film's subtitles, 3% lined up: "why couldnt it find subtitles", "i want
clean view to be able to look for subtitles regardles of the title", "if needs to adapt", "some
titles are written differently", "it needs to use the title and date as clues", "if the title is
mispelled and needs to look and see what matches could be for it", "then see what matches
most")."""
import unittest
from types import SimpleNamespace as NS
from unittest import mock

import support  # noqa: F401
import cleanview as engine

try:
    import subliminal
except Exception:                   # pragma: no cover
    subliminal = None


def sub(name, year, release="", hi=False, sid=None):
    return NS(movie_name=name, movie_year=year, releases=release, hearing_impaired=hi,
              provider_name="opensubtitles", id=sid or f"{name}{year}{release}", text=None)


class Variants(unittest.TestCase):
    def test_other_ways_of_writing_it(self):
        v = engine.title_variants("X-Men - The Last Stand")
        self.assertEqual(v[0], "X-Men: The Last Stand")
        self.assertIn("X Men The Last Stand", v)
        self.assertEqual(v[-1], "X-Men")                              # the parts last
        self.assertIn("The Last Stand", v)
        self.assertIn("Agents of S.H.I.E.L.D.", engine.title_variants("Marvel's Agents of S.H.I.E.L.D."))
        self.assertIn("Marvel's Agents of SHIELD", engine.title_variants("Marvel's Agents of S.H.I.E.L.D."))
        self.assertIn("Law and Order", engine.title_variants("Law & Order"))
        self.assertIn("Rookie", engine.title_variants("The Rookie"))

    def test_a_misspelt_word_left_out(self):
        v = engine.title_variants("Adventures of the Gummi Bares")
        self.assertIn("Adventures of the Gummi", v)
        self.assertNotIn("Adventures of the Gummi Bares", v)       # not the title itself


class Clues(unittest.TestCase):
    def video(self, name, title, year=None):
        return NS(name=name, title=title, year=year)

    def test_the_name_and_year_pick_the_film(self):
        v = self.video("X-Men - The Last Stand.m4v", "X-Men")
        right = sub("X-Men: The Last Stand", 2006, "X-Men.The.Last.Stand.2006.DVDRip")
        first = sub("X-Men", 2000, "X-Men.2000.DVDRip")
        other = sub("The Last Stand", 2013, "The.Last.Stand.2013.BluRay")
        scores = [engine.clue_score(s, v) for s in (right, first, other)]
        self.assertEqual(max(scores), scores[0])
        self.assertGreater(scores[0], scores[1])
        self.assertGreater(scores[0], scores[2])

    def test_the_year_counts(self):
        v = self.video("Total Recall (1990).mkv", "Total Recall", 1990)
        old, new = sub("Total Recall", 1990), sub("Total Recall", 2012)
        self.assertGreater(engine.clue_score(old, v), engine.clue_score(new, v))

    def test_misspelt_words_still_fit(self):
        v = self.video("Pirates of the Carribean.mkv", "Pirates of the Carribean")
        right = sub("Pirates of the Caribbean: The Curse of the Black Pearl", 2003)
        wrong = sub("Pirates", 2005)
        self.assertGreater(engine.clue_score(right, v), engine.clue_score(wrong, v))
        self.assertTrue(engine.near_word("castel", {"castle"}))
        self.assertFalse(engine.near_word("cat", {"car"}))         # short words must be exact

    def test_release_junk_isnt_a_clue(self):
        self.assertEqual(engine.clue_words("X-Men.The.Last.Stand.2006.1080p.BluRay.x264-YIFY"),
                         ["x", "men", "last", "stand", "2006"])


@unittest.skipUnless(subliminal, "no subtitle finder here")
class LooksAround(unittest.TestCase):
    def test_every_spelling_pooled_the_closest_first(self):
        listed = {"X-Men: The Last Stand": [sub("X-Men: The Last Stand", 2006,
                                                "X-Men.The.Last.Stand.2006", sid=1)],
                  "X-Men": [sub("X-Men", 2000, "X-Men.2000", sid=2),
                            sub("X-Men: The Last Stand", 2006, "X.Men.3.The.Last.Stand", sid=3)],
                  "The Last Stand": [sub("The Last Stand", 2013, "The.Last.Stand.2013", sid=4)]}
        got = []

        def list_subtitles(videos, langs):
            v = next(iter(videos))
            return {v: listed.get(v.title, [])}

        def download(subs):
            got.append(subs[0].id)
            subs[0].text = "1\n00:00:01,000 --> 00:00:02,000\nHello\n"
        with mock.patch.object(subliminal, "list_subtitles", list_subtitles), \
                mock.patch.object(subliminal, "download_subtitles", download):
            out = list(engine._variant_subtitles(("X-Men - The Last Stand", None, None), ".m4v",
                                                 set()))
        self.assertEqual(got[0], 1)                  # the closest film first
        self.assertNotIn(3, got)                     # the same film isn't tried twice
        self.assertLessEqual(len(out), engine.VARIANT_TRIES)
        self.assertIn("looked up as", out[0][1])

    def test_nothing_tried_twice(self):
        one = sub("Castle", 2009, "Castle.S01E07", sid=7)
        with mock.patch.object(subliminal, "list_subtitles",
                               lambda videos, langs: {next(iter(videos)): [one]}), \
                mock.patch.object(subliminal, "download_subtitles",
                                  side_effect=AssertionError("tried again")):
            out = list(engine._variant_subtitles(("The Castle", 1, 7), ".mkv",
                                                 {engine._special_key(one)}))
        self.assertEqual(out, [])


if __name__ == "__main__":
    unittest.main()
