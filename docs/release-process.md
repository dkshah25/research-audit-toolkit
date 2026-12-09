# Release Process

## Automated Releases (GitHub Actions)

Releases are automated via `.github/workflows/release.yml` when a version tag matching `v*.*.*` is pushed:

1. Run `python scripts/validate_skills.py`
2. Run `pytest`
3. Run `python scripts/build_packages.py` to generate:
   - `dist/ruthless-paper-auditor.zip`
   - `dist/citation-inquisitor.zip`
   - `dist/figure-auditor.zip`
   - `dist/brutal-paper-reviewer.zip`
   - `dist/research-audit-toolkit-skills.zip`
4. Create a GitHub Release and attach all five `.zip` archives.

## Local Verification

Before tagging a release:
```bash
python scripts/validate_skills.py
python scripts/check_links.py
pytest
python scripts/build_packages.py
```
