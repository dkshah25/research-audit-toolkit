"""Tests for release ZIP package generation and archive integrity."""

import pathlib
import zipfile
from scripts.build_packages import build_combined_zip, build_skill_zip

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def test_individual_and_combined_zip_packages(tmp_path):
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    for skill_dir in skill_dirs:
        out_zip = tmp_path / f"{skill_dir.name}.zip"
        build_skill_zip(skill_dir, out_zip)
        assert out_zip.is_file()
        with zipfile.ZipFile(out_zip) as zf:
            names = zf.namelist()
            assert f"{skill_dir.name}/SKILL.md" in names
            for name in names:
                assert "__pycache__" not in name
                assert not name.endswith(".pyc")
                assert ".env" not in name

    combined = tmp_path / "research-audit-toolkit-skills.zip"
    build_combined_zip(skill_dirs, combined)
    assert combined.is_file()
    with zipfile.ZipFile(combined) as zf:
        names = zf.namelist()
        for skill_dir in skill_dirs:
            assert f"{skill_dir.name}/SKILL.md" in names
