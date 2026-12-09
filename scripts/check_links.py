"""Check relative Markdown links across repository documentation."""

from __future__ import annotations

import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_file(md_file: pathlib.Path) -> list[str]:
    """Return a list of broken relative links in md_file."""
    errors: list[str] = []
    text = md_file.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0]
        if not path_part:
            continue
        resolved = (md_file.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_file.relative_to(ROOT)}: broken link '{target}'")
    return errors


def main() -> int:
    md_files = [
        p
        for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and "dist" not in p.parts
    ]
    all_errors: list[str] = []
    for md_file in sorted(md_files):
        all_errors.extend(check_file(md_file))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: checked {len(md_files)} markdown files, 0 broken links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
