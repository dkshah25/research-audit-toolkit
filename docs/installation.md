# Installation Guide

## Option 1: Download Pre-Built Skill Packages (Recommended for Claude.ai)

1. Go to the [Releases](https://github.com/dkshah25/research-audit-toolkit/releases) page.
2. Download either:
   - An individual skill package (`ruthless-paper-auditor.zip`, `citation-inquisitor.zip`, `figure-auditor.zip`, or `brutal-paper-reviewer.zip`), or
   - `research-audit-toolkit-skills.zip` containing all four skills.
3. In Claude.ai, open **Settings → Features / Skills** and upload the `.zip` file.

## Option 2: Install for Claude Code

Clone the repository and copy the desired skill directories into your Claude Code skills folder (`~/.claude/skills/` for global use or `.claude/skills/` for project-local use):

```bash
git clone https://github.com/dkshah25/research-audit-toolkit.git
mkdir -p ~/.claude/skills
cp -r research-audit-toolkit/skills/* ~/.claude/skills/
```

## Option 3: Install for OpenAI Codex / Other Agent Environments

Copy any skill directory from `skills/<skill-name>/` into your agent's skills directory. Each skill directory is self-contained with its `SKILL.md`, `references/`, and `scripts/`.

## Python Dependencies

- **Python 3.10+** is required for the bundled scripts.
- `citation-inquisitor/scripts/extract_citations.py` uses only the Python standard library.
- `figure-auditor/scripts/figure_audit.py` requires:
  ```bash
  pip install pymupdf pillow numpy
  ```
