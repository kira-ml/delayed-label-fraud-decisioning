"""G1b — Earlier-split fair-baseline sensitivity (historical label: 2-month delay).

Pre-registration:
    docs/specialization/G1_fair_baseline_preregistration.md §3.8

The H2 pipeline selected LogisticRegression on the H2 split (train 0-1,
validation 2-3, test 4-5). The two-month delay is not identified: the split
uses the same rows and labels under one- and two-month delays. This module
reuses the H2-selected configs from reports/v2/intermediate/h2_delay_2m.json,
verifies the H2 reproduction, and then runs the capacity-aware fair comparison
at 2% capacity.

Run:
    python -m src.v3.g1b_delay --checks
    python -m src.v3.g1b_delay --run
"""

from __future__ import annotations

import argparse
import json
import subprocess
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from src.common import DATA_INTERIM, REPORTS, SEED, load_costs
from src.evaluation.ablation import paired_bootstrap
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import (
    actions_two_threshold,
    best_two_threshold,
)
from src.evaluation.calibration import ece as quantile_ece
from src.models.preprocess import (
    build_preprocessor,
    get_feature_columns,
    get_numeric_categorical,
)
from src.models.train_compare import ALGORITHMS, make_model
from src.policy.decide import choose_actions
from src.v2.delay_regime_2m import _apply_delay, _split_2m
from src.v3.g1_capacity import (
    _advantage,
    _ci,
    _concentration,
    _concentration_composition,
    capacity_aware_two_threshold,
    ceil_capacity,
    evaluate_capacity,
)

IN_PATH = DATA_INTERIM / "transactions.parquet"
H2_JSON = REPORTS / "v2" / "intermediate" / "h2_delay_2m.json"
OUT_DIR = REPORTS / "v3" / "intermediate"
OUT_JSON = OUT_DIR / "g1b_delay.json"
REPORT_PATH = REPORTS / "v3" / "g1b_delay.md"

CAPACITY_FRACTIONS = (0.01, 0.02, 0.05, 0.10)
PRIMARY_FRACTION = 0.02
ADVANTAGE_THRESHOLD = 0.05
N_BOOT = 2000
BOOT_SEED = SEED
N_GRID = 100


def _to_array(X):
    return X.toarray() if hasattr(X, "toarray") else X


def _fit_scores(
    algorithm: str,
    params: dict,
    train: pd.DataFrame,
    val: pd.DataFrame,
    test: pd.DataFrame,
) -> tuple[object, object, np.ndarray, np.ndarray]:
    """Fit one config on train and score validation and test."""
    feats = get_feature_columns(train)
    num, cat = get_numeric_categorical(train)
    pre = build_preprocessor(algorithm, num, cat)
    X_train = _to_array(pre.fit_transform(train[feats]))
    X_val = _to_array(pre.transform(val[feats]))
    X_test = _to_array(pre.transform(test[feats]))

    model = make_model(algorithm, params)
    model.fit(X_train, train["fraud_bool"].to_numpy())
    p_val = model.predict_proba(X_val)[:, 1]
    p_test = model.predict_proba(X_test)[:, 1]
    return model, pre, p_val, p_test


def _random_actions(n: int) -> np.ndarray:
    rng = np.random.default_rng(SEED)
    return rng.choice(["approve", "review", "block"], size=n)


def _baseline_actions(
    p_lr: np.ndarray, p_rf: np.ndarray, p_lgbm: np.ndarray
) -> dict[str, np.ndarray]:
    n = len(p_lr)
    return {
        "Random": _random_actions(n),
        "Approve-all": np.full(n, "approve", dtype=object),
        "Block-all": np.full(n, "block", dtype=object),
        "LR+0.5": np.where(p_lr >= 0.5, "block", "approve").astype(object),
        "RF+0.5": np.where(p_rf >= 0.5, "block", "approve").astype(object),
        "LGBM+0.5": np.where(p_lgbm >= 0.5, "block", "approve").astype(object),
    }


