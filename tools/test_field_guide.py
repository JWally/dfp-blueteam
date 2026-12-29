"""Tests for the offline guide. Run from the root with python3 -B -m unittest tools.test_field_guide."""
import json
import re
import subprocess
import unittest
from collections import Counter
from html.parser import HTMLParser

from . import build_field_guide as guide
from . import check_catalog as catalog


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.references = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.targets.append(attrs["id"])
        href = attrs.get("href", "")
        if href.startswith("#"):
            self.references.add(href[1:])


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.data = catalog.load()
        cls.html = guide.render(cls.rows, cls.data)
        cls.numbered = catalog.markdown(cls.rows, cls.data)

    def test_missing_and_variable_samples_are_distinct(self):
        for mode, sample, outcome in (
                ("pair", "000/111", "hit"), ("pair", "111/111", "both"),
                ("pair", "000/000", "miss"), ("pair", "111/000", "reverse"),
                ("pair", "001/111", "mixed"), ("pair", "0-0/111", "gap"),
                ("pair", "000/--0", "gap"), ("event", "---/111", "yes"),
                ("event", "---/000", "no"), ("event", "---/1-1", "gap"),
                ("control", "111/111", "yes"), ("control", "000/111", "mixed")):
            with self.subTest(mode=mode, sample=sample):
                self.assertEqual(catalog.classify(sample, mode), outcome)

    def test_manifest_and_coverage(self):
        info = guide.INDEX["numbered_catalog"]
        self.assertEqual(info["checks"], len(self.rows))
        self.assertEqual(info["builds"], len(self.data["builds"]))
        self.assertEqual(info["runs_per_arm"], self.data["runs_per_arm"])
        self.assertEqual(set(guide.CHECKS), {p["topic"] for p in self.rows})
        self.assertEqual(Counter(p["mode"] for p in self.rows),
                         dict(pair=info["paired"], event=info["input_only"],
                              control=info["self_tests"], fixture=info["examples_only"]))
        self.assertEqual(self.data["launches"], [2 * info["runs_per_arm"]] * info["builds"])
        self.assertEqual(self.data["in_browser_fixtures"], [2] * info["builds"])
        for p in self.rows:
            members = [name for group in p["groups"].values() for name in group]
            self.assertCountEqual(members, self.data["builds"] if p["pairs"] else [])
            if p["mode"] == "control":
                self.assertEqual(p["groups"], {"yes": self.data["builds"]})

    def test_method_rank_ignores_input_only_evidence(self):
        methods = [p["method"] or 0 for p in self.rows]
        self.assertEqual(methods, sorted(methods, reverse=True))
        self.assertEqual([p["rank"] for p in self.rows], list(range(1, len(self.rows) + 1)))
        self.assertIn(f'{sum(bool(n) for n in methods)} techniques, including '
                      f'{sum(n > 1 for n in methods)}', (guide.GUIDE / "testing.md").read_text())

    def test_published_examples(self):
        # Each generated snippet has its own scope and complete synthetic inputs.
        blocks = re.findall(r"^```js\n(.*?)^```", self.numbered, re.M | re.S)
        self.assertEqual(len(self.rows), len(blocks))
        source = []
        for p, block in zip(self.rows, blocks):
            positive, negative = json.dumps(p["positive"]), json.dumps(p["negative"])
            source.append("{\n" + block +
                          f'if (check({positive}) !== true || check({negative}) !== false) '
                          f'throw Error({json.dumps(p["id"])});\n}}')
        subprocess.run(["node", "-"], input="\n".join(source), text=True, check=True)

    def test_navigation(self):
        parser = Anchors()
        parser.feed(self.html)
        self.assertEqual(len(set(parser.targets)), len(parser.targets))
        self.assertEqual(parser.references.difference(parser.targets), set())
        self.assertEqual({i for i in parser.targets if i.startswith("sig-")},
                         {"sig-" + p["id"] for p in self.rows})

    def test_generated_files_current(self):
        self.assertEqual((guide.GUIDE / "index.html").read_text(), self.html)
        self.assertEqual((guide.GUIDE / "numbered.md").read_text(), self.numbered)
