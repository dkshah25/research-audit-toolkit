# Research Audit Toolkit

**Challenge every claim. Verify every citation. Audit every figure. Trust no unsupported result.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v0.1.0-green.svg)](https://github.com/dkshah25/research-audit-toolkit/releases/tag/v0.1.0)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

Research Audit Toolkit is an open-source collection of four adversarial AI Agent Skills for auditing academic manuscripts, verifying citations and bibliographies, inspecting scientific figures for visual and data-ink defects, and simulating rigorous peer review.

---

## Why Research Audit Toolkit Exists

Academic manuscripts, theses, preprints, and associated research codebases frequently suffer from silent defects before submission: unverified or hallucinated citations, mismatches between reported hyperparameters and actual code, unreadable figures at print column width, and unsupported claims in abstracts.

These four skills are designed to act as an adversarial pre-submission stress test—surfacing concrete, evidence-backed defects before a real reviewer or editor does.

---

## The Four Skills

| Skill | Primary Focus | Bundled Scripts | External Dependencies |
| --- | --- | --- | --- |
| **[ruthless-paper-auditor](skills/ruthless-paper-auditor/SKILL.md)** | Full manuscript + codebase audit & quartile rubric | None | None (uses agent file/shell tools) |
| **[citation-inquisitor](skills/citation-inquisitor/SKILL.md)** | Reference existence, metadata & claim-to-source verification | `scripts/extract_citations.py` | Python stdlib; `web_search` / `web_fetch` |
| **[figure-auditor](skills/figure-auditor/SKILL.md)** | Visual, layout, DPI, color-blind & data-ink figure audit | `scripts/figure_audit.py` | `pymupdf`, `pillow`, `numpy` |
| **[brutal-paper-reviewer](skills/brutal-paper-reviewer/SKILL.md)** | Adversarial peer-review simulation across attack axes | None | None (optional web search for prior work) |

### 1. Ruthless Paper Auditor (`skills/ruthless-paper-auditor/`)
Audits both a research manuscript and its associated codebase, cross-checking every number, hyperparameter, dataset split, metric, and baseline in the paper against the actual implementation. Includes `references/code_audit_checklist.md`, `references/paper_audit_checklist.md`, and `references/quartile_rubric.md`.

**When to use:** When you have both a paper (or draft) and a codebase/repo and want an exhaustive reproducibility and consistency audit.

### 2. Citation Inquisitor (`skills/citation-inquisitor/`)
Audits every reference, citation, quote, and cited claim in a manuscript or bibliography. Uses `scripts/extract_citations.py` for local citation parsing and requires web search/fetch tools to verify existence, metadata accuracy, retractions, and whether the cited source actually supports the claim. Includes `references/failure-modes.md` and `references/style-quick-rules.md`.

**When to use:** When verifying bibliographies, catching AI-hallucinated references, or checking claim-to-source alignment.

### 3. Figure Auditor (`skills/figure-auditor/`)
Performs a pixel-level and print-size audit of every figure, chart, diagram, and schematic in a PDF or image set. Checks resolution/DPI, label collisions, clipped text, arrows, contrast, grayscale survival, color-blind safety, axes, units, and legends. Includes `scripts/figure_audit.py` and `references/checklists.md`.

**When to use:** Before journal or conference submission to catch visual defects, unreadable labels at column width, or missing error bars/units.

### 4. Brutal Paper Reviewer (`skills/brutal-paper-reviewer/`)
Simulates an adversarial "Reviewer 2" / senior area chair peer review of a manuscript, preprint, or grant proposal. Extracts every claim, attacks along methodology, statistics, baselines, and novelty axes, and outputs a structured review. Includes `references/checklists.md`.

**When to use:** When you want a harsh, structured peer-review simulation on a manuscript (with or without code) to prepare for submission or rebuttal.

### Ruthless Paper Auditor vs. Brutal Paper Reviewer
- **Ruthless Paper Auditor** is a **paper + codebase** reproducibility and consistency audit that traces paper claims directly to source code and concludes with a quartile-fit rubric.
- **Brutal Paper Reviewer** is a **manuscript-focused** peer-review simulation that evaluates argumentation, novelty, experimental design, and statistical rigor without requiring a codebase.

### How the Four Skills Complement One Another
1. Run **Ruthless Paper Auditor** to verify that your code and manuscript match.
2. Run **Citation Inquisitor** to verify every reference and cited claim.
3. Run **Figure Auditor** to catch visual and legibility defects in all figures.
4. Run **Brutal Paper Reviewer** for a final end-to-end peer-review stress test.

---

## Repository Structure

```text
research-audit-toolkit/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── CITATION.cff
├── pyproject.toml
├── skills/
│   ├── ruthless-paper-auditor/
│   ├── citation-inquisitor/
│   ├── figure-auditor/
│   └── brutal-paper-reviewer/
├── docs/
├── examples/
├── scripts/
├── tests/
└── .github/
```

---

## Installation

### Download Release Packages
Pre-built `.zip` packages for each individual skill and the combined toolkit are available on the [Releases](https://github.com/dkshah25/research-audit-toolkit/releases) page:
- `ruthless-paper-auditor.zip`
- `citation-inquisitor.zip`
- `figure-auditor.zip`
- `brutal-paper-reviewer.zip`
- `research-audit-toolkit-skills.zip` (all four skills)

### Claude.ai
1. Download the desired skill `.zip` from [Releases](https://github.com/dkshah25/research-audit-toolkit/releases).
2. Upload the `.zip` archive in Claude.ai under **Settings → Features / Skills**.

### Claude Code
Copy one or all skill directories into your Claude Code skills directory (e.g., `~/.claude/skills/` or `.claude/skills/` in your project):
```bash
git clone https://github.com/dkshah25/research-audit-toolkit.git
cp -r research-audit-toolkit/skills/* ~/.claude/skills/
```

### OpenAI Codex & Other Agent Skills Environments
Copy the desired skill directory (containing `SKILL.md`, `references/`, and `scripts/`) into your agent's configured skills folder. See [docs/compatibility.md](docs/compatibility.md) and [docs/installation.md](docs/installation.md) for platform-specific tool mapping (such as web search/fetch for `citation-inquisitor`).

### Python Requirements
- **Python 3.10+**
- `citation-inquisitor/scripts/extract_citations.py`: Python standard library only.
- `figure-auditor/scripts/figure_audit.py`: Requires `pymupdf`, `pillow`, and `numpy`:
  ```bash
  pip install pymupdf pillow numpy
  ```

---

## Example Usage Prompts

- **Ruthless Paper Auditor:** *"Audit this manuscript (`paper.pdf`) and its repository (`./src`). Check every hyperparameter, dataset split, and metric against the code."*
- **Citation Inquisitor:** *"Run `citation-inquisitor` on `manuscript.tex` and verify that every cited paper exists and supports the claim attached to it."*
- **Figure Auditor:** *"Audit all figures in `paper.pdf` at print column width using `figure-auditor`."*
- **Brutal Paper Reviewer:** *"Review `preprint.pdf` as Reviewer 2. List every unsupported claim, statistical flaw, and missing baseline."*

---

## Compatibility Matrix

| Skill | Format (`SKILL.md`) | Claude Code / Claude.ai | Codex / Other Agents | Notes |
| --- | --- | --- | --- | --- |
| `ruthless-paper-auditor` | Portable | Supported | Supported (with file/shell tools) | Requires local file reading & optional code execution |
| `citation-inquisitor` | Portable | Supported | Partial (needs web search/fetch) | `extract_citations.py` runs locally; verification requires web tools |
| `figure-auditor` | Portable | Supported | Supported (with Python + vision) | Requires `pymupdf`, `pillow`, `numpy` and image viewing |
| `brutal-paper-reviewer` | Portable | Supported | Supported | Optional web search for prior-work checks |

See [docs/compatibility.md](docs/compatibility.md) for the distinction between format, instruction, tool, and tested compatibility.

---

## Security, Privacy, and Limitations

- **No Guarantees:** These skills do not guarantee journal acceptance, Q1/Q2 publication, 100% detection of fabricated references, or scientific correctness.
- **Simulated Peer Review:** `brutal-paper-reviewer` and `ruthless-paper-auditor` provide simulated critiques and rubrics, not editorial decisions.
- **Paywalls & Tool Limits:** `citation-inquisitor` cannot verify full-text claims behind paywalls and marks them `UNVERIFIABLE (paywalled)`.
- **Unpublished Research:** Be mindful of your AI provider's data retention policies before uploading unpublished manuscripts. See [SECURITY.md](SECURITY.md).

---

## Contributing, License, and Citation

- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md).
- **Changelog:** See [CHANGELOG.md](CHANGELOG.md).
- **License:** [MIT License](LICENSE).
- **Citation:** See [CITATION.cff](CITATION.cff).
