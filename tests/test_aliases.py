from pathlib import Path
import json
import unittest

root = Path(__file__).resolve().parents[1]


class Aliases(unittest.TestCase):
    def test_commands(self):
        old = root / "skills/trismegistus"
        new = root / "skills/megistus"
        for entry in (old, new):
            text = (entry / "SKILL.md").read_text("utf8")
            self.assertEqual(text.splitlines()[1], "name: " + entry.name)
            self.assertIn("Read `references/trismegistus.md`", text)
            self.assertEqual((entry / "references/trismegistus.md").read_bytes(),
                             (root / "trismegistus.md").read_bytes())
        for f in old.rglob("*"):
            if f.is_file() and "__pycache__" not in f.parts:
                expected = f.read_bytes()
                if f.name == "SKILL.md":
                    expected = expected.replace(b"name: trismegistus", b"name: megistus", 1)
                self.assertEqual((new / f.relative_to(old)).read_bytes(), expected)

    def test_identity(self):
        plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["name"], "trismegistus")
        self.assertEqual(plugin["repository"], "https://github.com/andyfunke/megistus")
        self.assertEqual((root / "megistus.md").read_bytes(), (root / "trismegistus.md").read_bytes())
