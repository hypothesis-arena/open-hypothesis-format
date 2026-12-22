"""Run with python3 -m unittest tests/test_ohf2.py."""
from contextlib import redirect_stderr
import io
from pathlib import Path
import tempfile
import unittest

# Legacy environments install only the dependencies of their own release.
try:
    from tools import ohf2
except ModuleNotFoundError as error:
    if error.name != "yaml":
        raise
    raise unittest.SkipTest("Install requirements-2.0.txt to run OHF 2.0 tests") from error

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/2.0"


def example(name):
    return ohf2.load_card(EXAMPLES / f"{name}.json")


class Cards(unittest.TestCase):
    def test_examples(self):
        levels = {"draft": "draft", "aging": "comparable", "biostasis": "publishable",
                  "computational": "publishable", "validation": "publishable"}
        for name, level in levels.items():
            with self.subTest(name=name):
                card = example(name)
                ohf2.validate(card, EXAMPLES)
                self.assertEqual(ohf2.readiness(card)[0], level)
                text = (EXAMPLES / f"{name}.md").read_text(encoding="utf-8")
                self.assertEqual(ohf2.md2json(text), card)
                self.assertEqual(ohf2.json2md(card), text)

    def test_dataset_url(self):
        card = example("draft")
        item = dict(scheme="SRA", id="ERR14151077", description="A < B")
        card["blocks"].append(dict(kind="data", id="runs", markdown="Runs", items=[item]))
        ohf2.validate(card, EXAMPLES)
        card["ohf"] = "2.1"
        previous = ohf2.digest(card)
        item["url"] = "https://example.org/run?x=1&y=2#metadata"
        ohf2.validate(card, EXAMPLES)
        self.assertNotEqual(previous, ohf2.digest(card))
        self.assertEqual(ohf2.md2json(ohf2.json2md(card)), card)
        self.assertIn('<a href="https://example.org/run?x=1&amp;y=2#metadata">'
                      'ERR14151077</a></td><td>A &lt; B', ohf2.render(card, EXAMPLES))
        items = card["blocks"][-1]["items"]
        items.append(dict(item, url="http://example.org/mirror"))
        with self.assertRaisesRegex(ValueError, "duplicate dataset"):
            ohf2.validate(card, EXAMPLES)
        items.pop()
        for bad in ("", "ftp://example.org", "javascript:void(0)", "/relative",
                    "https:///empty", "https://x/a b", "https://u:p@host",
                    "https://example.org:70000", "https://host\n", "https://a\\b"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                item["url"] = bad
                ohf2.validate(card, EXAMPLES)

    def test_public_map_and_audit(self):
        folder = ROOT / "examples/2.1/woodlice"
        card = ohf2.load_card(folder / "woodlice.json")
        audit = ohf2.read_json(folder / "woodlice.audit.json")
        ohf2.validate(card, folder)
        self.assertEqual(ohf2.md2json((folder / "woodlice.md").read_text()), card)
        self.assertEqual(ohf2.readiness(card, audit)[0], "audited")
        html = ohf2.render(card, folder, audit)
        for label in ("Explore by target", "Known gaps", "Result · pass", "Endpoint ·", "<table>"):
            self.assertIn(label, html)
        self.assertIn('href="#split/ugu"', html)
        with self.assertRaisesRegex(ValueError, "audit hash mismatch"):
            ohf2.render(card, folder, dict(audit, card_sha256="0" * 64))
        card["ohf"] = "2.0"
        with self.assertRaisesRegex(ValueError, "url"):
            ohf2.validate(card, folder)

    def test_markdown_boundaries(self):
        card = example("draft")
        card["blocks"][0]["markdown"] = "\n## body\n~~~yaml\n\\## text\n**Café**"
        card["topics"] = ["yes", "2026-03-04", "1.0", "µm", "text\n---\ntext"]
        self.assertEqual(ohf2.md2json(ohf2.json2md(card)), card)

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            ohf2.md2json("---\nid: x\nid: y\n---\n## claim c\n\nText\n")

    def test_hash_and_audit(self):
        card = example("aging")
        expected = card.pop("content_sha256")
        self.assertEqual(ohf2.digest(dict(reversed(card.items()))), expected)
        audit = dict(by="A reviewer", date="2026-12-20", result="pass",
                     checked="Scope", card_sha256=expected)
        self.assertEqual(ohf2.readiness(card, audit)[0], "audited")
        for result in ("fail", "inconclusive"):
            audit["result"] = result
            self.assertEqual(ohf2.readiness(card, audit)[0], "comparable")
        card["version"] += 1
        with self.assertRaisesRegex(ValueError, "audit hash"):
            ohf2.readiness(card, audit)

    def test_changed_file(self):
        card = example("computational")
        with tempfile.TemporaryDirectory() as directory:
            for item in card["files"]:
                (Path(directory) / item["path"]).write_text("different")
            with self.assertRaisesRegex(ValueError, "file hash"):
                ohf2.validate(card, Path(directory))

    def test_bad_links_and_structure(self):
        for key, update in [
            ("difference", {"kind": "guess"}),
            ("difference", {"by": "unknown"}),
            ("difference", {"unexpected": True}),
            ("chart", {"generated_from": ["#difference"]}),
            ("chart", {"file": "missing.svg"}),
            ("pooled", {"targets": ["#difference/missing"]}),
            ("pooled", {"sources": ["#difference"]}),
            ("pooled", {"estimate": {"interval": [4, 2], "unit": "cm"}}),
            ("pooled", {"direction": "yes"}),
            ("pooled", {"analysis_ref": "#pooled"}),
        ]:
            with self.subTest(key=key, fields=update):
                card = example("computational")
                card.pop("content_sha256")
                next(b for b in card["blocks"] if b["id"] == key).update(update)
                with self.assertRaises(ValueError):
                    ohf2.validate(card, EXAMPLES)

    def test_validation_requires_explicit_agent(self):
        card = example("validation")
        card.pop("content_sha256")
        next(b for b in card["blocks"] if b["kind"] == "validation").pop("by")
        with self.assertRaises(ValueError):
            ohf2.validate(card, EXAMPLES)

    def test_biostasis_scope(self):
        card = example("biostasis")
        card.pop("content_sha256")
        profile = next(b for b in card["blocks"] if b["kind"] == "profile:biostasis")
        profile["studies"][0]["arms"][0]["outcomes"][0]["stage_ref"] = "nmp"
        with self.assertRaisesRegex(ValueError, "stage"):
            ohf2.validate(card, EXAMPLES)

    def test_render(self):
        card = example("computational")
        card["title"] = "<em>Unsafe</em>"
        html = ohf2.render(card, EXAMPLES)
        self.assertNotIn(card["title"], html)
        self.assertIn("data:image/svg+xml;base64,", html)
        self.assertLess(html.index("<h2>Figures"), html.index("<h2>Evidence"))

    def test_import(self):
        old = {"standard_version": "1.5", "id": "tree", "author": {
            "source": {"citation": "M. Lane", "url": "https://example.org"},
            "layers": {"core": {"statement": {"value": "A claim", "locator": "Title"}}}},
            "added": {"layers": {
                "core": {"atoms": [{"id": "leaf", "statement": "Later leaf fall", "role": "core"}],
                         "explains": {"value": [{"observation": "Later leaf fall"}], "src": "x"}},
                "predictions": [{"id": "old", "endpoint": "Leaf fall", "direction": "later",
                                 "derives_from_atom_refs": ["leaf"]}],
                "evidence": {"lines": [{"id": "line", "target_ref": "old", "direction": "disputes",
                                        "quote": "Earlier leaf fall", "src": "x"}]}}}}
        with redirect_stderr(io.StringIO()) as log:
            card = ohf2.from15(old)
        self.assertIn("sourced evidence", log.getvalue())
        ohf2.validate(card, EXAMPLES)
        self.assertEqual(card["blocks"][0]["source"]["locator"], "Title")
        blocks = ohf2.index(card["blocks"])
        self.assertEqual(blocks["old"]["targets"], ["#claim/leaf"])
        self.assertEqual(blocks["line"]["targets"], ["#old"])
        self.assertEqual(blocks["line"]["direction"], "contradicts")
