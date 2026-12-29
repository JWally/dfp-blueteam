import unittest

from release_check import review


def asset(name, **extra):
    row = dict(path=name, sourceMapLink=False, inlineMap=False, debugBuild=False)
    row.update(extra)
    return row


class ReleaseCheckTests(unittest.TestCase):
    def test_expected_build(self):
        self.assertEqual(review(["app.js", "widget.wasm"],
                                [asset("widget.wasm"), asset("app.js")]), [])

    def test_inventory_changed(self):
        self.assertEqual(review(["a.js"], [asset("b.js")]),
                         [("a.js", "missing"), ("b.js", "unexpected")])

    def test_debug_artifact_even_if_approved(self):
        for name in ("main.js.map", "style.css.map.br", "module.DWARF", "lib.map.gz"):
            with self.subTest(name=name):
                self.assertIn((name, "debug artifact"), review([name], [asset(name)]))

    def test_metadata(self):
        for flag in ("sourceMapLink", "inlineMap", "debugBuild"):
            with self.subTest(flag=flag):
                self.assertEqual(review(["a"], [asset("a", **{flag: True})]), [("a", flag)])
                row = asset("a")
                del row[flag]
                self.assertEqual(review(["a"], [row]), [("a", "unknown " + flag)])
                self.assertEqual(review(["a"], [asset("a", **{flag: 0})]), [("a", "unknown " + flag)])

    def test_reject_empty_duplicate_or_malformed_lists(self):
        for allowed, public in (([], []), (["a"], []), (["a", "a"], [asset("a")]),
                                (["a"], [asset("a"), asset("a")]), (["a"], [{}]),
                                (["a"], ["a"]), ([" "], [asset("a")])):
            with self.assertRaises(ValueError):
                review(allowed, public)
