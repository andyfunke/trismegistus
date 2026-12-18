"""Packaging checks only. The behavioral challenges in cases.md require review."""
import json
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
plugin = json.loads((root / ".claude-plugin/plugin.json").read_text("utf8"))
name = plugin["name"]
skill = root / "skills" / name
doc = name.replace("-", "_") + ".md"


class Distribution(unittest.TestCase):
    def test_mirror(self):
        self.assertEqual((root / doc).read_bytes(), (skill / "references" / doc).read_bytes())

    def test_contract(self):
        for path in (root / doc, skill / "SKILL.md"):
            with self.subTest(path=path):
                text = path.read_text("utf8")
                for token in ("G1", "G2", "G3", "G4", "G5", "G6", "OPEN", "PASS",
                              "FAIL", "MISSING_EVIDENCE", "STALE", "NULLIFIED", "Testgen"):
                    self.assertIn(token, text, str(path) + " missing " + token)

    def test_no_opt_out(self):
        if name == "triple-hecate":
            for path in (root / doc, root / "README.md", root / "MAN.md", skill / "SKILL.md"):
                text = path.read_text("utf8")
                for phrase in ("T3 off", "Tier 3 requires its own", "opt-in corpus profile",
                               "Tiers 1 and 2 only", "Tier 3 matrix only", "Tier 3 each require"):
                    self.assertNotIn(phrase, text, str(path) + " still says " + phrase)

    def test_plugin(self):
        marketplace = json.loads((root / ".claude-plugin/marketplace.json").read_text("utf8"))
        self.assertEqual(plugin["description"], marketplace["plugins"][0]["description"])
        self.assertIn(plugin["version"], (root / doc).read_text("utf8"))
        self.assertIn(plugin["version"], (skill / "SKILL.md").read_text("utf8"))

    def test_supergit(self):
        for path in (root / doc, skill / "SKILL.md"):
            text = path.read_text("utf8")
            self.assertIn("github.com/andyfunke/supergit/blob/main/skills/supergit/references/doctrine.md", text)
            self.assertNotIn("ecta:v1|", text)
        for script in (skill / "scripts").glob("*.py"):
            self.assertIn("from supergit.hashing import", script.read_text("utf8"))
            self.assertNotIn("hashlib", script.read_text("utf8"))

    def test_dependency_resolution(self):
        market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
        dependency = json.loads((skill / "supergit.json").read_text())
        self.assertEqual(dependency, {"name": "supergit", "version": "^1.2.0"})
        self.assertEqual(plugin["dependencies"], [dict(dependency, marketplace="supergit")])
        self.assertEqual(market["plugins"][0]["dependencies"], plugin["dependencies"])
        self.assertEqual(market["allowCrossMarketplaceDependenciesOn"], ["supergit"])

    def test_patch_convergence(self):
        for path in (root / doc, skill / "SKILL.md"):
            text = path.read_text("utf8")
            for phrase in ("approved passing receipt", "exact tested object literal",
                           "current branch", "verify both directions"):
                self.assertIn(phrase, text)
