"""Create starter files in a JIN AI Skills checkout without overwriting work."""
import argparse
import re
from pathlib import Path


def start(root, name):
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Use 1–64 lowercase letters or digits with single hyphens between words.")
    template = root / "templates/SKILL.md.template"
    if not all((root / d).is_dir() for d in ("skills", "tests")) or not template.is_file():
        raise ValueError("Run from the JIN-AI-Skills repository root.")
    body = template.read_text(encoding="utf-8")
    if "name: my-skill" not in body:
        raise ValueError("Template changed. Inspect the name field before continuing.")
    body = body.replace("name: my-skill", f'name: "{name}"', 1)
    body = body.replace("# My skill", "# " + name.replace("-", " ").capitalize(), 1)
    folder = root / "skills" / name
    cases = root / "tests" / f"{name}.md"
    if cases.exists() or cases.is_symlink():
        raise FileExistsError(cases)
    folder.mkdir()
    skill = folder / "SKILL.md"
    with skill.open("x", encoding="utf-8") as file:
        file.write(body)
    with cases.open("x", encoding="utf-8") as file:
        file.write(f"# {name} checks\n\n| Scenario | Prompt | Expected result |\n| --- | --- | --- |\n")
        for case in ("Success", "Missing access or input", "Retry", "Outside scope"):
            file.write(f"| {case} | TODO | TODO |\n")
    return skill, cases


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    args = parser.parse_args()
    try:
        for path in start(Path.cwd(), args.name):
            print(path)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("Complete both drafts, the README catalog and CHANGELOG before validation.")
