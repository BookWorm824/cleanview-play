"""From the owner's The Rookie S3-S4 and The Resident S4-S5 reports (1.18.203, 2026-12-15).

- Words she ticked herself that no list had: "Screw Tim.", "Jackson's screwed", "How screwed
  am I?", "doesn't screw with your head", "tear me a new one", "hellscape", "hellbent", and
  sexual words (skanky, putz, perv, kinky, boob, porn, sexy, pimpin', genitalia).
- Every line the review said "just the word" for in a sexual, sleeping-around, flirting or
  crude line (11 of 11) she ticked whole herself: "Uh...four condoms.", "Drunk off his ass."
- In her clean copies the review kept adding lines whose only "problem" was a word the copy
  already blanked out ("— it."): she unticked 89 of them.
"""
import inspect
import unittest

import support  # noqa: F401  (sets up the sandbox first)
import cleanview as engine
import cleanview_claude as cc
import cvcore as cl

CATS = sorted({c for g in cl.GROUPS.values() for c in g} | {"sexwords", "crudewords"})


def muted(text):
    words = [w for w in (cl.norm(t) for t in text.split()) if w]
    return [" ".join(words[i:j]) for i, j, _ in cl.find_language(words, CATS)]


class HerWords(unittest.TestCase):
    def test_screw_as_a_swear(self):
        for text, want in [("Uh, all due respect, screw Tim.", ["screw"]),
                           ("Screw five seconds. Now.", ["screw"]),
                           ("You know what? Screw Patrice.", ["screw"]),
                           ("but screw what anyone else thinks.", ["screw"]),
                           ('So, then I was like, "Screw resignation."', ["screw"]),
                           ("I thought -- screw school,", ["screw"]),
                           ("Doug realizes we're shadowing him, Jackson's screwed.", ["screwed"]),
                           ("How screwed am I?", ["screwed"]),
                           ("doesn't screw with your head.", ["screw with your head"])]:
            self.assertEqual(muted(text), want, text)

    def test_screw_fixing_things_is_fine(self):
        for text in ["Hand me that screw.", "Screw the lid on tight.", "Screw it in.",
                     "Screw each one in.", "The lid's screwed on tight.", "a loose screw"]:
            self.assertEqual(muted(text), [], text)

    def test_the_others(self):
        for text, want in [("That my ex was gonna tear me a new one", ["tear me a new one"]),
                           ('in a "Brazil"-style bureaucratic hellscape.', ["hellscape"]),
                           ("They seem hellbent on ending my career.", ["hellbent"]),
                           ("His skanky girlfriend doesn't like me being there.", ["skanky"]),
                           ("What a putz.", ["putz"]),
                           ("watching us like some perv.", ["perv"]),
                           ("It sounds very kinky.", ["kinky"]),
                           ("And, somehow, banana under my boob.", ["boob"]),
                           ("Food porn...", ["porn"]),
                           ("You were the sexy cheerleader", ["sexy"]),
                           ("Pimpin' if you gotta know", ["pimpin'"]),
                           ("I certainly didn't see any external genitalia,", ["genitalia"])]:
            self.assertEqual([m.replace("pimpin", "pimpin'").replace("''", "'") for m in muted(text)],
                             want, text)

    def test_not_these(self):
        for text in ["I love fudge brownies.", "a pimple", "work out the kinks", "a dog lover"]:
            self.assertEqual(muted(text), [], text)


class WholeLine(unittest.TestCase):
    def test_flagged_lines_go_whole(self):
        for types, word in [(["sexref"], "condoms"), (["crude"], "ass"), (["casual"], "hell"),
                            (["sexref"], "heck"), (["sexref"], "porn")]:
            self.assertTrue(cc.whole_line_anyway(types, word), (types, word))

    def test_drunk_alone_stays_just_the_word(self):
        self.assertFalse(cc.whole_line_anyway(["crude"], "drunk"))

    def test_other_lines_unchanged(self):
        self.assertFalse(cc.whole_line_anyway(["claude"], "damn"))
        self.assertFalse(cc.whole_line_anyway([], "hell"))

    def test_review_uses_it(self):
        self.assertIn("whole_line_anyway", inspect.getsource(cc.review))


class BlankedWords(unittest.TestCase):
    def test_her_unticked_lines(self):
        for text, why in [("— it. I'm starting compressions.",
                           "Blanked-out swear, most likely 'damn it'"),
                          ("Oh, — — for neck pillows.", "Hidden words, probably 'thank God'"),
                          ("Of course. She's been through — and back.",
                           "'been through hell and back'"),
                          ("you-- you… —, —.", "Hidden words in subtitles")]:
            self.assertTrue(engine.blanked_only(text, why), text)

    def test_a_real_problem_still_counts(self):
        self.assertFalse(engine.blanked_only("Annoyed the — out of me, you sexy thing.",
                                             "'sexy thing' is flirting"))
        self.assertFalse(engine.blanked_only("Damn it, we're operating underwater.",
                                             "Blanked-out swear"))

    def test_review_told(self):
        src = " ".join(inspect.getsource(cc.review).split()).replace('" "', "")
        self.assertIn("marks a word CleanView already muted", src)


if __name__ == "__main__":
    unittest.main()
