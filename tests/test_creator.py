import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile

from scripts.validate import check_skill

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/jin-skill-creator/scripts/start_skill.py"


class CreatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("skills", "tests", "templates"):
            (self.root / folder).mkdir()
        template = Path("templates/SKILL.md.template")
        copyfile(ROOT / template, self.root / template)

    def create(self, name):
        return subprocess.run([sys.executable, SCRIPT, name], cwd=self.root,
                              capture_output=True, text=True)

    def test_starter(self):
        for name in ("meeting-recap", "yes", "123"):
            result = self.create(name)
            self.assertEqual(result.returncode, 0, result.stderr)
            check_skill(self.root / "skills" / name / "SKILL.md")
            self.assertIn("Retry", (self.root / f"tests/{name}.md").read_text())

    def test_collision(self):
        for path in ("tests/demo.md", "skills/demo/SKILL.md"):
            target = self.root / path
            target.parent.mkdir(exist_ok=True)
            target.write_text("preserve")
            self.assertNotEqual(self.create("demo").returncode, 0)
            self.assertEqual(target.read_text(), "preserve")
            if path.startswith("tests"):
                self.assertFalse((self.root / "skills/demo").exists())
                target.unlink()
        self.assertFalse((self.root / "tests/demo.md").exists())

    def test_invalid_names(self):
        for name in ("../escape", "Bad", "a--b", "a" * 65):
            self.assertNotEqual(self.create(name).returncode, 0)
        self.assertEqual(list((self.root / "skills").iterdir()), [])
