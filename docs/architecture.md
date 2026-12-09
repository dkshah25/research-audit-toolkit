# Architecture

Research Audit Toolkit is organized as four independent, self-contained Agent Skills under `skills/`.

## Design Principles

1. **Self-Contained Skills:** Each skill directory (`skills/<name>/`) contains its own `SKILL.md`, `references/`, and `scripts/`. No skill depends on files outside its own directory.
2. **Portable Paths:** All references and scripts use relative paths from the skill root (e.g., `references/checklists.md`, `scripts/figure_audit.py`).
3. **Minimal Dependencies:**
   - `ruthless-paper-auditor` and `brutal-paper-reviewer` are pure instruction + checklist skills.
   - `citation-inquisitor/scripts/extract_citations.py` uses only the Python standard library.
   - `figure-auditor/scripts/figure_audit.py` uses `pymupdf`, `pillow`, and `numpy` for PDF rendering and image analysis.
4. **Independent Distribution:** `scripts/build_packages.py` packages each skill into its own `.zip` archive as well as a combined archive.
