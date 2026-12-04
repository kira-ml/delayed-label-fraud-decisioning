"""G3 — Cost-misspecification frontier.

Pre-registration:
    docs/specialization/G3_cost_frontier_preregistration.md

Part A (primary): rescore the frozen G1a policy and fair-baseline actions
under a 5x5x5 joint cost grid, against the per-row oracle.

Part B (secondary): re-optimize both rules under a 3x3x3 grid, including
re-tuning the capacity-aware baseline on validation for each cost vector.

Run:
    python -m src.v3.g3_cost_frontier --checks
    python -m src.v3.g3_cost_frontier --run
"""

from __future__ import annotations

import argparse
import json
import subprocess
from datetime import datetime, timezone
from itertools import product

import numpy as np
import pandas as pd

from src.common import DATA_PROCESSED, REPORTS, load_costs
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import actions_two_threshold, score_validation
from src.policy.decide import choose_actions
from src.policy.decide_capacity import apply_capacity_to_actions
from src.v3.g1_capacity import (
    apply_baseline_capacity,
    capacity_aware_two_threshold,
    ceil_capacity,
)

TEST_PATH = DATA_PROCESSED / "scored_test.parquet"
G1A_JSON = REPORTS / "v3" / "intermediate" / "g1a_capacity.json"
OUT_JSON = REPORTS / "v3" / "intermediate" / "g3_cost_frontier.json"
REPORT_PATH = REPORTS / "v3" / "g3_cost_frontier.md"

PRIMARY_FRACTION = 0.02
FP_GRID_A = (0.05, 0.075, 0.1, 0.15, 0.2)
RC_GRID_A = (0.01, 0.015, 0.02, 0.03, 0.04)
RFL_GRID_A = (0.15, 0.225, 0.3, 0.45, 0.6)

FP_GRID_B = (0.05, 0.1, 0.2)
RC_GRID_B = (0.01, 0.02, 0.04)
RFL_GRID_B = (0.15, 0.3, 0.6)

CENTER = (0.1, 0.02, 0.3)
WIN_ROBUST = 0.80
WIN_FRAGILE = 0.50
REGRET_ROBUST = 0.05


def costs_with(costs: dict, fp: float, rc: float, rfl: float) -> dict:
    out = dict(costs)
    out["false_positive_cost"] = float(fp)
    out["review_cost"] = float(rc)
    out["residual_fraud_loss"] = float(rfl)
    return out


def _mean_cost(actions, y, costs, amounts) -> float:
    return float(realized_cost(actions, y, costs, amounts=amounts).mean())


def _relative_advantage(policy_cost: float, baseline_cost: float) -> float:
    return float((baseline_cost - policy_cost) / baseline_cost)


def _cell_metrics(
    p: np.ndarray,
    y: np.ndarray,
    amounts: np.ndarray,
    policy_actions: np.ndarray,
    baseline_actions: np.ndarray,
    costs: dict,
    K: int,
) -> dict:
    c_policy = _mean_cost(policy_actions, y, costs, amounts)
    c_baseline = _mean_cost(baseline_actions, y, costs, amounts)
    oracle_actions, _, (oc_app, oc_rev, oc_blk) = choose_actions(p, costs, amounts)
    oracle_capped = apply_capacity_to_actions(oracle_actions, oc_app, oc_rev, oc_blk, K)
    c_oracle = _mean_cost(oracle_capped, y, costs, amounts)
    regret_policy = c_policy - c_oracle
    regret_baseline = c_baseline - c_oracle
    return {
        "policy_cost": c_policy,
        "baseline_cost": c_baseline,
        "oracle_cost": c_oracle,
        "regret_policy": float(regret_policy),
        "regret_baseline": float(regret_baseline),
        "relative_regret_policy": float(
            regret_policy / c_oracle if c_oracle > 0 else 0.0
        ),
        "relative_advantage": _relative_advantage(c_policy, c_baseline),
        "win": bool(c_policy < c_baseline),
        "tie": bool(np.isclose(c_policy, c_baseline, atol=1e-12, rtol=0.0)),
    }


