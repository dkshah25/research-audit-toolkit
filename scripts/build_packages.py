"""Build individual and combined .zip packages for all skills in skills/."""

from __future__ import annotations

import pathlib
import sys
import zipfile


ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"
EXCLUDED_PARTS = {"__pycache__", ".git", ".pytest_cache", ".venv", "venv"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".skill"}


def should_include(path: pathlib.Path) -> bool:
    """Return True if path should be included in a release archive."""
    if any(part in EXCLUDED_PARTS for part in path.parts):
        return False
    if path.name.startswith(".env") or path.suffix in EXCLUDED_SUFFIXES:
        return False
    return path.is_file()


def build_skill_zip(skill_dir: pathlib.Path, out_zip: pathlib.Path) -> None:
    """Create a zip archive for a single skill with <skill-name>/ as root."""
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            if should_include(file_path):
                arcname = file_path.relative_to(SKILLS_DIR).as_posix()
                zf.write(file_path, arcname)


def build_combined_zip(skill_dirs: list[pathlib.Path], out_zip: pathlib.Path) -> None:
    """Create a combined zip archive containing all skill directories."""
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for skill_dir in skill_dirs:
            for file_path in sorted(skill_dir.rglob("*")):
                if should_include(file_path):
                    arcname = file_path.relative_to(SKILLS_DIR).as_posix()
                    zf.write(file_path, arcname)


def main() -> int:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print("ERROR: no skill directories found", file=sys.stderr)
        return 1

    for skill_dir in skill_dirs:
        out_zip = DIST_DIR / f"{skill_dir.name}.zip"
        build_skill_zip(skill_dir, out_zip)
        print(f"Built {out_zip.relative_to(ROOT)}")

    combined_zip = DIST_DIR / "research-audit-toolkit-skills.zip"
    build_combined_zip(skill_dirs, combined_zip)
    print(f"Built {combined_zip.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
