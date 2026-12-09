"""Tests for bundled Python scripts syntax, CLI help, and behavior."""

import ast
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXTRACT_CITATIONS = ROOT / "skills" / "citation-inquisitor" / "scripts" / "extract_citations.py"
FIGURE_AUDIT = ROOT / "skills" / "figure-auditor" / "scripts" / "figure_audit.py"


def test_python_scripts_syntax():
    for script in (EXTRACT_CITATIONS, FIGURE_AUDIT):
        ast.parse(script.read_text(encoding="utf-8"), filename=str(script))


def test_extract_citations_cli_help():
    res = subprocess.run(
        [sys.executable, str(EXTRACT_CITATIONS), "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0


def test_extract_citations_on_temp_fixture(tmp_path):
    sample = tmp_path / "sample.tex"
    sample.write_text(
        "Prior work \\cite{smith2020} showed this.\n\n"
        "\\begin{thebibliography}{1}\n"
        "\\bibitem{smith2020} J. Smith. Sample Paper. 2020.\n"
        "\\end{thebibliography}\n",
        encoding="utf-8",
    )
    res = subprocess.run(
        [sys.executable, str(EXTRACT_CITATIONS), str(sample)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0
    assert '"reference_entries"' in res.stdout


def test_extract_citations_missing_file(tmp_path):
    missing = tmp_path / "does_not_exist.tex"
    res = subprocess.run(
        [sys.executable, str(EXTRACT_CITATIONS), str(missing)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode != 0