def _val_cost(p: np.ndarray, y: np.ndarray, costs: dict, amounts: np.ndarray) -> float:
    actions, _, _ = choose_actions(p, costs, amounts)
    return float(realized_cost(actions, y, costs, amounts=amounts).mean())


def pre_run_checks(
    h2: dict,
    scores: dict,
    train: pd.DataFrame,
    val: pd.DataFrame,
    test: pd.DataFrame,
    costs: dict,
    n_censored: int,
) -> dict:
    """Verify the H2-selected configs and point estimates before G1b."""
    y_val = val["fraud_bool"].to_numpy()
    a_val = val["amount_proxy"].to_numpy()
    y_test = test["fraud_bool"].to_numpy()
    a_test = test["amount_proxy"].to_numpy()

    val_costs = {
        alg: _val_cost(scores[alg]["p_val"], y_val, costs, a_val) for alg in ALGORITHMS
    }
    checks = {}
    for alg in ALGORITHMS:
        expected = float(h2["per_algorithm_best"][alg]["val_cost"])
        checks[f"val_cost_{alg}"] = {
            "expected": expected,
            "actual": val_costs[alg],
            "passed": abs(val_costs[alg] - expected) <= 1e-6,
        }

    selected = str(h2["selected_algorithm"])
    checks["selected_algorithm"] = {
        "expected": "logistic_regression",
        "actual": selected,
        "passed": selected == "logistic_regression" and selected in scores,
    }

    p_test_lr = scores["logistic_regression"]["p_test"]
    p_test_rf = scores["random_forest"]["p_test"]
    p_test_lgbm = scores["lightgbm"]["p_test"]
    policy_actions, _, _ = choose_actions(p_test_lr, costs, a_test)
    policy_cost = float(
        realized_cost(policy_actions, y_test, costs, amounts=a_test).mean()
    )
    checks["policy_cost"] = {
        "expected": float(h2["policy_cost_per_txn"]),
        "actual": policy_cost,
        "passed": abs(policy_cost - float(h2["policy_cost_per_txn"])) <= 1e-6,
    }

    baseline_actions = _baseline_actions(p_test_lr, p_test_rf, p_test_lgbm)
    baseline_costs = {
        name: float(realized_cost(acts, y_test, costs, amounts=a_test).mean())
        for name, acts in baseline_actions.items()
    }
    for name, expected in h2["baselines"].items():
        checks[f"baseline_{name}"] = {
            "expected": float(expected),
            "actual": baseline_costs[name],
            "passed": abs(baseline_costs[name] - float(expected)) <= 1e-6,
        }

    strongest_name = min(baseline_costs, key=baseline_costs.get)
    checks["strongest_baseline"] = {
        "expected": h2["strongest_baseline"],
        "actual": strongest_name,
        "passed": strongest_name == h2["strongest_baseline"],
    }
    strongest_cost = baseline_costs[strongest_name]
    advantage = (strongest_cost - policy_cost) / strongest_cost
    checks["h2_advantage"] = {
        "expected": float(h2["advantage"]),
        "actual": float(advantage),
        "passed": abs(advantage - float(h2["advantage"])) <= 1e-6,
    }

    p_val_lr = scores["logistic_regression"]["p_val"]
    ece_val, _ = quantile_ece(p_val_lr, y_val, 10)
    brier_val = float(np.mean((p_val_lr - y_val) ** 2))
    checks["ece_val"] = {
        "expected": float(h2["ece_val"]),
        "actual": float(ece_val),
        "passed": abs(ece_val - float(h2["ece_val"])) <= 1e-6,
    }
    checks["brier_val"] = {
        "expected": float(h2["brier_val"]),
        "actual": brier_val,
        "passed": abs(brier_val - float(h2["brier_val"])) <= 1e-6,
    }

    split_expected = {
        "n_train": int(h2["n_train"]),
        "n_val": int(h2["n_val"]),
        "n_test": int(h2["n_test"]),
        "n_censored": int(h2["n_censored"]),
    }
    split_actual = {
        "n_train": len(train),
        "n_val": len(val),
        "n_test": len(test),
        "n_censored": int(n_censored),
    }
    for key, expected in split_expected.items():
        checks[f"split_{key}"] = {
            "expected": expected,
            "actual": split_actual[key],
            "passed": split_actual[key] == expected,
        }

    checks["all_passed"] = all(
        item["passed"] for key, item in checks.items() if key != "all_passed"
    )
    return checks


