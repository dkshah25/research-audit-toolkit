# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-09

### Added
- Initial public release of Research Audit Toolkit.
- `skills/ruthless-paper-auditor/`: Exhaustive manuscript and codebase auditor with `quartile_rubric.md`, `paper_audit_checklist.md`, and `code_audit_checklist.md`.
- `skills/citation-inquisitor/`: Adversarial citation and reference verifier with `failure-modes.md`, `style-quick-rules.md`, and `scripts/extract_citations.py`.
- `skills/figure-auditor/`: Scientific figure and visual integrity auditor with `checklists.md` and `scripts/figure_audit.py`.
- `skills/brutal-paper-reviewer/`: Adversarial academic peer-review simulator with `checklists.md`.
- Repository documentation (`README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff`, and `docs/`).
- Validation suite (`scripts/validate_skills.py`, `scripts/build_packages.py`, `scripts/check_links.py`, `tests/`).
- GitHub Actions workflows for automated validation (`validate.yml`) and release packaging (`release.yml`).

### Changed
- Updated `skills/figure-auditor/SKILL.md` to use portable relative script paths (`scripts/figure_audit.py`) instead of a hardcoded `/mnt/skills/user/` path.
