"""Hearing-impaired subtitles first (1.18.189, 2026-12-10; the owner: "can you find the hearing
imppaired subtitles for when a movie starts scanning", "instead of regular"). The site's score
used to win over the hearing-impaired preference, so a regular set for the same release came
first."""
import importlib.util
import unittest

import support  # noqa: F401
import cleanview as engine

HAVE = importlib.util.find_spec("subliminal") is not None


class Sub:
    """A listed subtitle: what it matches and whether it's hearing-impaired."""

    def __init__(self, matches, hi, name=""):
        self.matches, self.hearing_impaired, self.name = set(matches), hi, name
        self.movie_name, self.movie_year = name, None

    def get_matches(self, video):
        return set(self.matches)


@unittest.skipUnless(HAVE, "the subtitle finder isn't installed")
class HearingImpairedFirst(unittest.TestCase):

    def setUp(self):
        import subliminal
        self.movie = subliminal.Movie("Pollyanna.mkv", "Pollyanna", year=1960)
        self.episode = subliminal.Episode("Castle S02E10.mkv", "Castle", 2, 10)

    def order(self, subs, video):
        return [s.name for s in engine.subtitle_order(
            subs, lambda s: engine.hi_first_score(s, video))]

    def test_movie(self):
        subs = [Sub({"title", "year", "release_group", "source"}, False, "regular, same release"),
                Sub({"hash", "title", "year"}, False, "regular, this very file"),
                Sub({"title", "year"}, True, "hearing-impaired")]
        self.assertEqual(self.order(subs, self.movie)[0], "hearing-impaired")

    def test_another_movie_doesnt_win(self):
        subs = [Sub({"year"}, True, "another movie, hearing-impaired"),
                Sub({"title", "year"}, False, "this movie")]
        self.assertEqual(self.order(subs, self.movie)[0], "this movie")

    def test_episode(self):
        subs = [Sub({"series", "season", "episode", "year", "release_group"}, False, "regular"),
                Sub({"series", "season", "episode"}, True, "hearing-impaired"),
                Sub({"series", "season"}, True, "another episode, hearing-impaired")]
        got = self.order(subs, self.episode)
        self.assertEqual(got[0], "hearing-impaired")
        self.assertLess(got.index("regular"), got.index("another episode, hearing-impaired"))

    def test_used_for_the_first_download(self):
        src = open(engine.__file__, encoding="utf8").read()
        self.assertIn("compute_score=hi_first_score", src)
        self.assertNotIn("subliminal.compute_score(s, video))", src)


def cue(t, text):
    return {"s": t, "e": t + 2.0, "text": text}


class TheVideosOwnAreRegular(unittest.TestCase):
    """333 of the 396 scans here used the video's own subtitles, nearly always the regular kind:
    hearing-impaired ones are looked up online as well, and used when they line up."""

    def setUp(self):
        import tempfile
        from pathlib import Path
        self.work = Path(tempfile.mkdtemp(dir=support.SANDBOX))
        self.regular = [cue(i * 3.0, f"Ordinary line {i}.") for i in range(40)]
        self.o = {"autosubs": True, "offline": False}

    def test_tells_the_kinds_apart(self):
        self.assertFalse(engine.looks_hearing_impaired(self.regular))
        hi = list(self.regular)
        for i in (3, 9, 15, 30):
            hi[i] = cue(i * 3.0, "[GUNSHOT]" if i % 2 else "MAN: Get down!")
        self.assertTrue(engine.looks_hearing_impaired(hi))

    def test_looked_up_once(self):
        calls = []

        def fake(path, work, log=print):
            calls.append(path)
            return "1\n00:00:01,000 --> 00:00:02,000\n[DOOR OPENS]\n", \
                "hearing-impaired subtitles (1960) downloaded from opensubtitles"
        real = engine.download_subtitles
        engine.download_subtitles = fake
        try:
            for _ in range(2):
                text, why = engine.hearing_impaired_instead("Pollyanna.mkv", self.work,
                                                            self.regular, self.o)
                self.assertIn("[DOOR OPENS]", text)
                self.assertTrue(why.startswith("hearing-impaired"))
        finally:
            engine.download_subtitles = real
        self.assertEqual(len(calls), 1)

    def test_regular_online_isnt_taken(self):
        real = engine.download_subtitles
        engine.download_subtitles = lambda p, w, log=print: (
            "1\n00:00:01,000 --> 00:00:02,000\nHi\n", "subtitles downloaded from opensubtitles")
        try:
            text, why = engine.hearing_impaired_instead("Movie.mkv", self.work, self.regular,
                                                        self.o)
        finally:
            engine.download_subtitles = real
        self.assertIsNone(text)
        self.assertEqual(why, engine.HI_NONE)

    def test_not_when_not_wanted(self):
        asked = []
        real = engine.download_subtitles
        engine.download_subtitles = lambda *a, **k: asked.append(1) or (None, "")
        try:
            hi = [cue(i * 3.0, "[SIREN WAILING]") for i in range(10)]
            for cues, o in ((hi, self.o), (self.regular, {"autosubs": False}),
                            (self.regular, {"autosubs": True, "offline": True}), ([], self.o)):
                self.assertEqual(engine.hearing_impaired_instead("M.mkv", self.work, cues, o),
                                 (None, ""))
        finally:
            engine.download_subtitles = real
        self.assertEqual(asked, [])


if __name__ == "__main__":
    unittest.main()