def _print_checks(checks: dict) -> None:
    print("[g1b] H2 reproduction checks")
    for name, item in checks.items():
        if name == "all_passed":
            continue
        status = "PASS" if item["passed"] else "FAIL"
        print(
            f"  {status}  {name}: expected={item['expected']} actual={item['actual']}"
        )
    print(f"[g1b] All checks passed: {checks['all_passed']}")


def run_g1b(
    costs: dict,
    h2: dict,
    val: pd.DataFrame,
    test: pd.DataFrame,
    scores: dict,
    checks: dict,
) -> dict:
    selected = str(h2["selected_algorithm"])
    p_val = scores[selected]["p_val"]
    p_test = scores[selected]["p_test"]
    y_val = val["fraud_bool"].to_numpy()
    a_val = val["amount_proxy"].to_numpy()
    y_test = test["fraud_bool"].to_numpy()
    a_test = test["amount_proxy"].to_numpy()
    months_test = test["month"].to_numpy()
    n_val = len(val)
    n_test = len(test)

    print("[g1b] tuning comparator A on validation under capacity ...")
    tuned_a = {}
    for frac in CAPACITY_FRACTIONS:
        K_val = ceil_capacity(frac, n_val)
        tuned_a[frac] = capacity_aware_two_threshold(
            p_val, y_val, costs, a_val, K_val, n_grid=N_GRID, verbose=True
        )

    # Secondary comparator: H2 unconstrained fair two-threshold baseline.
    t_lo_b, t_hi_b, val_cost_b = best_two_threshold(p_val, y_val, costs, a_val)
    print(
        f"[g1b] comparator B (unconstrained fair): "
        f"lo={t_lo_b:.6f} hi={t_hi_b:.6f} val={val_cost_b:.6f}"
    )

    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p_test, costs, a_test)
    results = []
    for frac in CAPACITY_FRACTIONS:
        K = ceil_capacity(frac, n_test)
        print(f"[g1b] evaluating capacity {frac:.0%} (K={K:,}) ...")
        pol = evaluate_capacity(
            policy_actions, c_app, c_rev, c_blk, y_test, costs, a_test, K
        )
        a_eval = evaluate_capacity(
            actions_two_threshold(p_test, tuned_a[frac]["t_lo"], tuned_a[frac]["t_hi"]),
            c_app,
            c_rev,
            c_blk,
            y_test,
            costs,
            a_test,
            K,
            probs=p_test,
            baseline=True,
        )
        b_eval = evaluate_capacity(
            actions_two_threshold(p_test, t_lo_b, t_hi_b),
            c_app,
            c_rev,
            c_blk,
            y_test,
            costs,
            a_test,
            K,
            probs=p_test,
            baseline=True,
        )

        row = {
            "K": int(K),
            "K_frac": float(frac),
            "policy": {
                "cost": float(pol["cost"]),
                "counts": pol["counts"],
                "review_utilization": pol["review_utilization"],
            },
            "comparator_a": {
                "cost": float(a_eval["cost"]),
                "advantage": _advantage(pol["cost"], a_eval["cost"]),
                "counts": a_eval["counts"],
                "review_utilization": a_eval["review_utilization"],
                "t_lo": float(tuned_a[frac]["t_lo"]),
                "t_hi": float(tuned_a[frac]["t_hi"]),
                "validation_cost": float(tuned_a[frac]["validation_cost"]),
                "validation_band_size": int(tuned_a[frac]["review_band_size"]),
                "validation_reviewed_size": int(tuned_a[frac]["reviewed_size"]),
                "K_val": int(tuned_a[frac]["K_val"]),
            },
            "comparator_b": {
                "cost": float(b_eval["cost"]),
                "advantage": _advantage(pol["cost"], b_eval["cost"]),
                "counts": b_eval["counts"],
                "review_utilization": b_eval["review_utilization"],
                "t_lo": float(t_lo_b),
                "t_hi": float(t_hi_b),
                "validation_cost": float(val_cost_b),
            },
        }
        for key, base in (("comparator_a", a_eval), ("comparator_b", b_eval)):
            diffs, advs = paired_bootstrap(
                pol["per_row"],
                base["per_row"],
                n_boot=N_BOOT,
                seed=BOOT_SEED,
            )
            _, advs_month = paired_bootstrap(
                pol["per_row"],
                base["per_row"],
                n_boot=N_BOOT,
                seed=BOOT_SEED,
                strata=months_test,
            )
            row[key]["ci_95"] = _ci(advs)
            row[key]["ci_95_month_stratified"] = _ci(advs_month)
            row[key]["cost_difference_ci_95"] = _ci(diffs)
            row[key]["excludes_zero"] = bool(row[key]["ci_95"][0] > 0)
        results.append(row)

    # Naive LGBM + 0.5 for continuity; no review, capacity-independent.
    lgbm_actions = np.where(
        scores["lightgbm"]["p_test"] >= 0.5, "block", "approve"
    ).astype(object)
    lgbm_cost = float(realized_cost(lgbm_actions, y_test, costs, amounts=a_test).mean())
    for row in results:
        row["comparator_c_lgbm_05"] = {
            "cost": lgbm_cost,
            "advantage": _advantage(row["policy"]["cost"], lgbm_cost),
        }

    primary = next(r for r in results if r["K_frac"] == PRIMARY_FRACTION)
    a = primary["comparator_a"]
    b = primary["comparator_b"]
    a_pass = bool(a["advantage"] >= ADVANTAGE_THRESHOLD and a["ci_95"][0] > 0)
    b_pass = bool(b["advantage"] >= ADVANTAGE_THRESHOLD and b["ci_95"][0] > 0)
    if a_pass:
        verdict = "survived"
        reason = (
            "The policy's advantage over the capacity-aware fair baseline "
            "is at least 5% at K = 2% on the earlier H2 split, and the 95% CI "
            "excludes zero. This is a split sensitivity; the two-month delay "
            "is not identified."
        )
    elif b_pass:
        verdict = "conditional"
        reason = (
            "The policy beats the H2 unconstrained fair baseline under "
            "capacity, but not the capacity-aware baseline at the 5% "
            "threshold or with a CI excluding zero."
        )
    else:
        verdict = "killed"
        reason = (
            "The policy's advantage over the capacity-aware fair baseline "
            "is below 5% or its 95% CI includes zero at K = 2% on the "
            "earlier H2 split."
        )

    K_primary = primary["K"]
    pol_primary = evaluate_capacity(
        policy_actions, c_app, c_rev, c_blk, y_test, costs, a_test, K_primary
    )
    a_primary = evaluate_capacity(
        actions_two_threshold(p_test, a["t_lo"], a["t_hi"]),
        c_app,
        c_rev,
        c_blk,
        y_test,
        costs,
        a_test,
        K_primary,
        probs=p_test,
        baseline=True,
    )
    concentration = _concentration(pol_primary["per_row"], a_primary["per_row"])
    concentration.update(
        _concentration_composition(
            pol_primary["per_row"], a_primary["per_row"], y_test, a_test
        )
    )

    return {
        "experiment": "G1b",
        "status": "executed",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "preregistration": ("docs/specialization/G1_fair_baseline_preregistration.md"),
        "delay_months": 2,
        "test_rows": int(n_test),
        "validation_rows": int(n_val),
        "split": {
            "train": [0, 1],
            "validation": [2, 3],
            "test": [4, 5],
            "censored": [6, 7],
        },
        "cost_matrix": costs,
        "capacity_fractions": [float(f) for f in CAPACITY_FRACTIONS],
        "primary_fraction": float(PRIMARY_FRACTION),
        "advantage_threshold": float(ADVANTAGE_THRESHOLD),
        "grid_size": int(N_GRID),
        "bootstrap": {"n_boot": int(N_BOOT), "seed": int(BOOT_SEED)},
        "selected_algorithm": selected,
        "corrected_interpretation": "earlier_split_sensitivity",
        "delay_identification": {
            "identified": False,
            "reason": (
                "The H2 split uses months 0-5, which are observed under both "
                "one- and two-month delays; the censored months 6-7 are never "
                "used. The result is a split sensitivity, not a delay "
                "manipulation."
            ),
        },
        "pre_run_checks": checks,
        "tuned_comparator_a": {str(f): tuned_a[f] for f in CAPACITY_FRACTIONS},
        "comparator_b_thresholds": {
            "t_lo": float(t_lo_b),
            "t_hi": float(t_hi_b),
            "validation_cost": float(val_cost_b),
        },
        "results": results,
        "verdict": verdict,
        "verdict_reason": reason,
        "primary_endpoint": {
            "K": int(primary["K"]),
            "K_frac": float(primary["K_frac"]),
            "policy_cost": float(primary["policy"]["cost"]),
            "comparator_a_cost": float(a["cost"]),
            "comparator_a_advantage": float(a["advantage"]),
            "comparator_a_ci_95": a["ci_95"],
            "comparator_b_cost": float(b["cost"]),
            "comparator_b_advantage": float(b["advantage"]),
            "comparator_b_ci_95": b["ci_95"],
        },
        "concentration": concentration,
    }


