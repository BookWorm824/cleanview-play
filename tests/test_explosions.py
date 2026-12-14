"""Explosions are their own tick (1.18.199; the owner, 2026-12-14, after X-Men: The Last Stand:
"should we make explosions its own line in violence?" ... "put the explosion line as its own,
default unitcked for teen and adult")."""
import unittest
from pathlib import Path

import support  # noqa: F401
import cleanview as engine


def scan(rows):
    labels = engine.TRACKED
    return {"labels": labels, "t": [i * 1.5 for i in range(len(rows))],
            "p": [[r.get(k, 0.0) for k in labels] for r in rows]}


BOOM = [{"Explosion": 0.9}] * 4
GUNS = [{"Gunshot, gunfire": 0.9}] * 4
CUE = [{"s": 10.0, "e": 20.0, "text": "[explosion]"}]


class SoundScenes(unittest.TestCase):
    def test_only_explosions_is_its_own_kind(self):
        sc = engine.violence_scenes(scan(BOOM), [])
        self.assertEqual([s["kind"] for s in sc], [["Explosions"]])
        self.assertIn("an explosion", sc[0]["why"])

    def test_gunfire_is_still_violence(self):
        self.assertEqual([s["kind"] for s in engine.violence_scenes(scan(GUNS), [])],
                         [["Violence"]])

    def test_unticked_explosions_arent_found(self):
        self.assertEqual(engine.violence_scenes(scan(BOOM), [], True, False), [])
        self.assertEqual(engine.violence_scenes(scan(GUNS), [], True, False)[0]["kind"],
                         ["Violence"])

    def test_unticked_an_explosion_isnt_gunfire_either(self):
        rows = [{"Gunshot, gunfire": 0.55, "Explosion": 0.8}] * 4
        self.assertEqual(engine.violence_scenes(scan(rows), [], True, False), [])

    def test_explosions_without_violence(self):
        self.assertEqual(engine.violence_scenes(scan(GUNS), [], False, True), [])
        self.assertEqual(engine.violence_scenes(scan(BOOM), [], False, True)[0]["kind"],
                         ["Explosions"])

    def test_subtitles(self):
        quiet = scan([{}] * 12)
        self.assertEqual(engine.violence_scenes(quiet, CUE)[0]["kind"], ["Explosions"])
        self.assertEqual(engine.violence_scenes(quiet, CUE, True, False), [])
        shots = [{"s": 10.0, "e": 20.0, "text": "[gunshots, explosion]"}]
        self.assertEqual(engine.violence_scenes(quiet, shots, True, False)[0]["kind"],
                         ["Violence"])

    def test_a_cartoons_explosion_is_a_sound_effect(self):
        sc = engine.cartoon_sound(engine.violence_scenes(scan(BOOM), []), [], True)
        self.assertFalse(sc[0]["sure"])

    def test_the_sound_check_runs_for_explosions_alone(self):
        o = engine.full_opts(dict(violence=False, sex=False, loudmusic=False, explosions=True))
        self.assertTrue(engine.needs(o)["sound"])


class WithViolence(unittest.TestCase):
    def boom(self, s, e):
        return {"s": s, "e": e, "kind": ["Explosions"], "why": "an explosion", "sure": True,
                "mute_only": True}

    def test_next_to_a_fight_seen_it_goes(self):
        fight = {"s": 100.0, "e": 110.0, "kind": ["Violence"], "why": "violence seen"}
        got = engine.explosions_with_violence([self.boom(111.0, 118.0)], [fight])
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0]["kind"], ["Violence"])
        self.assertIn("with violence by it", got[0]["why"])
        merged = engine.merge_scenes([fight] + got)
        self.assertEqual(len(merged), 1)                     # cut together with the fight
        self.assertFalse(merged[0].get("mute_only"))

    def test_blood_counts_too(self):
        blood = {"s": 50.0, "e": 55.0, "kind": ["Graphic violence"], "why": ""}
        self.assertEqual(len(engine.explosions_with_violence([self.boom(45.0, 52.0)], [blood])), 1)

    def test_on_its_own_it_stays(self):
        kiss = {"s": 100.0, "e": 110.0, "kind": ["Kiss"], "why": ""}
        far = {"s": 300.0, "e": 310.0, "kind": ["Violence"], "why": ""}
        self.assertEqual(engine.explosions_with_violence([self.boom(111.0, 118.0)],
                                                         [kiss, far]), [])


def load_ui():
    return Path(engine.__file__).with_name("CleanView.pyw").read_text("utf8")


class TheTick(unittest.TestCase):
    def test_presets(self):
        import ast
        src = load_ui()
        self.assertIn('("explosions", "Explosions', src)
        self.assertIn('"explosions",', src)                      # a filter key
        tree = ast.parse(src)
        presets = next(n for n in ast.walk(tree) if isinstance(n, ast.Assign)
                       and getattr(n.targets[0], "id", "") == "PRESETS")
        seg = ast.get_source_segment(src, presets)
        teens = seg[seg.index('"teens"'):seg.index('"adults"')]
        adults = seg[seg.index('"adults"'):]
        self.assertIn("explosions=False", teens)
        self.assertIn("accidents=False", teens)
        self.assertIn("explosions=False", adults)
        self.assertIn("accidents=False", adults)
        self.assertNotIn("explosions", seg[:seg.index('"teens"')])   # young and kids: ticked


if __name__ == "__main__":
    unittest.main()
