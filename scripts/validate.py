"""Check skill metadata and required repository documentation."""
import re
from pathlib import Path

import yaml


def check_skill(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("missing YAML front matter delimiters")
    end = lines.index("---", 1)
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(metadata, dict):
        raise ValueError("expected a YAML mapping")
    name = path.parent.name
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        raise ValueError("invalid folder name")
    if metadata.get("name") != name:
        raise ValueError("name must match the skill folder")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must contain 1–1024 characters")
    if not any(line.strip() for line in lines[end + 1:]):
        raise ValueError("missing instructions")


def validate(root):
    catalog = (root / "README.md").read_text(encoding="utf-8")
    folders = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    if not folders:
        yield "no skill folders found"
    for folder in folders:
        path = folder / "SKILL.md"
        relative = path.relative_to(root).as_posix()
        try:
            check_skill(path)
        except (OSError, ValueError, yaml.YAMLError) as error:
            yield f"{relative}: {error}"
        if f"({relative})" not in catalog:
            yield f"{relative}: missing README link"
        cases = root / "tests" / f"{folder.name}.md"
        if not cases.is_file() or not cases.read_text(encoding="utf-8").strip():
            yield f"{folder.name}: missing manual test cases"


if __name__ == "__main__":
    errors = list(validate(Path(__file__).resolve().parents[1]))
    if errors:
        raise SystemExit("\n".join(errors))
    print("Skill checks passed.")