def load_inputs(costs: dict) -> dict:
    g1a = json.loads(G1A_JSON.read_text(encoding="utf-8"))
    primary = next(
        r for r in g1a["results"] if abs(float(r["K_frac"]) - PRIMARY_FRACTION) < 1e-12
    )
    K = int(primary["K"])
    t_lo = float(primary["comparator_a"]["t_lo"])
    t_hi = float(primary["comparator_a"]["t_hi"])

    df = pd.read_parquet(TEST_PATH)
    required = {
        "fraud_bool",
        "amount_proxy",
        "month",
        "p_fraud",
    }
    missing = required - set(df.columns)
    if missing:
        raise RuntimeError(f"scored_test.parquet missing columns: {missing}")

    p = df["p_fraud"].to_numpy()
    y = df["fraud_bool"].to_numpy()
    amounts = df["amount_proxy"].to_numpy()

    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    baseline_actions = actions_two_threshold(p, t_lo, t_hi)
    baseline_capped = apply_baseline_capacity(baseline_actions, p, K)

    center_metrics = _cell_metrics(
        p, y, amounts, policy_capped, baseline_capped, costs, K
    )

    print("[g3] scoring validation window ...")
    val = score_validation()
    p_val = val["p_fraud"].to_numpy()
    y_val = val["fraud_bool"].to_numpy()
    a_val = val["amount_proxy"].to_numpy()

    return {
        "g1a": g1a,
        "primary": primary,
        "K": K,
        "K_val": ceil_capacity(PRIMARY_FRACTION, len(val)),
        "p": p,
        "y": y,
        "amounts": amounts,
        "policy_actions": policy_capped,
        "baseline_actions": baseline_capped,
        "p_val": p_val,
        "y_val": y_val,
        "a_val": a_val,
        "center_metrics": center_metrics,
        "g1a_advantage": float(g1a["primary_endpoint"]["comparator_a_advantage"]),
    }


def part_a(inputs: dict, costs: dict) -> dict:
    cells = []
    for fp, rc, rfl in product(FP_GRID_A, RC_GRID_A, RFL_GRID_A):
        cc = costs_with(costs, fp, rc, rfl)
        metrics = _cell_metrics(
            inputs["p"],
            inputs["y"],
            inputs["amounts"],
            inputs["policy_actions"],
            inputs["baseline_actions"],
            cc,
            inputs["K"],
        )
        cells.append(
            {
                "false_positive_cost": float(fp),
                "review_cost": float(rc),
                "residual_fraud_loss": float(rfl),
                **metrics,
            }
        )

    n = len(cells)
    wins = sum(1 for c in cells if c["win"])
    ties = sum(1 for c in cells if c["tie"])
    regrets = np.array([c["relative_regret_policy"] for c in cells])
    regrets_abs = np.array([c["regret_policy"] for c in cells])
    baseline_regrets_abs = np.array([c["regret_baseline"] for c in cells])
    advantages = np.array([c["relative_advantage"] for c in cells])
    worst = max(cells, key=lambda c: c["relative_regret_policy"])
    center = next(
        c
        for c in cells
        if abs(c["false_positive_cost"] - CENTER[0]) < 1e-12
        and abs(c["review_cost"] - CENTER[1]) < 1e-12
        and abs(c["residual_fraud_loss"] - CENTER[2]) < 1e-12
    )

    return {
        "cells": cells,
        "n_cells": n,
        "wins": wins,
        "ties": ties,
        "win_rate": wins / n,
        "regret_policy_mean": float(regrets.mean()),
        "regret_policy_median": float(np.median(regrets)),
        "regret_policy_max": float(regrets.max()),
        "regret_policy_mean_abs": float(regrets_abs.mean()),
        "regret_policy_max_abs": float(regrets_abs.max()),
        "regret_baseline_mean_abs": float(baseline_regrets_abs.mean()),
        "regret_baseline_max_abs": float(baseline_regrets_abs.max()),
        "advantage_mean": float(advantages.mean()),
        "advantage_min": float(advantages.min()),
        "advantage_max": float(advantages.max()),
        "worst_cell": worst,
        "center": center,
        "marginals": {
            "false_positive_cost": _marginal(cells, "false_positive_cost"),
            "review_cost": _marginal(cells, "review_cost"),
            "residual_fraud_loss": _marginal(cells, "residual_fraud_loss"),
        },
    }


