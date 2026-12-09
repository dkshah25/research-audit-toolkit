# Sample Workflows

## 1. Full Pre-Submission Audit

1. **Code & Paper Consistency (`ruthless-paper-auditor`):**
   > "Audit `manuscript.pdf` and the codebase in `./src` using `ruthless-paper-auditor`. Check every hyperparameter, dataset split, and reported metric."
2. **Citation Verification (`citation-inquisitor`):**
   > "Run `citation-inquisitor` on `manuscript.tex`. Extract all citations and verify every DOI, metadata field, and claim-to-source alignment."
3. **Figure Inspection (`figure-auditor`):**
   > "Audit all figures in `manuscript.pdf` using `figure-auditor` at print column width."
4. **Peer-Review Simulation (`brutal-paper-reviewer`):**
   > "Review `manuscript.pdf` as Reviewer 2 using `brutal-paper-reviewer`. Focus on unsupported claims, missing baselines, and statistical validity."

## 2. Running Local Scripts Directly

```bash
# Extract citations from a LaTeX or Markdown manuscript
python skills/citation-inquisitor/scripts/extract_citations.py manuscript.tex

# Run automated figure audit on a PDF or image files
python skills/figure-auditor/scripts/figure_audit.py manuscript.pdf --out audit_out
```
