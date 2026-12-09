"""Tests for SKILL.md YAML frontmatter validity and metadata."""

import pathlib
from scripts.validate_skills import parse_frontmatter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def test_all_skills_have_valid_frontmatter():
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    assert len(skill_dirs) == 4
    for skill_dir in skill_dirs:
        meta = parse_frontmatter(skill_dir / "SKILL.md")
        assert meta.get("name") == skill_dir.name
        assert isinstance(meta.get("description"), str) and len(meta["description"]) > 20
