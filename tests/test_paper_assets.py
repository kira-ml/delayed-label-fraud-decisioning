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
    assert (ROOT / "paper" / "figures" / "fig_tail_decomposition.png").exists()
    assert (ROOT / "reports" / "v3" / "correction_audit.md").exists()


def test_paper_pdf_is_typeset():
    pdf = ROOT / "paper" / "paper.pdf"
    assert pdf.stat().st_size > 100_000
    assert pdf.read_bytes()[:4] == b"%PDF"
    source = (ROOT / "paper" / "paper.typ").read_text(encoding="utf-8")
    assert "Times New Roman" in source
    assert 'paper: "us-letter"' in source
    assert "columns: 2" in source
    assert "When Robustness Is Not Reliability" in source


def test_boundary_result_is_consistent():
    text = (ROOT / "docs" / "boundary_result.md").read_text(encoding="utf-8")
    assert "not reliable under the conjunctive" in text
    assert "R1–R7" in text
    for needle in ("103.0%", "107.2%", "127.8%", "11.27%", "delay not identified"):
        assert needle in text


def test_paper_table_numbers_are_unique():
    paper = (ROOT / "paper" / "paper_imrad.md").read_text(encoding="utf-8")
    assert paper.count("**Table 14.") == 1
    assert paper.count("**Table 15.") == 1


def test_paper_html_contains_tables_and_figures():
    html = (ROOT / "paper" / "paper.html").read_text(encoding="utf-8")
    assert "<table>" in html
    assert "fig_capacity_delay_advantages.png" in html
    assert "fig_cost_frontier.png" in html
    assert "fig_tail_decomposition.png" in html


def test_g1a_null_is_extreme():
    null = json.loads(
        (ROOT / "reports" / "v3" / "intermediate" / "g1a_null.json").read_text(
            encoding="utf-8"
        )
    )
    assert null["observed_advantage"] > null["null_max"]
    assert null["null_mean"] < null["observed_advantage"]
    assert null["p_value"] < 0.01


def test_correction_audit_records_the_reversal():
    corr = json.loads(
        (ROOT / "reports" / "v3" / "intermediate" / "correction_audit.json").read_text(
            encoding="utf-8"
        )
    )
    assert corr["verdict"] == "not_reliable_under_R1_R7"
    for key in ("unconstrained", "g1a", "g1b"):
        tail = corr[key]["tails"]["absolute"]["0.010"]
        assert tail["share_of_net_difference"] > 1.0
        assert tail["out_of_tail_net_per_row"] < 0.0
    assert corr["original_comparator"]["verdict"] == "killed"
    assert corr["g1b"]["delay_identification"]["identified"] is False
