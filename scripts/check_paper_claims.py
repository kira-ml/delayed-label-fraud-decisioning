"""Check the flagship paper against the result JSONs.

Run: python scripts/check_paper_claims.py

The paper is a claim surface; this script prevents it from drifting away from
the code and the reports. It checks headline numbers, intervals, verdicts, and
the inflated-headline labeling.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper" / "paper_imrad.md"
G1A = ROOT / "reports" / "v3" / "intermediate" / "g1a_capacity.json"
G1B = ROOT / "reports" / "v3" / "intermediate" / "g1b_delay.json"
G2 = ROOT / "reports" / "v3" / "intermediate" / "g2_temporal.json"
G3 = ROOT / "reports" / "v3" / "intermediate" / "g3_cost_frontier.json"
G1A_NULL = ROOT / "reports" / "v3" / "intermediate" / "g1a_null.json"
G4 = ROOT / "reports" / "v3" / "intermediate" / "g4_selective_labels.json"
CORRECTION = ROOT / "reports" / "v3" / "intermediate" / "correction_audit.json"
ABLATION = ROOT / "reports" / "ablation.json"
FIG1 = ROOT / "paper" / "figures" / "fig_capacity_delay_advantages.png"
FIG2 = ROOT / "paper" / "figures" / "fig_cost_frontier.png"
FIG3 = ROOT / "paper" / "figures" / "fig_tail_decomposition.png"


def pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def ci_95(pair: list[float]) -> str:
    return f"[{pct(pair[0])}, {pct(pair[1])}]"


def main() -> int:
    paper = PAPER.read_text(encoding="utf-8")
    g1a = json.loads(G1A.read_text(encoding="utf-8"))
    g1b = json.loads(G1B.read_text(encoding="utf-8"))
    g2 = json.loads(G2.read_text(encoding="utf-8"))
    g3 = json.loads(G3.read_text(encoding="utf-8"))
    g1a_null = json.loads(G1A_NULL.read_text(encoding="utf-8"))
    g4 = json.loads(G4.read_text(encoding="utf-8"))
    corr = json.loads(CORRECTION.read_text(encoding="utf-8"))
    abi = json.loads(ABLATION.read_text(encoding="utf-8"))

    a = g1a["primary_endpoint"]
    b = g1b["primary_endpoint"]

    checks: list[tuple[str, str, str]] = [
        (
            "fair-baseline advantage",
            pct(abi["advantage_vs_fair_two"]),
            "22.29%",
        ),
        (
            "fair-baseline CI",
            ci_95(abi["advantage_vs_fair_two_ci_95"]),
            "[19.71%, 24.95%]",
        ),
        ("G1a advantage", pct(a["comparator_a_advantage"]), "16.55%"),
        ("G1a CI", ci_95(a["comparator_a_ci_95"]), "[14.09%, 19.10%]"),
        ("G1b advantage", pct(b["comparator_a_advantage"]), "17.67%"),
        ("G1b CI", ci_95(b["comparator_a_ci_95"]), "[15.10%, 20.14%]"),
        ("G3 worst regret", pct(g3["part_a"]["regret_policy_max"]), "22.51%"),
        (
            "G3 Part A win rate",
            f"{pct(g3['part_a']['win_rate'])} ({g3['part_a']['wins']}/{g3['part_a']['n_cells']})",
            "100.00% (125/125)",
        ),
        (
            "G3 Part B win rate",
            f"{pct(g3['part_b']['win_rate'])} ({g3['part_b']['wins']}/{g3['part_b']['n_cells']})",
            "100.00% (27/27)",
        ),
        (
            "G2 widest block CI",
            ci_95(g2["widest"]["ci_95"]),
            "[14.13%, 19.03%]",
        ),
        ("G2 minimum permutation p", f"{g2['min_permutation_p']:.4f}", "0.1908"),
        ("G1a policy cost", f"{a['policy_cost']:.6f}", "0.009923"),
        ("G1a comparator A cost", f"{a['comparator_a_cost']:.6f}", "0.011891"),
        ("G1a comparator B cost", f"{a['comparator_b_cost']:.6f}", "0.012949"),
        ("G1b policy cost", f"{b['policy_cost']:.6f}", "0.009367"),
        ("G1b comparator A cost", f"{b['comparator_a_cost']:.6f}", "0.011377"),
        ("G1b comparator B cost", f"{b['comparator_b_cost']:.6f}", "0.012671"),
        (
            "unconstrained policy cost",
            f"{abi['baselines']['Deployed policy (amount-conditioned, 3 actions)']:.6f}",
            "0.007491",
        ),
        (
            "fair two-threshold cost",
            f"{abi['baselines']['Cost-optimal two-threshold (val-tuned)']:.6f}",
            "0.009640",
        ),
        (
            "G1a null mean",
            f"{100 * g1a_null['null_mean']:.2f}%",
            "4.35%",
        ),
        (
            "G1a null 95% interval",
            f"[{100 * g1a_null['null_q025']:.2f}%, {100 * g1a_null['null_q975']:.2f}%]",
            "[3.32%, 5.50%]",
        ),
        (
            "G1a null maximum",
            f"{100 * g1a_null['null_max']:.2f}%",
            "6.84%",
        ),
        (
            "G1a null p-value",
            f"{g1a_null['p_value']:.3f}",
            "0.002",
        ),
        (
            "G4 worst corrected relative bias",
            f"{100 * max(max(abs(s['summary']['ipw']['relative_bias']), abs(s['summary']['aipw']['relative_bias'])) for s in g4['scenarios'].values()):.2f}%",
            "1.15%",
        ),
        (
            "G4 max naive bias",
            f"{100 * max(s['summary']['naive']['bias'] for s in g4['scenarios'].values()):.2f}pp",
            "6.58pp",
        ),
        (
            "G4 min naive bias",
            f"{100 * min(s['summary']['naive']['bias'] for s in g4['scenarios'].values()):.2f}pp",
            "1.96pp",
        ),
        (
            "G4 action-mixed naive",
            f"{100 * g4['scenarios']['S1_action_mixed']['summary']['naive']['mean']:.2f}%",
            "21.22%",
        ),
        (
            "G4 compound naive",
            f"{100 * g4['scenarios']['S4_compound']['summary']['naive']['mean']:.2f}%",
            "23.13%",
        ),
    ]

    failures: list[str] = []
    for label, expected, needle in checks:
        present = needle in paper
        matches = expected == needle
        status = "PASS" if (present and matches) else "FAIL"
        print(f"{status}  {label}: paper={needle!r} json={expected!r}")
        if not (present and matches):
            failures.append(label)

    # Corrected absolute-tail labels (pre-registered definition).
    for key, label, expected in (
        ("unconstrained", "unconstrained absolute tail share of net", "103.0%"),
        ("g1a", "G1a absolute tail share of net", "107.2%"),
        ("g1b", "G1b absolute tail share of net", "127.8%"),
    ):
        value = corr[key]["tails"]["absolute"]["0.010"]["share_of_net_difference"]
        formatted = f"{100.0 * value:.1f}%"
        status = "PASS" if expected in paper and formatted == expected else "FAIL"
        print(f"{status}  {label}: paper={expected!r} json={formatted!r}")
        if status == "FAIL":
            failures.append(label)

    # The correction verdict and the three material disclosures must be in the paper.
    for label, needle in (
        ("correction verdict", "not reliable under the conjunctive R1–R7 rule"),
        ("A1 post-design-check disclosure", "post-design-check exploratory"),
        ("delay non-identification", "two-month delay is not identified"),
        ("A2 post-hoc disclosure", "A2 is therefore **post-hoc**"),
    ):
        status = "PASS" if needle in paper else "FAIL"
        print(f"{status}  {label}: paper={needle!r}")
        if status == "FAIL":
            failures.append(label)

    # The inflated headline must not appear as a primary claim.
    if "57.91%" not in paper:
        failures.append("57.91% missing")
        print("FAIL  57.91% missing from paper")
    else:
        bad_paragraphs = [
            p
            for p in paper.split("\n\n")
            if "57.91%" in p
            and not any(x in p for x in ("inflated", "0.5", "cut-off", "original"))
        ]
        status = "PASS" if not bad_paragraphs else "FAIL"
        print(f"{status}  57.91% is labeled as inflated / 0.5 comparison")
        if bad_paragraphs:
            failures.append("57.91% unlabeled")

    for path, label in (
        (FIG1, "capacity/delay figure"),
        (FIG2, "cost-frontier figure"),
        (FIG3, "tail-decomposition figure"),
    ):
        status = "PASS" if path.exists() else "FAIL"
        print(f"{status}  {label}: {path.relative_to(ROOT)}")
        if not path.exists():
            failures.append(label)

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s): {', '.join(failures)}")
        return 1
    print(f"PASSED: {len(checks) + 11} paper-claim checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
