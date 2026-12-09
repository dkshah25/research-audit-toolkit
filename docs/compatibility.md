# Compatibility

This document distinguishes four separate dimensions of compatibility:

1. **Skill Format Compatibility:** Standard `SKILL.md` with YAML frontmatter (`name`, `description`) and relative `references/` and `scripts/` paths.
2. **Instruction Compatibility:** Whether the agent follows the markdown workflow and checklists.
3. **Tool Compatibility:** Whether the host environment provides the tools referenced in the skill (`web_search`, `web_fetch`, bash/shell, file reading, image viewing).
4. **Actual Tested Compatibility:** What has been directly verified in this repository.

## Platform Breakdown

### Claude.ai
- **Format:** Compatible (uploadable `.zip` packages).
- **Tools:** Supports file uploads, code execution, web search/fetch, and image viewing.
- **Note:** `figure-auditor` was updated from a hardcoded `/mnt/skills/user/figure-auditor/scripts/figure_audit.py` path to the portable relative path `scripts/figure_audit.py`.

### Claude Code
- **Format:** Compatible (`~/.claude/skills/<skill-name>/`).
- **Tools:** Full local file, shell, and web tool support.

### OpenAI Codex & Other Agent Skills Environments
- **Format:** Compatible (`SKILL.md` + `references/` + `scripts/`).
- **Tool Mapping:**
  - `citation-inquisitor` references `web_search` and `web_fetch`. In environments with different tool names (e.g., `search_web` or browser tools), map those equivalent capabilities. If no web search/fetch tool is available, `citation-inquisitor` can still run `scripts/extract_citations.py` locally, but cannot verify external DOIs or claims.
  - `figure-auditor` requires Python (`pymupdf`, `pillow`, `numpy`) and an agent capable of viewing rendered PNGs.

## Tested Compatibility in This Repository
- Automated tests in `tests/` verify `SKILL.md` frontmatter, directory structure, relative links, ZIP package integrity, and local Python script execution (`extract_citations.py` and `figure_audit.py` CLI/syntax).
- Live end-to-end LLM execution across Claude.ai, Claude Code, and Codex is not automated in CI.
