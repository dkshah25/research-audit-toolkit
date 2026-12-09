"""Tests for skill directory structure and required files."""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

EXPECTED_SKILLS = [
    "brutal-paper-reviewer",
    "citation-inquisitor",
    "figure-auditor",
    "ruthless-paper-auditor",
]


def test_expected_skills_exist():
    for name in EXPECTED_SKILLS:
        skill_dir = SKILLS_DIR / name
        assert skill_dir.is_dir(), f"Missing skill directory: {name}"
        assert (skill_dir / "SKILL.md").is_file(), f"Missing SKILL.md in {name}"


def test_supporting_references_exist():
    assert (SKILLS_DIR / "brutal-paper-reviewer" / "references" / "checklists.md").is_file()
    assert (SKILLS_DIR / "citation-inquisitor" / "references" / "failure-modes.md").is_file()
    assert (SKILLS_DIR / "citation-inquisitor" / "references" / "style-quick-rules.md").is_file()
    assert (SKILLS_DIR / "citation-inquisitor" / "scripts" / "extract_citations.py").is_file()
    assert (SKILLS_DIR / "figure-auditor" / "references" / "checklists.md").is_file()
    assert (SKILLS_DIR / "figure-auditor" / "scripts" / "figure_audit.py").is_file()
    assert (SKILLS_DIR / "ruthless-paper-auditor" / "references" / "quartile_rubric.md").is_file()
    assert (SKILLS_DIR / "ruthless-paper-auditor" / "references" / "paper_audit_checklist.md").is_file()
    assert (SKILLS_DIR / "ruthless-paper-auditor" / "references" / "code_audit_checklist.md").is_file()
