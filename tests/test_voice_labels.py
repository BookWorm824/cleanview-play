"""Who's talking, from the subtitles' speaker labels (1.18.189, 2026-12-10; the owner: "would this
help differentiate men and woman and children?", "can you build the hearing impaired change you
talked about first")."""
import unittest

import support  # noqa: F401
import cleanview as engine


def line(text, who=""):
    return {"s": 0.0, "e": 1.0, "text": text, "who": who}


class Labels(unittest.TestCase):

    def test_kinds(self):
        for who, kind in (("MAN", "man"), ("Woman #2", "woman"), ("Man 1", "man"),
                          ("Little Girl", "child"), ("GIRL", "child"), ("Boy", "child"),
                          ("Old Man On Tv", "man"), ("Young Woman", "woman"), ("Mom", "woman"),
                          ("Both", None), ("All", None), ("Dispatch", None), ("Nolan", None),
                          ("Little Man", None), ("", None)):
            self.assertEqual(engine.label_kind(who), kind, who)

    def test_a_label_sets_its_line(self):
        lines = [line("Get down!", "Man"), line("All right, children, line up.", "Woman"),
                 line("Mommy!", "Little Girl")]
        g = [{"spk": "Speaker 1", "g": "woman"}, {"spk": "Speaker 2", "g": "child"},
             {"spk": "Speaker 3", "g": "?"}]
        self.assertEqual(engine.voices_from_labels(lines, g), 3)
        self.assertEqual([x["g"] for x in g], ["man", "woman", "child"])

    def test_a_names_usual_voice(self):
        lines = [line(f"Line {i}", "Nolan") for i in range(5)] + [line("Hi", "Lucy")]
        g = [{"spk": "Nolan", "g": x} for x in ("man", "man", "woman", "man", "?")] + \
            [{"spk": "Lucy", "g": "woman"}]
        self.assertEqual(engine.voices_from_labels(lines, g), 2)
        self.assertEqual([x["g"] for x in g], ["man"] * 5 + ["woman"])

    def test_no_usual_voice_no_change(self):
        lines = [line(f"Line {i}", "Sam") for i in range(4)]
        g = [{"spk": "Sam", "g": x} for x in ("man", "woman", "man", "woman")]
        self.assertEqual(engine.voices_from_labels(lines, g), 0)

    def test_the_named_voices_other_lines(self):
        """Lines of the voice the subtitles named, without a label: only where the voice
        couldn't tell (the speaker numbers can lump people together)."""
        lines = [line(f"Line {i}", "Booth") for i in range(3)] + [line("a"), line("b")]
        g = [{"spk": "Booth", "g": "man"}] * 3 + [{"spk": "Booth", "g": "?"},
                                                  {"spk": "Booth", "g": "woman"}]
        g = [dict(x) for x in g]
        engine.voices_from_labels(lines, g)
        self.assertEqual([x["g"] for x in g], ["man", "man", "man", "man", "woman"])


if __name__ == "__main__":
    unittest.main()
