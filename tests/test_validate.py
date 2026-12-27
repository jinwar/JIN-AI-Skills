import tempfile
import unittest
from pathlib import Path

from scripts.validate import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "skills/demo/SKILL.md"
        self.path.parent.mkdir(parents=True)
        self.path.write_text("---\nname: demo\ndescription: Test a demo\n---\nRun it.")
        (self.root / "README.md").write_text("[demo](skills/demo/SKILL.md)")
        (self.root / "tests").mkdir()
        (self.root / "tests/demo.md").write_text("Check the result.")

    def test_valid(self):
        self.assertEqual(list(validate(self.root)), [])

    def test_invalid_skill(self):
        original = self.path.read_text()
        for old, new in [("demo", "other"), ("Test a demo", "[]"),
                         ("Test a demo", "x" * 1025), ("Run it.", ""),
                         ("---", ""), ("demo", "[")]:
            with self.subTest(replacement=new):
                self.path.write_text(original.replace(old, new))
                self.assertTrue(list(validate(self.root)))

    def test_missing_docs(self):
        (self.root / "README.md").write_text("")
        (self.root / "tests/demo.md").write_text("")
        self.assertEqual(len(list(validate(self.root))), 2)
