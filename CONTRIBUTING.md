# Contributing to Research Audit Toolkit

Thank you for contributing to Research Audit Toolkit.

## Development Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/dkshah25/research-audit-toolkit.git
   cd research-audit-toolkit
   ```
2. (Optional) Create a virtual environment and install development and figure-auditor dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e ".[dev,figure-auditor]"
   ```
3. Run validation and tests:
   ```bash
   python scripts/validate_skills.py
   pytest
   ```

## Repository Structure

- `skills/<skill-name>/`: Self-contained Agent Skill directories (`SKILL.md`, `references/`, `scripts/`).
- `docs/`: Installation, compatibility, architecture, and maintainer documentation.
- `scripts/`: Validation, link-checking, and release packaging scripts.
- `tests/`: Automated pytest suite using temporary fixtures.

## Skill Contribution Guidelines

- **Self-Contained:** Keep all supporting `references/` and `scripts/` inside the skill's own directory.
- **Frontmatter:** Every `SKILL.md` must start with valid YAML frontmatter containing `name` (matching the directory name) and `description`.
- **Portable Paths:** Use relative paths (e.g., `references/checklists.md`, `scripts/figure_audit.py`) rather than user- or platform-specific absolute paths.
- **Python Conventions:** Prefer the Python standard library where practical. Document any third-party dependencies in `pyproject.toml` and the skill's `SKILL.md`.
- **No Unverified Claims:** Do not advertise capabilities, compatibility, or test results that have not been verified.

## Pull Request Procedure

1. Fork the repository and create a feature branch.
2. Make your changes and add or update tests in `tests/`.
3. Run `python scripts/validate_skills.py`, `python scripts/check_links.py`, and `pytest`.
4. Submit a pull request describing what changed and how it was tested.

## Commit Message Conventions

Use clear, imperative commit messages (e.g., `Add citation extraction edge-case test`, `Fix relative path in figure-auditor`).
