"""Correction audit — tail decomposition, comparator amendment, delay identity.

This module responds to the independent red-team review in
``docs/red_team_audit.md``. It recomputes the diagnostics that the original
G1/G1b reports reported with a signed-difference denominator, and it records
the original pre-registered comparator result alongside the A1 comparator.

It does not change any frozen result. It writes a new artifact:

    reports/v3/intermediate/correction_audit.json
    reports/v3/correction_audit.md

Run:
    python -m src.v3.correction_audit
"""

from __future__ import annotations

import json
import math
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from src.common import DATA_INTERIM, DATA_PROCESSED, REPORTS, SEED, load_costs
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import actions_two_threshold
from src.policy.decide import choose_actions
from src.policy.decide_capacity import apply_capacity_to_actions
from src.v2.delay_regime_2m import _apply_delay, _split_2m
from src.v3.g1_capacity import (
    apply_baseline_capacity,
    capacity_aware_two_threshold,
    ceil_capacity,
)
from src.v3.g1b_delay import _fit_scores

OUT_DIR = REPORTS / "v3" / "intermediate"
OUT_JSON = OUT_DIR / "correction_audit.json"
REPORT_PATH = REPORTS / "v3" / "correction_audit.md"

N_BOOT = 500
BOOT_SEED = SEED
TOP_FRACTIONS = (0.001, 0.005, 0.01, 0.05, 0.10)
PRIMARY_FRACTION = 0.02


def _ci(values: np.ndarray) -> list[float]:
    lo, hi = np.percentile(values, [2.5, 97.5])
    return [float(lo), float(hi)]


def _top_indices(diff: np.ndarray, fraction: float, definition: str) -> np.ndarray:
    k = max(1, math.ceil(fraction * len(diff)))
    if definition == "signed":
        return np.argsort(-diff, kind="stable")[:k]
    if definition == "absolute":
        return np.argsort(-np.abs(diff), kind="stable")[:k]
    raise ValueError(f"unknown definition: {definition}")


def decompose(
    policy_per_row: np.ndarray,
    baseline_per_row: np.ndarray,
    y: np.ndarray,
    amounts: np.ndarray,
) -> dict:
    """Decompose a paired cost difference into signed and absolute tails.

    The pre-registration defines the top 1% by *absolute* paired difference.
    The original G1 code used the signed difference, which selects only
    baseline-worse rows and inflates the concentration. Both are reported.
    """
    diff = np.asarray(baseline_per_row, dtype=float) - np.asarray(
        policy_per_row, dtype=float
    )
    y = np.asarray(y)
    amounts = np.asarray(amounts, dtype=float)
    n = len(diff)
    net = float(diff.sum())
    positive = float(diff[diff > 0].sum())
    negative = float(diff[diff < 0].sum())
    out = {
        "n": int(n),
        "policy_cost": float(np.mean(policy_per_row)),
        "baseline_cost": float(np.mean(baseline_per_row)),
        "advantage": float(
            (np.mean(baseline_per_row) - np.mean(policy_per_row))
            / np.mean(baseline_per_row)
        ),
        "net_difference": net,
        "positive_difference": positive,
        "negative_difference": negative,
        "net_per_row": net / n,
        "overall_fraud_rate": float(y.mean()),
        "overall_mean_amount": float(amounts.mean()),
        "tails": {},
    }
    for definition in ("signed", "absolute"):
        tail_rows = {}
        for fraction in TOP_FRACTIONS:
            idx = _top_indices(diff, fraction, definition)
            tail_sum = float(diff[idx].sum())
            tail_rows[f"{fraction:.3f}"] = {
                "rows": len(idx),
                "tail_difference": tail_sum,
                "share_of_positive_difference": (
                    tail_sum / positive if positive > 0 else None
                ),
                "share_of_net_difference": tail_sum / net if net != 0 else None,
                "out_of_tail_net": net - tail_sum,
                "out_of_tail_net_per_row": (net - tail_sum) / n,
                "tail_fraud_rate": float(y[idx].mean()),
                "tail_mean_amount": float(amounts[idx].mean()),
                "tail_share_of_all_fraud": (
                    float(y[idx].sum() / y.sum()) if y.sum() > 0 else None
                ),
                "tail_share_of_total_amount": (
                    float(amounts[idx].sum() / amounts.sum())
                    if amounts.sum() > 0
                    else None
                ),
            }
        out["tails"][definition] = tail_rows
    return out


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _git_head() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None


