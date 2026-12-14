"""A nosebleed or a little blood on gauze isn't graphic violence (1.18.200; the owner,
2026-12-14, of X-Men: The Last Stand: "in the movie it had a gauxe on the ground from a blood
nose and it cut for graphic violence")."""
import unittest

import support  # noqa: F401
import cleanview as engine
import cleanview_ai as ai


class Nosebleed(unittest.TestCase):
    def test_on_the_checklist(self):
        self.assertIn(ai.NOSEBLEED, ai.GORE_SEEN)
        self.assertEqual(ai.GORE_SEEN[-1], "none of these")
        q = ai.LOOK["gore"][0]
        self.assertIn("nosebleed", q)
        self.assertIn(ai.NOSEBLEED, q)

    def test_blood_on_gauze_is_little(self):
        v = ai._verdict({"cat": "gore"}, {"see": "x", "visible": ["blood", ai.NOSEBLEED],
                                          "cause": "minor", "medical": False})
        self.assertTrue(v["little"])
        self.assertTrue(v["keep"])                    # offered under Blood from accidents

    def test_a_bloody_wound_still_is(self):
        self.assertEqual(ai.gore_level({"visible": ["blood", "a bloody wound or cut",
                                                    ai.NOSEBLEED]}), "graphic")
        self.assertEqual(ai.gore_level({"visible": ["blood"]}), "graphic")
        self.assertEqual(ai.gore_level({"visible": ["organs or entrails", ai.NOSEBLEED]}),
                         "gore")

    def test_the_cloud_is_told_too(self):
        self.assertIn("nosebleed", engine.PIC_TEXT["graphic"])
        self.assertIn("badly hurt by another person", engine.PIC_TEXT["graphic"])
        import cleanview_claude as cc
        self.assertIn("badly hurt by another person", cc.PIC_RULES if hasattr(cc, "PIC_RULES")
                      else open(cc.__file__, encoding="utf8").read())

class HowItHappened(unittest.TestCase):
    """The same day: "graphic violence is when someone severely hurts someone else"."""
    def verdict(self, cause, seen=("blood", "a bloody wound or cut")):
        return ai._verdict({"cat": "gore"}, {"see": "x", "visible": list(seen), "cause": cause,
                                             "medical": False})

    def test_asked(self):
        q, schema = ai.LOOK["gore"]
        self.assertIn("cause", schema["required"])
        self.assertIn("badly hurt by another person", q)

    def test_a_small_injury_is_kept_for_its_own_box(self):
        self.assertTrue(self.verdict("minor")["keep"])

    def test_an_attack_is_graphic(self):
        v = self.verdict("attacked")
        self.assertTrue(v["keep"])
        self.assertEqual(v["level"], "graphic")

    def test_unclear_stays_graphic(self):
        self.assertEqual(self.verdict("unclear")["level"], "graphic")

    def test_insides_are_gore_whatever_the_cause(self):
        self.assertEqual(self.verdict("minor", ("organs or entrails",))["level"], "gore")

    def test_older_answers_as_before(self):
        v = ai._verdict({"cat": "gore"}, {"see": "x", "visible": ["blood"], "medical": False})
        self.assertEqual((v["level"], v["cause"]), ("graphic", "unclear"))



class Labels(unittest.TestCase):
    def scenes(self, cause, little=False, **opts):
        o = engine.full_opts(dict({"graphic": True, "disturbing": True, "accidents": False},
                                  **opts))
        c = {"cat": "gore", "s": 10.0, "e": 15.0,
             "verdict": {"keep": True, "level": "graphic", "cause": cause, "what": "blood",
                         "medical": False, "little": little}}
        return engine.decide_picture_scenes([c], o, True)

    def test_an_attack_is_graphic_violence(self):
        sc = self.scenes("attacked")
        self.assertEqual(sc[0]["kind"], ["Graphic violence"])
        self.assertTrue(sc[0]["sure"])

    def test_an_accident_unticked_is_offered(self):
        # "so if its a nosebleed or something minor its not ticked to checkoff"
        for cause in ("accident", "minor"):
            sc = self.scenes(cause)
            self.assertEqual(sc[0]["kind"], [engine.ACCIDENT_BLOOD])
            self.assertFalse(sc[0]["sure"])
        self.assertFalse(self.scenes("unclear", little=True)[0]["sure"])

    def test_an_accident_ticked_is_cut(self):
        sc = self.scenes("accident", accidents=True)
        self.assertEqual(sc[0]["kind"], [engine.ACCIDENT_BLOOD])
        self.assertTrue(sc[0]["sure"])

    def test_nothing_ticked_nothing_offered(self):
        self.assertEqual(self.scenes("minor", graphic=False), [])

    def test_a_bloody_nose_from_a_punch_is_violence(self):
        self.assertEqual(self.scenes("attacked", little=True)[0]["kind"], ["Violence"])

    def test_older_settings_follow_disturbing(self):
        self.assertTrue(engine.full_opts({"disturbing": True})["accidents"])
        self.assertFalse(engine.full_opts({"disturbing": False})["accidents"])

    def test_other_blood_is_offered_unticked(self):
        sc = self.scenes("other")
        self.assertEqual(sc[0]["kind"], ["Graphic violence"])
        self.assertFalse(sc[0]["sure"])
        self.assertIn("not from anyone being hurt", sc[0]["why"])


if __name__ == "__main__":
    unittest.main()
