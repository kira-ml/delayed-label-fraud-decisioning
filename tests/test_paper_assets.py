"""Paper assets and claim-check tests.

These tests make the paper part of the verification surface: the claims checker
must pass, the figures must exist, and the HTML must contain tables and figures.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_paper_claims_check_passes():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_paper_claims.py")],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_paper_assets_exist():
    assert (ROOT / "paper" / "paper_imrad.md").exists()
    assert (ROOT / "paper" / "paper.html").exists()
    assert (ROOT / "paper" / "paper.typ").exists()
    assert (ROOT / "paper" / "paper.pdf").exists()
    assert (ROOT / "paper" / "figures" / "fig_capacity_delay_advantages.png").exists()
    assert (ROOT / "paper" / "figures" / "fig_cost_frontier.png").exists()


def test_paper_pdf_is_typeset():
    pdf = ROOT / "paper" / "paper.pdf"
    assert pdf.stat().st_size > 100_000
    assert pdf.read_bytes()[:4] == b"%PDF"
    source = (ROOT / "paper" / "paper.typ").read_text(encoding="utf-8")
    assert "Times New Roman" in source
    assert 'paper: "us-letter"' in source
    assert "columns: 2" in source
    assert "Auditing Cost-Sensitive Account-Opening Fraud Decisions" in source


def test_paper_html_contains_tables_and_figures():
    html = (ROOT / "paper" / "paper.html").read_text(encoding="utf-8")
    assert "<table>" in html
    assert "fig_capacity_delay_advantages.png" in html
    assert "fig_cost_frontier.png" in html


def test_g1a_null_is_extreme():
    null = json.loads(
        (ROOT / "reports" / "v3" / "intermediate" / "g1a_null.json").read_text(
            encoding="utf-8"
        )
    )
    assert null["observed_advantage"] > null["null_max"]
    assert null["null_mean"] < null["observed_advantage"]
    assert null["p_value"] < 0.01
