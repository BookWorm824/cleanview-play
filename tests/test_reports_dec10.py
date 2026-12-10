"""Her reports on the desktop, 2026-12-10 (1.18.193): Bones S1, NCIS: New York S1E1-7, Tracker S1,
The Rookie S1E11-20 and The Resident S1/S2 (the owner: "go through them", then "Yes, build
them")."""
import unittest

import support  # noqa: F401
import cleanview as engine
import cleanview_claude as cc
import cvcore as cl


class SubtitleFiles(unittest.TestCase):
    def test_webvtt_pieces_joined(self):
        """Bones S1: "This is a crime scene. WEBVTT X-TIMESTAMP-MAP=..." five times an episode."""
        text = ("1\n00:06:11,540 --> 00:06:13,000\nThis is a crime scene.\nWEBVTT\n"
                "X-TIMESTAMP-MAP=LOCAL:00:00:00.000,MPEGTS:0\n\n"
                "2\n00:06:14,000 --> 00:06:15,000\nBooth &amp; Brennan.\n")
        cues = engine.parse_srt(text)
        self.assertEqual([c["text"] for c in cues], ["This is a crime scene.",
                                                     "Booth & Brennan."])

    def test_all_capital_note_kept(self):
        cues = engine.parse_srt("1\n00:00:01,000 --> 00:00:02,000\nNOTE THE BRUISING.\n")
        self.assertEqual(cues[0]["text"], "NOTE THE BRUISING.")


class EndCredits(unittest.TestCase):
    """The Rookie S1E11-E20: a "damn" heard ~40 s after the last line in 9 episodes."""

    def test_offered_unticked(self):
        cues = [{"s": 2500.0, "e": 2519.0, "text": "How about just a shadow box to put it in?"}]
        mutes = [{"s": 2509.8, "e": 2510.4, "src": "audio", "word": "oh my god"},
                 {"s": 2559.98, "e": 2560.3, "src": "audio", "word": "d***"},
                 {"s": 2560.0, "e": 2560.5, "src": "subtitles", "word": "h***"}]
        self.assertEqual(engine.over_end_credits(mutes, cues, 2600.0), 1)
        self.assertNotIn("keep", mutes[0])
        self.assertTrue(mutes[1]["keep"])
        self.assertEqual(mutes[1]["after_end"], 41)
        self.assertNotIn("keep", mutes[2])

    def test_subtitles_ending_halfway_dont_count(self):
        """A two-part episode whose subtitles were only the first part's."""
        cues = [{"s": 700.0, "e": 731.0, "text": "Bye!"}]
        mutes = [{"s": 1266.6, "e": 1267.0, "src": "audio", "word": "s***"}]
        self.assertEqual(engine.over_end_credits(mutes, cues, 1441.5), 0)
        mutes = [{"s": 1420.0, "e": 1420.5, "src": "audio", "word": "d***"}]
        self.assertEqual(engine.over_end_credits(
            mutes, [{"s": 1370.0, "e": 1380.0, "text": "Bye!"}], 1441.5), 1)

    def test_no_subtitles_nothing_changes(self):
        mutes = [{"s": 5000.0, "e": 5000.5, "src": "audio", "word": "d***"}]
        self.assertEqual(engine.over_end_credits(mutes, []), 0)

    def test_the_review_is_told(self):
        st = {"lines": [], "mutes": [{"s": 2559.98, "e": 2560.3, "src": "audio", "word": "d***",
                                      "raw": "damn", "cat": "mild", "keep": True,
                                      "after_end": 41}]}
        _, text = cc.candidates(st)
        self.assertIn("over the end credits", text)


def muted(text):
    w = [cl.norm(x) for x in text.split()]
    return [" ".join(w[i:j]) for i, j, c in cl.find_language(w, cl.cats_for(["mild"]))]


class Screwed(unittest.TestCase):
    """Tracker S1: she ticked "screwed" herself three times; "Sully screwed up" went through."""

    def test_messed_up(self):
        for t, want in (("But the odds are Sully screwed up,", ["screwed up"]),
                        ("I just don't want to screw it up.", ["screw it up"]),
                        ("Jeff was a total screw-up.", ["screwup"]),
                        ("He screwed Sun's family.", ["screwed"])):
            self.assertEqual(muted(t), want, t)

    def test_not_messed_up(self):
        for t in ("She screwed up her eyes against the sun.", "He screwed up his courage.",
                  "She screwed it up into a ball.", "He screwed his eyes shut.",
                  "Screw the lid on tight.", "He screwed the bracket onto the wall."):
            self.assertEqual(muted(t), [], t)


def muted_as(text, groups=("swearing", "mild", "minced")):
    w = [cl.norm(x) for x in text.split()]
    return [" ".join(w[i:j]) for i, j, c in cl.find_language(w, cl.cats_for(list(groups)))]


class SonOfA(unittest.TestCase):
    """1.18.194 (the owner, of a line with only its last word starred: "Son of a need muted as
    well (when used as profanity)")."""

    def test_muted_with_the_swear(self):
        self.assertEqual(muted_as("You son of a bitch!"), ["son of a bitch"])
        self.assertEqual(muted_as("You son of a b****"), ["son of a bitch"])
        self.assertEqual(muted_as("Those sons of bitches got away"), ["sons of bitches"])
        self.assertEqual(muted_as("That bitch"), ["bitch"])

    def test_left_alone_otherwise(self):
        for t in ("He is the son of a preacher man", "the Son of God",
                  "She is the daughter of a farmer"):
            self.assertEqual(muted_as(t), [], t)
        self.assertEqual(muted_as("the son of a damn fool farmer"), ["damn"])
        self.assertEqual(muted_as("You son of a gun!"), ["son of a gun"])
