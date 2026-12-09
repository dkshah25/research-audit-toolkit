# Troubleshooting

## `figure_audit.py` fails with `ModuleNotFoundError`
`figure-auditor/scripts/figure_audit.py` requires `pymupdf`, `pillow`, and `numpy`. Install them with:
```bash
pip install pymupdf pillow numpy
```

## `citation-inquisitor` marks citations as `UNVERIFIED`
- Ensure your agent environment has web search and web fetch tools enabled.
- Paywalled articles cannot be verified at the claim level; `citation-inquisitor` will mark them `UNVERIFIABLE (paywalled)` by design.

## `extract_citations.py` misses custom citation formats
`extract_citations.py` is a heuristic local parser for common LaTeX, Markdown, and plain-text citation patterns. Review its JSON output and supplement with manual inspection when using non-standard bibliography styles.
