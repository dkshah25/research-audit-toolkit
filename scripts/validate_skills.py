"""Validate all Agent Skills in skills/ for structure, frontmatter, and syntax."""

from __future__ import annotations

import ast
import pathlib
import sys
import yaml


ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def parse_frontmatter(skill_md: pathlib.Path) -> dict:
    """Extract and parse YAML frontmatter from a SKILL.md file."""
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{skill_md}: missing opening YAML frontmatter '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"{skill_md}: missing closing YAML frontmatter '---'")
    data = yaml.safe_load(parts[0][4:])
    if not isinstance(data, dict):
        raise ValueError(f"{skill_md}: frontmatter must be a YAML mapping")
    return data


def validate_skill(skill_dir: pathlib.Path) -> None:
    """Validate a single skill directory."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        raise FileNotFoundError(f"{skill_dir}: missing SKILL.md")

    meta = parse_frontmatter(skill_md)
    for key in ("name", "description"):
        if not meta.get(key) or not isinstance(meta[key], str):
            raise ValueError(f"{skill_md}: missing or invalid '{key}' in frontmatter")

    if meta["name"] != skill_dir.name:
        raise ValueError(
            f"{skill_md}: frontmatter name '{meta['name']}' != directory '{skill_dir.name}'"
        )

    for py_file in skill_dir.rglob("*.py"):
        ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found: {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print("ERROR: no skill directories found", file=sys.stderr)
        return 1

    for skill_dir in skill_dirs:
        validate_skill(skill_dir)
        print(f"OK: {skill_dir.name}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