def unconstrained_analysis(costs: dict) -> dict:
    df = pd.read_parquet(DATA_PROCESSED / "scored_test.parquet")
    p = df["p_fraud"].to_numpy()
    y = df["fraud_bool"].to_numpy()
    amounts = df["amount_proxy"].to_numpy()
    policy_actions, _, _ = choose_actions(p, costs, amounts)
    policy_cost = realized_cost(policy_actions, y, costs, amounts=amounts)
    ablation = _load_json(REPORTS / "ablation.json")
    t_lo = float(ablation["fair_two"]["t_lo"])
    t_hi = float(ablation["fair_two"]["t_hi"])
    baseline_actions = actions_two_threshold(p, t_lo, t_hi)
    baseline_cost = realized_cost(baseline_actions, y, costs, amounts=amounts)
    out = decompose(policy_cost, baseline_cost, y, amounts)
    out.update(
        {
            "label": "Unconstrained fair-baseline comparison (V2.1 / 22.29%)",
            "comparator": "validation-tuned two-threshold",
            "thresholds": {"t_lo": t_lo, "t_hi": t_hi},
            "frozen_ci_95": ablation["advantage_vs_fair_two_ci_95"],
            "frozen_advantage": ablation["advantage_vs_fair_two"],
        }
    )
    return out


def g1a_analysis(costs: dict) -> dict:
    df = pd.read_parquet(DATA_PROCESSED / "scored_test.parquet")
    p = df["p_fraud"].to_numpy()
    y = df["fraud_bool"].to_numpy()
    amounts = df["amount_proxy"].to_numpy()
    n = len(df)
    K = ceil_capacity(PRIMARY_FRACTION, n)
    g1 = _load_json(OUT_DIR / "g1a_capacity.json")
    primary = next(r for r in g1["results"] if r["K_frac"] == PRIMARY_FRACTION)
    a = primary["comparator_a"]
    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    policy_cost = realized_cost(policy_capped, y, costs, amounts=amounts)
    baseline_actions = actions_two_threshold(p, a["t_lo"], a["t_hi"])
    baseline_capped = apply_baseline_capacity(baseline_actions, p, K)
    baseline_cost = realized_cost(baseline_capped, y, costs, amounts=amounts)
    out = decompose(policy_cost, baseline_cost, y, amounts)
    out.update(
        {
            "label": "G1a capacity comparison (A1 comparator, 16.55%)",
            "K": int(K),
            "K_frac": PRIMARY_FRACTION,
            "comparator": "A1 capacity-aware two-threshold",
            "thresholds": {"t_lo": a["t_lo"], "t_hi": a["t_hi"]},
            "frozen_ci_95": a["ci_95"],
            "frozen_advantage": a["advantage"],
            "baseline_review_count": int((baseline_capped == "review").sum()),
            "policy_review_count": int((policy_capped == "review").sum()),
        }
    )
    # Capacity-filling diagnostic: tune the same baseline family on the test
    # window under K. This uses test labels and is not deployable; it is a
    # stronger-comparator upper bound, not a claim.
    tuned_test = capacity_aware_two_threshold(
        p, y, costs, amounts, K, n_grid=100, verbose=False
    )
    diag_actions = actions_two_threshold(p, tuned_test["t_lo"], tuned_test["t_hi"])
    diag_capped = apply_baseline_capacity(diag_actions, p, K)
    diag_cost = realized_cost(diag_capped, y, costs, amounts=amounts)
    out["capacity_filling_oracle"] = {
        "note": (
            "Tuned on the test window under K; uses test labels; diagnostic "
            "upper bound only, not a deployable baseline."
        ),
        "t_lo": tuned_test["t_lo"],
        "t_hi": tuned_test["t_hi"],
        "cost": float(diag_cost.mean()),
        "review_count": int((diag_capped == "review").sum()),
        "advantage_vs_oracle": float(
            (diag_cost.mean() - policy_cost.mean()) / diag_cost.mean()
        ),
        "decompose": decompose(diag_cost, policy_cost, y, amounts)["tails"]["absolute"][
            "0.010"
        ],
    }
    return out