def part_b(inputs: dict, costs: dict) -> dict:
    cells = []
    for fp, rc, rfl in product(FP_GRID_B, RC_GRID_B, RFL_GRID_B):
        cc = costs_with(costs, fp, rc, rfl)
        policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(
            inputs["p"], cc, inputs["amounts"]
        )
        policy_capped = apply_capacity_to_actions(
            policy_actions, c_app, c_rev, c_blk, inputs["K"]
        )
        tuned = capacity_aware_two_threshold(
            inputs["p_val"],
            inputs["y_val"],
            cc,
            inputs["a_val"],
            inputs["K_val"],
            n_grid=100,
            verbose=False,
        )
        baseline_actions = actions_two_threshold(
            inputs["p"], tuned["t_lo"], tuned["t_hi"]
        )
        baseline_capped = apply_baseline_capacity(
            baseline_actions, inputs["p"], inputs["K"]
        )
        metrics = _cell_metrics(
            inputs["p"],
            inputs["y"],
            inputs["amounts"],
            policy_capped,
            baseline_capped,
            cc,
            inputs["K"],
        )
        metrics["review_count"] = int((policy_capped == "review").sum())
        metrics["block_count"] = int((policy_capped == "block").sum())
        metrics["baseline_t_lo"] = float(tuned["t_lo"])
        metrics["baseline_t_hi"] = float(tuned["t_hi"])
        cells.append(
            {
                "false_positive_cost": float(fp),
                "review_cost": float(rc),
                "residual_fraud_loss": float(rfl),
                **metrics,
            }
        )

    n = len(cells)
    wins = sum(1 for c in cells if c["win"])
    ties = sum(1 for c in cells if c["tie"])
    regrets = np.array([c["relative_regret_policy"] for c in cells])
    regrets_abs = np.array([c["regret_policy"] for c in cells])
    baseline_regrets_abs = np.array([c["regret_baseline"] for c in cells])
    advantages = np.array([c["relative_advantage"] for c in cells])
    worst = max(cells, key=lambda c: c["relative_regret_policy"])
    center = next(
        c
        for c in cells
        if abs(c["false_positive_cost"] - CENTER[0]) < 1e-12
        and abs(c["review_cost"] - CENTER[1]) < 1e-12
        and abs(c["residual_fraud_loss"] - CENTER[2]) < 1e-12
    )

    review_by_rc = _mean_by(cells, "review_cost", "review_count")
    block_by_fp = _mean_by(cells, "false_positive_cost", "block_count")
    review_by_rfl = _mean_by(cells, "residual_fraud_loss", "review_count")

    sanity = {
        "center_matches_g1a": (
            abs(center["relative_advantage"] - inputs["g1a_advantage"]) <= 0.0005
        ),
        "review_falls_as_review_cost_rises": (
            review_by_rc[float(RC_GRID_B[0])] > review_by_rc[float(RC_GRID_B[-1])]
        ),
        "block_falls_as_fp_cost_rises": (
            block_by_fp[float(FP_GRID_B[0])] > block_by_fp[float(FP_GRID_B[-1])]
        ),
        "review_falls_as_residual_rises": (
            review_by_rfl[float(RFL_GRID_B[0])] > review_by_rfl[float(RFL_GRID_B[-1])]
        ),
    }
    sanity["all_passed"] = all(sanity.values())

    return {
        "cells": cells,
        "n_cells": n,
        "wins": wins,
        "ties": ties,
        "win_rate": wins / n,
        "regret_policy_mean": float(regrets.mean()),
        "regret_policy_median": float(np.median(regrets)),
        "regret_policy_max": float(regrets.max()),
        "regret_policy_mean_abs": float(regrets_abs.mean()),
        "regret_policy_max_abs": float(regrets_abs.max()),
        "regret_baseline_mean_abs": float(baseline_regrets_abs.mean()),
        "regret_baseline_max_abs": float(baseline_regrets_abs.max()),
        "advantage_mean": float(advantages.mean()),
        "advantage_min": float(advantages.min()),
        "advantage_max": float(advantages.max()),
        "worst_cell": worst,
        "center": center,
        "review_by_review_cost": review_by_rc,
        "block_by_fp_cost": block_by_fp,
        "review_by_residual": review_by_rfl,
        "sanity": sanity,
        "marginals": {
            "false_positive_cost": _marginal(cells, "false_positive_cost"),
            "review_cost": _marginal(cells, "review_cost"),
            "residual_fraud_loss": _marginal(cells, "residual_fraud_loss"),
        },
    }


