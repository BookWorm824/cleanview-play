"""The launcher's own start-up lines (`if __name__ == "__main__":`), run as a click and as "Open
with" run them (Play 1.0.93). 1.0.92's merge of CleanView 1.18.179 took CleanView's launcher and
kept Play's call to hand_over() but not hand_over() itself, so every click stopped with a
NameError before the opening box: the other tests call clicked() and hand_over() directly and
never ran these lines. Nothing opens here: clicked() and run_app() are stand-ins."""
import ast
import builtins
import importlib.machinery
import importlib.util
import json
import sys
import unittest
from unittest import mock

import support


def load():
    path = str(support.ROOT / "launcher.pyw")
    spec = importlib.util.spec_from_file_location(
        "cv_launcher_main", path,
        loader=importlib.machinery.SourceFileLoader("cv_launcher_main", path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, (support.ROOT / "launcher.pyw").read_text(encoding="utf8")


def main_block(source):
    for node in ast.parse(source).body:
        if isinstance(node, ast.If) and "__main__" in ast.unparse(node.test):
            return node
    raise AssertionError("no __main__ block")


class StartUpLines(unittest.TestCase):
    def setUp(self):
        self.mod, self.source = load()
        self.block = main_block(self.source)

    def run_block(self, argv):
        """The __main__ block's lines, in the launcher's own globals, with stand-ins."""
        seen = []
        g = dict(vars(self.mod))
        g["clicked"] = lambda: seen.append("clicked") or True
        g["run_app"] = lambda: seen.append("run_app")
        code = compile(ast.Module(body=self.block.body, type_ignores=[]), "launcher.pyw", "exec")
        note = support.SANDBOX / "open_these_main.json"
        old = sys.argv
        sys.argv = ["launcher.pyw"] + argv
        try:
            with mock.patch.object(self.mod, "OPEN_THESE", note):    # hand_over's own
                exec(code, g)
        finally:
            sys.argv = old
        return seen, note

    def test_every_name_it_uses_is_there(self):
        names = {n.id for n in ast.walk(self.block)
                 if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
        missing = [n for n in sorted(names)
                   if not hasattr(self.mod, n) and not hasattr(builtins, n)]
        self.assertEqual(missing, [], "used when CleanView is clicked, but not defined")

    def test_a_click_opens_the_box(self):
        seen, _ = self.run_block([])
        self.assertEqual(seen, ["clicked"])

    def test_open_with_hands_the_file_over(self):
        video = support.SANDBOX / "Sent by Open with.mkv"
        video.write_bytes(b"x")
        seen, note = self.run_block([str(video)])
        self.assertEqual(seen, ["clicked"])
        self.assertEqual(json.loads(note.read_text(encoding="utf8"))["paths"], [str(video)])

    def test_the_program_part_runs_the_app(self):
        seen, _ = self.run_block([self.mod.APP_PART])
        self.assertEqual(seen, ["run_app"])


if __name__ == "__main__":
    unittest.main()