def g1b_analysis(costs: dict) -> dict:
    """Recompute the G1b decomposition from the H2 split.

    G1b is not a delay manipulation: the H2 split uses months 0-1, 2-3, 4-5,
    which are observed under both one- and two-month delays. It is retained as
    an earlier-split re-development check.
    """
    g1b = _load_json(OUT_DIR / "g1b_delay.json")
    primary = next(r for r in g1b["results"] if r["K_frac"] == PRIMARY_FRACTION)
    a = primary["comparator_a"]

    raw = pd.read_parquet(DATA_INTERIM / "transactions.parquet")
    delayed = _apply_delay(raw)
    train, val, test, _ = _split_2m(delayed)
    h2 = _load_json(REPORTS / "v2" / "intermediate" / "h2_delay_2m.json")
    params = h2["per_algorithm_best"]["logistic_regression"]["config"]
    _, _, _, p_test = _fit_scores("logistic_regression", params, train, val, test)

    y = test["fraud_bool"].to_numpy()
    amounts = test["amount_proxy"].to_numpy()
    n = len(test)
    K = ceil_capacity(PRIMARY_FRACTION, n)
    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p_test, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    policy_cost = realized_cost(policy_capped, y, costs, amounts=amounts)
    baseline_actions = actions_two_threshold(p_test, a["t_lo"], a["t_hi"])
    baseline_capped = apply_baseline_capacity(baseline_actions, p_test, K)
    baseline_cost = realized_cost(baseline_capped, y, costs, amounts=amounts)
    out = decompose(policy_cost, baseline_cost, y, amounts)
    out.update(
        {
            "label": "G1b earlier-split re-development check (17.67%)",
            "K": int(K),
            "K_frac": PRIMARY_FRACTION,
            "comparator": "A1 capacity-aware two-threshold on H2 split",
            "thresholds": {"t_lo": a["t_lo"], "t_hi": a["t_hi"]},
            "frozen_ci_95": a["ci_95"],
            "frozen_advantage": a["advantage"],
            "baseline_review_count": int((baseline_capped == "review").sum()),
            "policy_review_count": int((policy_capped == "review").sum()),
            "delay_identification": {
                "identified": False,
                "reason": (
                    "The H2 split (0-1/2-3/4-5) uses rows observed under both "
                    "one- and two-month delays; months 6-7 are censored and "
                    "never used. The result is a split sensitivity, not a "
                    "delay manipulation."
                ),
            },
        }
    )
    return out


def original_comparator(costs: dict) -> dict:
    discarded = _load_json(OUT_DIR / "discarded_g1a_capacity_design_check_1.json")
    rows = []
    for row in discarded["results"]:
        rows.append(
            {
                "K_frac": row["K_frac"],
                "K": row["K"],
                "policy_cost": row["policy"]["cost"],
                "baseline_cost": row["comparator_a"]["cost"],
                "advantage": row["comparator_a"]["advantage"],
                "review_count": row["comparator_a"]["counts"]["review"],
            }
        )
    return {
        "status": "discarded design check; not a result",
        "reason": (
            "The pre-registered savings-rule comparator selected a 272,998 / "
            "278,627 validation band, produced validation cost equal to "
            "K x review_cost, and its test cost equalled the policy's at 1%, "
            "2%, and 5%. It was not a threshold rule."
        ),
        "verdict": discarded.get("verdict"),
        "rows": rows,
        "note": (
            "A1 replaced it with a highest-p / overflow-approved threshold "
            "rule. A1 was adopted after this design check produced a null, so "
            "the final G1a comparison is a post-design-check amendment, not a "
            "clean pre-registered confirmation."
        ),
    }