def _marginal(cells: list[dict], key: str) -> list[dict]:
    values = sorted({c[key] for c in cells})
    out = []
    for v in values:
        subset = [c for c in cells if abs(c[key] - v) < 1e-12]
        wins = sum(1 for c in subset if c["win"])
        out.append(
            {
                "value": float(v),
                "n": len(subset),
                "wins": wins,
                "win_rate": wins / len(subset),
                "mean_relative_regret": float(
                    np.mean([c["relative_regret_policy"] for c in subset])
                ),
            }
        )
    return out


def _mean_by(cells: list[dict], key: str, metric: str) -> dict:
    values = sorted({c[key] for c in cells})
    return {
        float(v): float(np.mean([c[metric] for c in cells if abs(c[key] - v) < 1e-12]))
        for v in values
    }


def run_g3(inputs: dict, costs: dict) -> dict:
    print("[g3] Part A: fixed-rule 5x5x5 grid ...")
    a = part_a(inputs, costs)
    print(
        f"[g3] Part A win rate {a['win_rate']:.2%}; "
        f"worst relative regret {a['regret_policy_max']:.2%}"
    )
    print("[g3] Part B: re-optimized 3x3x3 grid ...")
    b = part_b(inputs, costs)
    print(
        f"[g3] Part B win rate {b['win_rate']:.2%}; sanity={b['sanity']['all_passed']}"
    )

    if not b["sanity"]["all_passed"]:
        raise SystemExit("[g3] Part B sanity check failed. The grid was not reported.")

    a_rate = a["win_rate"]
    b_rate = b["win_rate"]
    worst = a["regret_policy_max"]
    if a_rate >= WIN_ROBUST and worst <= REGRET_ROBUST and b_rate >= WIN_ROBUST:
        verdict = "robust"
        reason = (
            "The policy wins at least 80% of the fixed-rule grid, its "
            "worst-case relative regret is at most 5%, and it also wins at "
            "least 80% of the re-optimized grid."
        )
    elif a_rate < WIN_FRAGILE or (b_rate < WIN_FRAGILE and a_rate >= WIN_FRAGILE):
        verdict = "fragile"
        reason = (
            "The policy wins fewer than half of the fixed-rule cells, or the "
            "re-optimized rules reverse the ranking. The recommendation is a "
            "narrow-corner result."
        )
    else:
        verdict = "conditional"
        if a_rate >= WIN_ROBUST and worst > REGRET_ROBUST:
            reason = (
                f"The fixed policy beats the baseline in {_fmt_pct(a_rate)} "
                f"of the grid, but its worst capacity-matched relative regret "
                f"is {_fmt_pct(worst)}, above the 5% robust threshold. It is "
                "a cost-sensitive fixed deployment; when both rules are "
                f"re-optimized, the policy wins {_fmt_pct(b_rate)} of the "
                "cells."
            )
        else:
            reason = (
                f"The policy wins {_fmt_pct(a_rate)} of the fixed-rule cells "
                "but does not meet the robust win-rate and regret thresholds. "
                "The recommendation depends on the cost region."
            )

    return {
        "experiment": "G3",
        "status": "executed",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "preregistration": ("docs/specialization/G3_cost_frontier_preregistration.md"),
        "test_rows": len(inputs["p"]),
        "validation_rows": len(inputs["p_val"]),
        "K": int(inputs["K"]),
        "K_val": int(inputs["K_val"]),
        "center": {
            "false_positive_cost": CENTER[0],
            "review_cost": CENTER[1],
            "residual_fraud_loss": CENTER[2],
        },
        "g1a_advantage": float(inputs["g1a_advantage"]),
        "center_metrics": inputs["center_metrics"],
        "part_a": a,
        "part_b": b,
        "verdict": verdict,
        "verdict_reason": reason,
    }


def _fmt_pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def _margin_table(lines: list[str], title: str, rows: list[dict]) -> None:
    lines.append(f"**{title}**")
    lines.append("")
    lines.append("| Value | Cells | Wins | Win rate | Mean relative regret |")
    lines.append("|---:|---:|---:|---:|---:|")
    for r in rows:
        lines.append(
            f"| {r['value']:.4f} | {r['n']} | {r['wins']} | "
            f"{_fmt_pct(r['win_rate'])} | "
            f"{_fmt_pct(r['mean_relative_regret'])} |"
        )
    lines.append("")


