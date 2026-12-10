"""Who a couple is (1.18.189, 2026-12-10; the owner: "yes teach", after sending videos of men with
long hair). The 11 kisses and bed scenes in the past scans here called two men or two women by
the AI on this PC were all a man and a woman, most of them a woman with very short hair."""
import unittest

import support  # noqa: F401
import cleanview as engine
import cleanview_ai as ai


def scores(mf, mm, ff):
    return {"kiss_mf": mf, "kiss_mm": mm, "kiss_ff": ff}


class FromThePictureAI(unittest.TestCase):

    def test_the_wrong_ones_arent_same_sex_any_more(self):
        # the picture AI's own scores on the wrong ones it was sure of (over 0.5)
        for s in (scores(0.28, 0.63, 0.09), scores(0.24, 0.62, 0.14), scores(0.28, 0.08, 0.64),
                  scores(0.31, 0.57, 0.12)):
            self.assertEqual(engine.clip_who(s), "?", s)

    def test_sure_ones_still_count(self):
        self.assertEqual(engine.clip_who(scores(0.10, 0.87, 0.03)), "mm")
        self.assertEqual(engine.clip_who(scores(0.05, 0.15, 0.80)), "ff")
        self.assertEqual(engine.clip_who(scores(0.55, 0.30, 0.15)), "mf")

    def test_nothing_to_go_by(self):
        self.assertEqual(engine.clip_who(None), "?")
        self.assertEqual(engine.clip_who({}), "?")
        self.assertEqual(engine.clip_who(scores(0.40, 0.35, 0.25)), "?")


class TheCloserLook(unittest.TestCase):

    def test_told_about_hair_both_ways(self):
        for kind in ("kiss", "bed"):
            q = ai.LOOK[kind][0]
            self.assertIn("Long hair alone does not make someone a woman", q)
            self.assertIn("Short hair alone does not make someone a man", q)


if __name__ == "__main__":
    unittest.main()