def write_report(result: dict) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    lines.append(
        "# Correction Audit — Tail Definition, Comparator Amendment, and Delay Identity"
    )
    lines.append("")
    lines.append(
        "> **Status:** post-hoc correction audit, 2026-12-07. It supersedes the "
        "**interpretation** of the G1/G1b reports, not their arithmetic."
    )
    lines.append(
        "> **Trigger:** independent red-team review; see "
        "[`../../docs/red_team_audit.md`](../../docs/red_team_audit.md)."
    )
    lines.append(
        "> **Pre-registration rule:** the top 1% is defined by "
        "**absolute** paired difference. The original report used the "
        "**signed** difference; both are shown below."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 1. Verdict")
    lines.append("")
    lines.append(
        "The net cost advantage is real as an average, but it is a **concentrated "
        "tail effect**. Under the pre-registered absolute definition, the top 1% "
        "of applications accounts for more than 100% of the net advantage; the "
        "remaining 99% are approximately flat to slightly worse. The original "
        "report's headline concentration figure used the signed difference and "
        "therefore overstated the concentration while describing the tail as "
        "lower-fraud and lower-amount. The absolute tail is higher-fraud and "
        "higher-amount."
    )
    lines.append("")
    lines.append(
        "G1a's final comparator was adopted after the original pre-registered "
        "comparator produced a null design check. G1a is therefore "
        "**exploratory, post-design-check**, not confirmatory. G1b is an "
        "**earlier-split re-development check**, not a two-month delay test: the "
        "same rows and labels are used under one- and two-month delays. G3's "
        "A2 oracle is post-hoc. G4's known-propensity correction is an identity, "
        "not a real-queue validation."
    )
    lines.append("")
    lines.append(
        "**Updated claim verdict:** the 22.29% claim is **not reliable under the "
        "conjunctive R1–R7 rule**. It is a documented boundary result: a "
        "net-cost tail effect under a frozen benchmark, a frozen cost matrix, and "
        "a comparator/interpretation that required correction."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 2. Tail decomposition")
    lines.append("")
    lines.append(
        "`signed` selects the rows with the largest positive paired difference; "
        "`absolute` selects the rows with the largest absolute difference. The "
        "pre-registration specifies `absolute`. `out-of-tail net` is the net "
        "difference after removing the tail; a negative value means the policy "
        "is worse than the baseline on the remaining rows."
    )
    lines.append("")
    for key in ("unconstrained", "g1a", "g1b"):
        item = result[key]
        lines.append(f"### {item['label']}")
        lines.append("")
        lines.append(
            f"Policy **{item['policy_cost']:.6f}**, baseline "
            f"**{item['baseline_cost']:.6f}**, advantage "
            f"**{100 * item['advantage']:.2f}%**. Net difference "
            f"**{item['net_difference']:.2f}** "
            f"({item['net_per_row']:.6f}/row); positive "
            f"{item['positive_difference']:.2f}; negative "
            f"{item['negative_difference']:.2f}."
        )
        lines.append("")
        lines.append(
            "| Definition | Top 1% sum | Share of positive | Share of net | "
            "Out-of-tail net | Out-of-tail/row | Fraud rate | Mean amount |"
        )
        lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        for definition in ("signed", "absolute"):
            t = item["tails"][definition]["0.010"]
            lines.append(
                f"| {definition} | {t['tail_difference']:.2f} | "
                f"{100 * t['share_of_positive_difference']:.1f}% | "
                f"{100 * t['share_of_net_difference']:.1f}% | "
                f"{t['out_of_tail_net']:.2f} | "
                f"{t['out_of_tail_net_per_row']:.6f} | "
                f"{100 * t['tail_fraud_rate']:.1f}% | "
                f"{t['tail_mean_amount']:.2f} |"
            )
        lines.append("")
        lines.append(
            f"Overall fraud rate **{100 * item['overall_fraud_rate']:.2f}%**, "
            f"overall mean amount **{item['overall_mean_amount']:.2f}**."
        )
        lines.append("")
    lines.append(
        "**Reading.** The unconstrained absolute tail is 37.1% fraud and "
        "higher-amount; the signed tail is 15.2% fraud and lower-amount. The "
        "G1a absolute tail is 24.1% fraud and higher-amount; the signed tail is "
        "11.1% fraud and lower-amount. The original report quoted the signed "
        "figures (11.1% / 423.64) and called the tail 'not higher-amount'; that "
        "statement is an artifact of the signed definition. The correct "
        "pre-registered statement is the absolute one."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 3. The comparator amendment (A1)")
    lines.append("")
    lines.append(
        "The original pre-registered comparator used the policy's savings rule "
        "for both rules. It selected a 98% validation band and its test cost "
        "equalled the policy's at 1%, 2%, and 5% capacity."
    )
    lines.append("")
    lines.append("| K frac | Policy cost | Original comparator | Advantage |")
    lines.append("|---:|---:|---:|---:|")
    for row in result["original_comparator"]["rows"]:
        lines.append(
            f"| {row['K_frac']:.0%} | {row['policy_cost']:.6f} | "
            f"{row['baseline_cost']:.6f} | {100 * row['advantage']:.2f}% |"
        )
    lines.append("")
    lines.append(
        f"Original verdict: **{result['original_comparator']['verdict']}**. "
        f"{result['original_comparator']['reason']}"
    )
    lines.append("")
    g1a = result["g1a"]
    oracle = g1a["capacity_filling_oracle"]
    lines.append(
        f"A1 comparator: policy **{g1a['policy_cost']:.6f}**, baseline "
        f"**{g1a['baseline_cost']:.6f}**, advantage "
        f"**{100 * g1a['advantage']:.2f}%** "
        f"(frozen CI {100 * g1a['frozen_ci_95'][0]:.2f}%–"
        f"{100 * g1a['frozen_ci_95'][1]:.2f}%). The A1 baseline reviews "
        f"**{g1a['baseline_review_count']:,}** of **{g1a['K']:,}** slots; the "
        f"policy reviews **{g1a['policy_review_count']:,}**."
    )
    lines.append("")
    lines.append(
        f"**Capacity-filling diagnostic.** Re-tuning the same baseline family on "
        f"the test window under K (uses test labels; not deployable) gives "
        f"**{oracle['cost']:.6f}** with **{oracle['review_count']:,}** reviews. "
        f"The policy's advantage against this stronger-comparator upper bound is "
        f"**{100 * oracle['advantage_vs_oracle']:.2f}%**. The A1 result survives "
        f"the 5% rule, but the effect size is smaller and the comparator is "
        f"post-design-check."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 4. The 'delay' identification")
    lines.append("")
    lines.append(
        "The H2 split (train 0-1, validation 2-3, test 4-5) uses rows that are "
        "observed under both a one-month and a two-month delay. The censored "
        "months (6-7) are never used. A row-set check confirms identical IDs and "
        "labels under both delays. **The two-month delay is not identified.** "
        "G1b is an earlier-split re-development check; its 17.67% is a "
        "split-sensitivity result, not a delay result."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 5. What this changes")
    lines.append("")
    lines.append(
        "- The README and paper must state the absolute-tail reversal, not only "
        "the positive-difference share."
    )
    lines.append(
        "- G1a must be labeled **post-design-check, exploratory**; the original "
        "comparator result must be reported."
    )
    lines.append(
        "- G1b must be relabeled an **earlier-split re-development check**; all "
        "delay claims are removed."
    )
    lines.append("- G3's A2 oracle is **post-hoc**; both oracles are reported.")
    lines.append(
        "- G4's known-propensity correction is an **identity**; the real-queue "
        "claim is not established."
    )
    lines.append(
        "- The 22.29% claim is **not reliable under R1–R7**; it is a documented "
        "boundary result."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 6. Reproduction")
    lines.append("")
    lines.append("```bash")
    lines.append("python -m src.v3.correction_audit")
    lines.append("```")
    lines.append("")
    lines.append(
        "The artifact records the frozen point estimates and the recomputed "
        "decompositions. It does not re-run the frozen bootstraps; the frozen "
        "intervals are quoted from the original result JSONs."
    )
    lines.append("")
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[correction] wrote {REPORT_PATH}")


def main() -> None:
    costs = load_costs()
    print("[correction] unconstrained decomposition ...")
    unconstrained = unconstrained_analysis(costs)
    print("[correction] G1a decomposition ...")
    g1a = g1a_analysis(costs)
    print("[correction] G1b decomposition (retraining H2 LR) ...")
    g1b = g1b_analysis(costs)
    original = original_comparator(costs)
    result = {
        "audit": "correction_audit",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "code_commit": _git_head(),
        "seed": SEED,
        "unconstrained": unconstrained,
        "g1a": g1a,
        "g1b": g1b,
        "original_comparator": original,
        "verdict": "not_reliable_under_R1_R7",
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"[correction] wrote {OUT_JSON}")
    write_report(result)


if __name__ == "__main__":
    main()