def write_report(result: dict) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    a = result["part_a"]
    b = result["part_b"]
    verdict = result["verdict"]

    lines: list[str] = []
    lines.append("# G3 — Cost-Misspecification Frontier")
    lines.append("")
    lines.append(
        "> **Status:** Executed pre-registered exploratory cost-sensitivity analysis"
    )
    lines.append("> **Date:** 2026-12-05")
    lines.append(
        "> **Pre-registration:** "
        "[`docs/specialization/G3_cost_frontier_preregistration.md`]"
        "(../../docs/specialization/G3_cost_frontier_preregistration.md)"
    )
    lines.append(
        "> **Scope:** G1a test window; fixed rules (Part A) and re-optimized "
        "rules (Part B). G1b/G2 are not re-tested."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Verdict")
    lines.append("")
    lines.append(f"**{verdict.upper()}.** {result['verdict_reason']}")
    lines.append("")
    lines.append("| Summary | Part A (fixed) | Part B (re-optimized) |")
    lines.append("|---|---:|---:|")
    lines.append(
        f"| Win rate | {_fmt_pct(a['win_rate'])} "
        f"({a['wins']}/{a['n_cells']}) | "
        f"{_fmt_pct(b['win_rate'])} ({b['wins']}/{b['n_cells']}) |"
    )
    lines.append(
        f"| Mean relative regret vs oracle | "
        f"{_fmt_pct(a['regret_policy_mean'])} | "
        f"{_fmt_pct(b['regret_policy_mean'])} |"
    )
    lines.append(
        f"| Worst relative regret vs oracle | "
        f"{_fmt_pct(a['regret_policy_max'])} | "
        f"{_fmt_pct(b['regret_policy_max'])} |"
    )
    lines.append(
        f"| Mean absolute regret vs oracle | "
        f"{a['regret_policy_mean_abs']:.6f} | "
        f"{b['regret_policy_mean_abs']:.6f} |"
    )
    lines.append(
        f"| Worst absolute regret vs oracle | "
        f"{a['regret_policy_max_abs']:.6f} | "
        f"{b['regret_policy_max_abs']:.6f} |"
    )
    lines.append(
        f"| Mean advantage vs baseline | "
        f"{_fmt_pct(a['advantage_mean'])} | "
        f"{_fmt_pct(b['advantage_mean'])} |"
    )
    lines.append("")
    lines.append(
        "The win rate is a descriptive robustness summary over an uncertainty "
        "set, not a posterior probability."
    )
    lines.append("")
    lines.append(
        "Part B re-optimizes the policy under each cell's costs; it **is** the "
        "capacity-matched oracle by construction, so its regret is zero. The "
        "meaningful Part B result is the 100% win rate against the re-tuned "
        "baseline."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Center reproduction")
    lines.append("")
    center = result["center_metrics"]
    lines.append("| Metric | Value |")
    lines.append("|---|---:|")
    lines.append(f"| G1a published advantage | {_fmt_pct(result['g1a_advantage'])} |")
    lines.append(
        f"| Part A center advantage | {_fmt_pct(center['relative_advantage'])} |"
    )
    lines.append(
        f"| Part B center advantage | {_fmt_pct(b['center']['relative_advantage'])} |"
    )
    lines.append(f"| Part A center policy cost | {center['policy_cost']:.6f} |")
    lines.append(f"| Part A center baseline cost | {center['baseline_cost']:.6f} |")
    lines.append(f"| Part A center oracle cost | {center['oracle_cost']:.6f} |")
    lines.append(
        f"| Part A center capacity-matched regret | {center['regret_policy']:.6f} |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Design amendment A2")
    lines.append("")
    lines.append(
        "The first G3 design check used an **unconstrained** oracle. Its worst "
        "relative regret was **110.56%**, dominated by the 2% capacity gap: at "
        "the center, the policy cost 0.009923 versus an unconstrained oracle "
        "0.007491, a 32.46% gap before any cost misspecification. Amendment "
        "A2 uses the **capacity-matched** oracle: the argmin rule under the "
        "cell's costs with the same `K = 4,550` savings capacity rule. The "
        "first run is preserved as a discarded design check and is **not** a "
        "result. The win rate (100%) is unchanged by the amendment."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Part A — fixed-rule grid")
    lines.append("")
    lines.append(
        f"Win rate: **{_fmt_pct(a['win_rate'])}** "
        f"({a['wins']}/{a['n_cells']}); ties: {a['ties']}."
    )
    lines.append("")
    _margin_table(
        lines,
        "Marginal win rate by false-positive cost",
        a["marginals"]["false_positive_cost"],
    )
    _margin_table(
        lines,
        "Marginal win rate by review cost",
        a["marginals"]["review_cost"],
    )
    _margin_table(
        lines,
        "Marginal win rate by residual fraud loss",
        a["marginals"]["residual_fraud_loss"],
    )
    lines.append("---")
    lines.append("")
    lines.append("## Part B — re-optimized grid")
    lines.append("")
    lines.append(
        f"Win rate: **{_fmt_pct(b['win_rate'])}** "
        f"({b['wins']}/{b['n_cells']}); ties: {b['ties']}."
    )
    lines.append("")
    _margin_table(
        lines,
        "Marginal win rate by false-positive cost",
        b["marginals"]["false_positive_cost"],
    )
    _margin_table(
        lines,
        "Marginal win rate by review cost",
        b["marginals"]["review_cost"],
    )
    _margin_table(
        lines,
        "Marginal win rate by residual fraud loss",
        b["marginals"]["residual_fraud_loss"],
    )
    lines.append("### Sanity checks")
    lines.append("")
    for name, passed in b["sanity"].items():
        if name == "all_passed":
            continue
        lines.append(f"- {'PASS' if passed else 'FAIL'}: `{name}`")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Worst cells by policy regret")
    lines.append("")
    lines.append(
        "| FP cost | Review cost | Residual | Policy | Baseline | Oracle | "
        "Absolute regret | Relative regret | Advantage |"
    )
    lines.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    worst = sorted(a["cells"], key=lambda c: c["relative_regret_policy"], reverse=True)[
        :10
    ]
    for c in worst:
        lines.append(
            f"| {c['false_positive_cost']:.4f} | {c['review_cost']:.4f} | "
            f"{c['residual_fraud_loss']:.4f} | {c['policy_cost']:.6f} | "
            f"{c['baseline_cost']:.6f} | {c['oracle_cost']:.6f} | "
            f"{c['regret_policy']:.6f} | "
            f"{_fmt_pct(c['relative_regret_policy'])} | "
            f"{_fmt_pct(c['relative_advantage'])} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    if verdict == "robust":
        lines.append(
            "The policy is robust across the pre-registered joint cost grid. "
            "The result does not depend on the assumed cost corner."
        )
    elif verdict == "conditional":
        lines.append(
            f"The fixed policy beats the baseline in "
            f"{_fmt_pct(a['win_rate'])} of the grid, but its worst "
            f"capacity-matched relative regret is "
            f"{_fmt_pct(a['regret_policy_max'])}, above the 5% robust "
            "threshold. It is a **cost-sensitive fixed deployment**, not a "
            "narrow-corner rule: when both rules are re-optimized, the policy "
            f"wins {_fmt_pct(b['win_rate'])} of the cells."
        )
        lines.append("")
        worst_cell = a["worst_cell"]
        lines.append(
            f"The worst cell is FP = {worst_cell['false_positive_cost']:.2f}, "
            f"review = {worst_cell['review_cost']:.3f}, residual = "
            f"{worst_cell['residual_fraud_loss']:.2f}. The fixed policy is "
            f"{_fmt_pct(worst_cell['relative_regret_policy'])} above the "
            f"capacity-matched oracle but "
            f"{_fmt_pct(worst_cell['relative_advantage'])} below the "
            "baseline."
        )
    else:
        lines.append(
            "The policy is **fragile**: the win region is a narrow corner of "
            "the cost grid, or the re-optimized rules reverse the ranking. Do "
            "not present it as a general recommendation."
        )
    lines.append("")
    lines.append(
        "The oracle is **capacity-matched**: it uses the same `K = 4,550` "
        "savings rule as the policy. Regret therefore isolates cost "
        "misspecification, not the capacity gap."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Limitations")
    lines.append("")
    lines.append(
        "1. **Part A freezes the actions.** A team that knew the true costs "
        "would re-optimize; Part B partially addresses this on a coarser grid."
    )
    lines.append(
        "2. **Grid, not distribution.** The 125 cells are an uncertainty set, "
        "not a probability distribution; the win rate is not a posterior."
    )
    lines.append(
        "3. **Capacity-matched oracle.** The original unconstrained oracle "
        "was discarded after a design check (Amendment A2); it conflated the "
        "2% capacity gap with cost misspecification."
    )
    lines.append(
        "4. **Single dataset and used test window.** G3 is exploratory, not "
        "an independent confirmation."
    )
    lines.append(
        "5. **Baseline family.** The baseline is a two-threshold rule; a "
        "richer simple rule could be stronger."
    )
    lines.append("6. **No causal claim.** G3 is a cost-sensitivity analysis.")
    lines.append(
        "7. **Post-hoc oracle amendment.** The capacity-matched oracle was "
        "adopted after the first design check exposed the capacity-gap "
        "artifact; the final G3 result is exploratory."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Claim-ledger update")
    lines.append("")
    lines.append("| Claim | Status | Evidence |")
    lines.append("|---|---|---|")
    lines.append(
        f"| Policy beats the fixed fair baseline across the joint cost grid | "
        f"Conditional; {_fmt_pct(a['win_rate'])} win rate, worst "
        f"capacity-matched regret {_fmt_pct(a['regret_policy_max'])} | "
        "This report |"
    )
    lines.append(
        f"| Re-optimized rule class vs the re-tuned baseline | "
        f"{_fmt_pct(b['win_rate'])} win rate; the policy is the "
        "capacity-matched oracle | This report |"
    )
    lines.append(
        "| G1a/G1b/G2 results | Unchanged | Separate reports; G3 does not "
        "re-test them |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Reproduction")
    lines.append("")
    lines.append("```bash")
    lines.append("python -m src.v3.g3_cost_frontier --checks")
    lines.append("python -m src.v3.g3_cost_frontier --run")
    lines.append("```")
    lines.append("")
    lines.append("The result JSON is `reports/v3/intermediate/g3_cost_frontier.json`.")

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[g3] Wrote {REPORT_PATH}")


def _git_head() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None


def _git_dirty(path: str) -> bool | None:
    try:
        out = subprocess.check_output(
            ["git", "status", "--porcelain", "--", path], text=True
        ).strip()
        return bool(out)
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--checks",
        action="store_true",
        help="run the center-cell reproduction checks only",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="run the checks and, if they pass, execute G3",
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="regenerate the report from the existing result JSON",
    )
    args = parser.parse_args()
    if not args.checks and not args.run and not args.report:
        parser.error("choose --checks, --run, or --report")

    if args.report:
        result = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        write_report(result)
        return

    costs = load_costs()
    inputs = load_inputs(costs)
    center = inputs["center_metrics"]
    a_ok = abs(center["relative_advantage"] - inputs["g1a_advantage"]) <= 0.0005

    # Center Part B check: re-optimize at the assumed matrix.
    b_center = part_b(
        inputs,
        costs,
    )["center"]
    b_ok = abs(b_center["relative_advantage"] - inputs["g1a_advantage"]) <= 0.0005
    print("[g3] center checks")
    print(
        f"  Part A center advantage: "
        f"{100 * center['relative_advantage']:.2f}% "
        f"(G1a {100 * inputs['g1a_advantage']:.2f}%) -> "
        f"{'PASS' if a_ok else 'FAIL'}"
    )
    print(
        f"  Part B center advantage: "
        f"{100 * b_center['relative_advantage']:.2f}% "
        f"(G1a {100 * inputs['g1a_advantage']:.2f}%) -> "
        f"{'PASS' if b_ok else 'FAIL'}"
    )
    if not (a_ok and b_ok):
        raise SystemExit("[g3] Center reproduction failed. The grid was not run.")
    if args.checks:
        return

    result = run_g3(inputs, costs)
    result["code_commit"] = _git_head()
    result["code_dirty"] = _git_dirty("src/v3/g3_cost_frontier.py")
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(f"[g3] Wrote {OUT_JSON}")
    write_report(result)


if __name__ == "__main__":
    main()