def _fmt_pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def _fmt_ci(ci: list[float]) -> str:
    return f"[{_fmt_pct(ci[0])}, {_fmt_pct(ci[1])}]"


def write_report(result: dict) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    rows = result["results"]
    primary = result["primary_endpoint"]
    checks = result["pre_run_checks"]
    verdict = result["verdict"]
    reason = result["verdict_reason"]

    lines: list[str] = []
    lines.append("# G1b — Earlier-Split Fair-Baseline Re-Development Check")
    lines.append("")
    lines.append(
        "> **Status:** Executed pre-registered exploratory re-analysis on the "
        "H2 split (test window reused)"
    )
    lines.append("> **Date:** 2026-12-04; corrected 2026-12-07")
    lines.append(
        "> **Pre-registration:** "
        "[`docs/specialization/G1_fair_baseline_preregistration.md`]"
        "(../../docs/specialization/G1_fair_baseline_preregistration.md)"
    )
    lines.append(
        "> **Caveat:** different split and retrained classifier; this is an "
        "exploratory re-development check, not a like-for-like delay "
        "comparison or an independent confirmation."
    )
    lines.append("")
    lines.append(
        "> **CORRECTION 2026-12-07.** The two-month delay is **not identified**: "
        "the H2 split uses months 0–5, which are observed under both one- and "
        "two-month delays; the censored months 6–7 are never used. This report "
        "is an **earlier-split sensitivity**, not a delay manipulation. The "
        "signed top 1% is 97.2% of the positive difference; the pre-registered "
        "absolute top 1% is 25.6% fraud, higher-amount, and accounts for 127.8% "
        "of the net difference; the other 99% are net worse by "
        "0.000559/application. See [`correction_audit.md`](correction_audit.md)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Verdict")
    lines.append("")
    lines.append(f"**{verdict.upper()}.** {reason}")
    lines.append("")
    lines.append("| Primary endpoint (K = 2%) | Value |")
    lines.append("|---|---:|")
    lines.append(f"| Policy cost per application | {primary['policy_cost']:.6f} |")
    lines.append(
        f"| Capacity-aware fair baseline cost | {primary['comparator_a_cost']:.6f} |"
    )
    lines.append(
        f"| Advantage vs capacity-aware baseline | "
        f"{_fmt_pct(primary['comparator_a_advantage'])} |"
    )
    lines.append(
        f"| 95% CI (paired bootstrap) | {_fmt_ci(primary['comparator_a_ci_95'])} |"
    )
    lines.append(
        f"| H2 unconstrained fair baseline cost | {primary['comparator_b_cost']:.6f} |"
    )
    lines.append(
        f"| Advantage vs H2 fair baseline | "
        f"{_fmt_pct(primary['comparator_b_advantage'])} |"
    )
    lines.append(
        f"| 95% CI (H2 fair baseline) | {_fmt_ci(primary['comparator_b_ci_95'])} |"
    )
    lines.append("")
    lines.append(
        "The primary claim is the **capacity-aware** comparison. The H2 "
        "unconstrained fair baseline is supporting only and cannot rescue a "
        "failed primary endpoint."
    )
    lines.append("")
    primary_row = next(r for r in rows if r["K_frac"] == result["primary_fraction"])
    a_month = primary_row["comparator_a"]["ci_95_month_stratified"]
    b_month = primary_row["comparator_b"]["ci_95_month_stratified"]
    lines.append("**Primary endpoint uncertainty.**")
    lines.append("")
    lines.append("| Comparator | Advantage | 95% row CI | 95% month-stratified CI |")
    lines.append("|---|---:|---|---|")
    lines.append(
        f"| A: capacity-aware | "
        f"{_fmt_pct(primary['comparator_a_advantage'])} | "
        f"{_fmt_ci(primary['comparator_a_ci_95'])} | {_fmt_ci(a_month)} |"
    )
    lines.append(
        f"| B: H2 unconstrained fair | "
        f"{_fmt_pct(primary['comparator_b_advantage'])} | "
        f"{_fmt_ci(primary['comparator_b_ci_95'])} | {_fmt_ci(b_month)} |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## H2 reproduction checks")
    lines.append("")
    lines.append("| Check | Expected | Actual | Status |")
    lines.append("|---|---:|---:|---|")
    for name, item in checks.items():
        if name == "all_passed":
            continue
        status = "PASS" if item["passed"] else "FAIL"
        exp = item["expected"]
        act = item["actual"]
        if isinstance(exp, str):
            lines.append(f"| {name} | `{exp}` | `{act}` | {status} |")
        elif isinstance(exp, int):
            lines.append(f"| {name} | {exp:,} | {act:,} | {status} |")
        else:
            lines.append(f"| {name} | {exp:.6f} | {act:.6f} | {status} |")
    lines.append("")
    lines.append(f"All checks passed: **{checks['all_passed']}**.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Capacity curve")
    lines.append("")
    lines.append(
        "| K | K frac | Policy | A: capacity-aware | A advantage | "
        "A 95% CI | B: H2 fair | B advantage | B 95% CI |"
    )
    lines.append("|---:|---:|---:|---:|---:|---|---:|---:|---|")
    for row in rows:
        a = row["comparator_a"]
        b = row["comparator_b"]
        lines.append(
            f"| {row['K']:,} | {row['K_frac']:.0%} | "
            f"{row['policy']['cost']:.6f} | {a['cost']:.6f} | "
            f"{_fmt_pct(a['advantage'])} | {_fmt_ci(a['ci_95'])} | "
            f"{b['cost']:.6f} | {_fmt_pct(b['advantage'])} | "
            f"{_fmt_ci(b['ci_95'])} |"
        )
    lines.append("")
    h2_policy = checks["policy_cost"]["actual"]
    lines.append(
        f"Reference: H2 policy cost without capacity is "
        f"**{h2_policy:.6f}**; the naive LGBM + 0.5 comparator costs "
        f"**{rows[0]['comparator_c_lgbm_05']['cost']:.6f}** and has no "
        "review action, so capacity does not affect it. It is reported for "
        "continuity only."
    )
    lines.append("")
    lines.append(
        "Reading the curve: comparator A is stronger at 1–5%; at 10% B is "
        "slightly stronger because its unconstrained band fits inside the "
        "capacity and A's 100-point grid is coarser. The primary endpoint "
        "is 2%, where A is the stronger test."
    )
    lines.append("")
    lines.append(
        "At 10%, capacity truncation slightly lowers the policy's realized "
        "cost (0.007256 vs 0.007289 unconstrained) because the review band "
        "is larger than K and the lowest-savings reviews are not "
        "realized-cost-beneficial. This is descriptive, not the primary "
        "endpoint."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Capacity-aware baseline tuning")
    lines.append("")
    lines.append(
        "| K frac | K_val | t_lo | t_hi | Validation cost | "
        "Validation review band | Reviewed |"
    )
    lines.append("|---:|---:|---:|---:|---:|---:|---:|")
    for frac in CAPACITY_FRACTIONS:
        t = result["tuned_comparator_a"][str(frac)]
        lines.append(
            f"| {frac:.0%} | {t['K_val']:,} | {t['t_lo']:.6f} | "
            f"{t['t_hi']:.6f} | {t['validation_cost']:.6f} | "
            f"{t['review_band_size']:,} | {t['reviewed_size']:,} |"
        )
    lines.append("")
    lines.append(
        "The H2 unconstrained fair baseline thresholds are "
        f"`t_lo = {result['comparator_b_thresholds']['t_lo']:.6f}` and "
        f"`t_hi = {result['comparator_b_thresholds']['t_hi']:.6f}`; they are "
        "frozen and capacity-capped at test."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    if verdict == "survived":
        lines.append(
            "The policy survives the capacity-aware fair-baseline test at "
            "K = 2% on the earlier H2 split. The result is an earlier-split "
            "sensitivity, not a delay manipulation: the two-month delay is "
            "not identified."
        )
    elif verdict == "conditional":
        lines.append(
            "The policy beats the H2 unconstrained fair baseline under "
            "capacity but does not clear the 5% threshold against the "
            "capacity-aware baseline. The claim is conditional."
        )
    else:
        lines.append(
            "The policy does not survive the capacity-aware fair-baseline "
            "test at K = 2% on the earlier H2 split."
        )
    lines.append("")
    conc = result["concentration"]
    share = conc["top1pct_share_of_positive_difference"]
    if share is not None:
        lines.append(
            f"The advantage is **tail-driven**: the top 1% of rows by "
            f"paired cost difference account for **{share:.1%}** of the "
            "positive difference."
        )
        lines.append("")
        positive_total = conc.get("positive_total")
        negative_total = conc.get("negative_total")
        if positive_total is not None and negative_total is not None:
            net = positive_total + negative_total
            lines.append(
                f"The positive differences total **{positive_total:.2f}**; "
                f"the negative differences total **{negative_total:.2f}**; "
                f"the net difference is **{net:.2f}** over "
                f"{result['test_rows']:,} applications "
                f"({net / result['test_rows']:.6f} per application). The "
                "policy is not uniformly better; the claim is about net cost."
            )
            lines.append("")
        frac = conc.get("top1pct_fraud_rate")
        overall_frac = conc.get("overall_fraud_rate")
        mean_amount = conc.get("top1pct_mean_amount")
        overall_amount = conc.get("overall_mean_amount")
        share_fraud = conc.get("top1pct_share_of_all_fraud")
        share_amount = conc.get("top1pct_share_of_total_amount")
        if frac is not None and overall_frac is not None:
            detail = (
                f"The top 1% are **{frac:.1%}** fraud (overall "
                f"{overall_frac:.1%}), with mean amount "
                f"**{mean_amount:.2f}** (overall {overall_amount:.2f})."
            )
            if share_fraud is not None:
                detail += f" They contain **{share_fraud:.1%}** of all fraud cases"
            if share_amount is not None:
                detail += f" and **{share_amount:.1%}** of total amount."
            lines.append(detail)
            lines.append("")
        lines.append(
            "This is a **tail-risk claim** about a small number of "
            "applications with large realized-cost differences, not a "
            "broad-based average-case improvement."
        )
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Limitations")
    lines.append("")
    lines.append(
        "1. **Delay not identified.** The H2 split uses the same rows and "
        "labels under one- and two-month delays. This is an earlier-split "
        "sensitivity, not a like-for-like delay comparison."
    )
    lines.append(
        "2. **Used test window.** The H2 test window (months 4–5) was "
        "already used; this is a pre-registered re-analysis."
    )
    lines.append(
        "3. **Single dataset and cost matrix.** BAF is a public synthetic "
        "account-opening benchmark; the cost matrix is an assumption."
    )
    lines.append(
        f"4. **Grid resolution.** The capacity-aware baseline uses "
        f"{result['grid_size']} quantile cut points."
    )
    lines.append(
        "5. **Tuning uncertainty.** The bootstrap does not re-tune the "
        "baseline thresholds."
    )
    lines.append(
        "6. **Temporal dependence.** The row bootstrap likely understates "
        "dependence; the month-stratified CI is a partial check."
    )
    lines.append(
        "7. **Comparator amendment.** The baseline capacity rule is the "
        "A1 rule from G1; the policy's H1 rule is unchanged."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Claim-ledger update")
    lines.append("")
    lines.append("| Claim | Status | Evidence |")
    lines.append("|---|---|---|")
    tail_note = (
        f"; top 1% = {share:.1%} of positive difference" if share is not None else ""
    )
    lines.append(
        "| Advantage at 2% capacity on the H2 earlier split | "
        f"Earlier-split sensitivity; {verdict} | This report; "
        f"{_fmt_pct(primary['comparator_a_advantage'])} "
        f"{_fmt_ci(primary['comparator_a_ci_95'])}{tail_note} |"
    )
    lines.append(
        "| Absolute top-1% tail | 25.6% fraud; higher-amount; 127.8% of net; "
        "rest net worse by 0.000559/row | `reports/v3/correction_audit.md` |"
    )
    lines.append(
        "| Two-month delay is identified | **Not claimed** | H2 uses the same "
        "rows and labels under one- and two-month delays |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Reproduction")
    lines.append("")
    lines.append("```bash")
    lines.append("python -m src.v3.g1b_delay --checks")
    lines.append("python -m src.v3.g1b_delay --run")
    lines.append("```")
    lines.append("")
    lines.append("The result JSON is `reports/v3/intermediate/g1b_delay.json`.")

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[g1b] Wrote {REPORT_PATH}")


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
        help="run only the H2 reproduction checks",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="run the checks and, if they pass, execute G1b",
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
    h2 = json.loads(H2_JSON.read_text(encoding="utf-8"))
    df = _apply_delay(pd.read_parquet(IN_PATH))
    train, val, test, censored = _split_2m(df)
    print(
        f"[g1b] split: train={len(train):,} val={len(val):,} "
        f"test={len(test):,} censored={len(censored):,}"
    )

    scores = {}
    for alg in ALGORITHMS:
        params = h2["per_algorithm_best"][alg]["config"]
        print(f"[g1b] fitting {alg} with H2-selected config {params} ...")
        model, pre, p_val, p_test = _fit_scores(alg, params, train, val, test)
        scores[alg] = {
            "model": model,
            "preprocessor": pre,
            "p_val": p_val,
            "p_test": p_test,
        }

    checks = pre_run_checks(
        h2, scores, train, val, test, costs, n_censored=len(censored)
    )
    _print_checks(checks)
    if not checks["all_passed"]:
        raise SystemExit(
            "[g1b] H2 reproduction checks failed. The fair comparison was not run."
        )
    if args.checks:
        return

    result = run_g1b(costs, h2, val, test, scores, checks)
    result["code_commit"] = _git_head()
    result["code_dirty"] = _git_dirty("src/v3/g1b_delay.py")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(f"[g1b] Wrote {OUT_JSON}")
    write_report(result)


if __name__ == "__main__":
    main()
