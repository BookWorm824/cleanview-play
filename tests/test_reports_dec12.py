"""From the owner's laptop report of Criminal Minds S3E1 (2026-12-12, adults, 1.18.195):
"DORMS ARE STILL SINGLE-SEX." had "sex" muted. "sex" meaning men or women isn't sex talk."""
import unittest

import support  # noqa: F401  (sets up the sandbox)
import cleanview as engine

SEXREF = engine.LINE_WORDS["sexref"]


class SingleSex(unittest.TestCase):
    def test_men_or_women_not_muted(self):
        for line in ("DORMS ARE STILL SINGLE-SEX.", "It's a single sex school.",
                     "The mixed-sex dorms open in May.", "a mixed sex team",
                     "They fought for same-sex marriage.", "an opposite-sex friend",
                     "a one-sex ward", "the opposite sex", "regardless of sex"):
            with self.subTest(line=line):
                self.assertIsNone(SEXREF.search(line))

    def test_sex_talk_still_muted(self):
        for line in ("They had sex.", "All he thinks about is sex.", "Single, sex-crazed and broke.",
                     "sex on the beach"):
            with self.subTest(line=line):
                self.assertIsNotNone(SEXREF.search(line))


if __name__ == "__main__":
    unittest.main()
