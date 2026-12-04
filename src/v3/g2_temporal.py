"""G2 — Temporal dependence audit of the G1a capacity result.

Pre-registration:
    docs/specialization/G2_temporal_dependence_preregistration.md

The audit recomputes the G1a per-row cost differences at 2% capacity and
compares the paired row bootstrap with a circular moving block bootstrap
within each month, a permutation null, and a month-cluster diagnostic.

Run:
    python -m src.v3.g2_temporal --checks
    python -m src.v3.g2_temporal --run
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from src.common import DATA_PROCESSED, REPORTS, SEED, load_costs
from src.evaluation.ablation import paired_bootstrap
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import actions_two_threshold
from src.policy.decide import choose_actions
from src.policy.decide_capacity import apply_capacity_to_actions
from src.v3.g1_capacity import _ci, apply_baseline_capacity

TEST_PATH = DATA_PROCESSED / "scored_test.parquet"
G1A_JSON = REPORTS / "v3" / "intermediate" / "g1a_capacity.json"
OUT_JSON = REPORTS / "v3" / "intermediate" / "g2_temporal.json"
REPORT_PATH = REPORTS / "v3" / "g2_temporal_dependence.md"

PRIMARY_FRACTION = 0.02
BLOCK_LENGTHS = (250, 500, 1_000, 2_275, 5_000)
N_BOOT = 2000
N_PERM = 1000
BOOT_SEED = SEED
ADVANTAGE_THRESHOLD = 0.05


def _block_sum(pref: np.ndarray, start: int, length: int, n: int) -> float:
    """Sum of a circular block of `length` rows starting at `start`."""
    if start + length <= n:
        return float(pref[start + length] - pref[start])
    first = float(pref[n] - pref[start])
    second = float(pref[(start + length) % n])
    return first + second


def _month_groups(months: np.ndarray) -> list[np.ndarray]:
    return [np.where(months == m)[0] for m in np.unique(months)]


def circular_block_advantages(
    d: np.ndarray,
    c_baseline: np.ndarray,
    months: np.ndarray,
    block_length: int,
    n_boot: int = N_BOOT,
    seed: int = BOOT_SEED,
) -> np.ndarray:
    """Circular moving block bootstrap of the relative advantage.

    Blocks are drawn within each month and concatenated, preserving the
    original month lengths. `block_length=1` is the month-stratified row
    bootstrap. A block length at or above the month length returns the
    month total, so the estimate collapses to the month-level mean.
    """
    if block_length < 1:
        raise ValueError("block_length must be >= 1")
    d = np.asarray(d, dtype=float)
    c_baseline = np.asarray(c_baseline, dtype=float)
    months = np.asarray(months)
    groups = _month_groups(months)
    pref_d = []
    pref_c = []
    sizes = []
    for g in groups:
        dg = d[g]
        cg = c_baseline[g]
        pref_d.append(np.concatenate([[0.0], np.cumsum(dg)]))
        pref_c.append(np.concatenate([[0.0], np.cumsum(cg)]))
        sizes.append(len(g))

    rng = np.random.default_rng(seed)
    out = np.empty(n_boot)
    for b in range(n_boot):
        sum_d = 0.0
        sum_c = 0.0
        for pd_, pc_, n in zip(pref_d, pref_c, sizes):
            n_blocks = math.ceil(n / block_length)
            starts = rng.integers(0, n, size=n_blocks)
            remaining = n
            for s in starts:
                take = min(block_length, remaining)
                sum_d += _block_sum(pd_, int(s), take, n)
                sum_c += _block_sum(pc_, int(s), take, n)
                remaining -= take
                if remaining == 0:
                    break
        out[b] = sum_d / sum_c if sum_c > 0 else 0.0
    return out


def block_variance_statistic(
    d: np.ndarray, months: np.ndarray, block_length: int
) -> float:
    """Weighted variance of non-overlapping block means, scaled to the mean.

    This is the statistic used in the permutation null. It measures how much
    block-level variation the observed ordering contains relative to a random
    ordering within each month.
    """
    d = np.asarray(d, dtype=float)
    months = np.asarray(months)
    n_total = len(d)
    groups = _month_groups(months)
    var_total = 0.0
    for g in groups:
        dg = d[g]
        n = len(dg)
        if block_length >= n:
            continue
        n_blocks = math.ceil(n / block_length)
        means = np.array(
            [
                dg[i * block_length : min((i + 1) * block_length, n)].mean()
                for i in range(n_blocks)
            ]
        )
        if len(means) < 2:
            continue
        var_m = float(np.var(means, ddof=1) / n_blocks)
        var_total += var_m * (n / n_total) ** 2
    return var_total


def permutation_p_value(
    d: np.ndarray,
    months: np.ndarray,
    block_length: int,
    n_perm: int = N_PERM,
    seed: int = BOOT_SEED,
) -> dict:
    """Within-month permutation test for block-level dependence."""
    d = np.asarray(d, dtype=float)
    months = np.asarray(months)
    observed = block_variance_statistic(d, months, block_length)
    rng = np.random.default_rng(seed)
    null = np.empty(n_perm)
    groups = _month_groups(months)
    for i in range(n_perm):
        permuted = d.copy()
        for g in groups:
            permuted[g] = rng.permutation(permuted[g])
        null[i] = block_variance_statistic(permuted, months, block_length)
    p = (float((null >= observed).sum()) + 1.0) / (n_perm + 1.0)
    return {
        "observed_variance": float(observed),
        "null_mean": float(null.mean()),
        "null_q95": float(np.quantile(null, 0.95)),
        "p_value": p,
    }


def autocorrelation_table(d: np.ndarray, months: np.ndarray) -> list[dict]:
    d = np.asarray(d, dtype=float)
    months = np.asarray(months)
    rows = []
    for m in np.unique(months):
        dm = d[months == m]
        for lag in (1, 10, 100, 1_000):
            if len(dm) <= lag + 1:
                corr = None
            else:
                corr = float(np.corrcoef(dm[:-lag], dm[lag:])[0, 1])
            rows.append({"month": int(m), "lag": int(lag), "autocorr": corr})
    return rows


def month_cluster_diagnostic(
    d: np.ndarray, c_baseline: np.ndarray, months: np.ndarray
) -> dict:
    d = np.asarray(d, dtype=float)
    c_baseline = np.asarray(c_baseline, dtype=float)
    months = np.asarray(months)
    per_month = []
    for m in np.unique(months):
        mask = months == m
        per_month.append(
            {
                "month": int(m),
                "n": int(mask.sum()),
                "mean_difference": float(d[mask].mean()),
                "mean_baseline_cost": float(c_baseline[mask].mean()),
                "advantage": float(d[mask].mean() / c_baseline[mask].mean()),
            }
        )
    # With two months there are only a few possible resamples; report the
    # range as a diagnostic, not a confidence interval.
    rng = np.random.default_rng(BOOT_SEED)
    advs = np.empty(N_BOOT)
    for i in range(N_BOOT):
        picks = rng.integers(0, len(per_month), size=len(per_month))
        idx = np.concatenate(
            [np.where(months == per_month[j]["month"])[0] for j in picks]
        )
        advs[i] = d[idx].mean() / c_baseline[idx].mean()
    return {
        "per_month": per_month,
        "resample_min": float(advs.min()),
        "resample_max": float(advs.max()),
        "note": "Two months; the month-cluster interval is not identified.",
    }


def load_g1a_inputs(costs: dict) -> dict:
    g1a = json.loads(G1A_JSON.read_text(encoding="utf-8"))
    primary = next(
        r for r in g1a["results"] if abs(float(r["K_frac"]) - PRIMARY_FRACTION) < 1e-12
    )
    t_lo = float(primary["comparator_a"]["t_lo"])
    t_hi = float(primary["comparator_a"]["t_hi"])
    K = int(primary["K"])

    df = pd.read_parquet(TEST_PATH)
    required = {
        "transaction_id",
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
    months = df["month"].to_numpy()

    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    baseline_actions = actions_two_threshold(p, t_lo, t_hi)
    baseline_capped = apply_baseline_capacity(baseline_actions, p, K)
    c_policy = realized_cost(policy_capped, y, costs, amounts=amounts)
    c_baseline = realized_cost(baseline_capped, y, costs, amounts=amounts)
    d = c_baseline - c_policy
    advantage = float(d.mean() / c_baseline.mean())

    # The G1a published CI uses the original row order. Preserve it for the
    # reproduction check; use transaction_id order only for the block audit.
    order = np.lexsort((df["transaction_id"].to_numpy(), months))

    return {
        "df": df,
        "g1a": g1a,
        "primary": primary,
        "t_lo": t_lo,
        "t_hi": t_hi,
        "K": K,
        "months": months,
        "c_policy": c_policy,
        "c_baseline": c_baseline,
        "d": d,
        "advantage": advantage,
        "order": order,
        "months_sorted": months[order],
        "c_policy_sorted": c_policy[order],
        "c_baseline_sorted": c_baseline[order],
        "d_sorted": d[order],
        "policy_counts": {
            "approve": int((policy_capped == "approve").sum()),
            "review": int((policy_capped == "review").sum()),
            "block": int((policy_capped == "block").sum()),
        },
        "baseline_counts": {
            "approve": int((baseline_capped == "approve").sum()),
            "review": int((baseline_capped == "review").sum()),
            "block": int((baseline_capped == "block").sum()),
        },
    }


def pre_run_checks(inputs: dict) -> dict:
    g1a = inputs["g1a"]
    primary = inputs["primary"]
    expected_adv = float(g1a["primary_endpoint"]["comparator_a_advantage"])
    expected_ci = [float(x) for x in g1a["primary_endpoint"]["comparator_a_ci_95"]]

    diffs, advs = paired_bootstrap(
        inputs["c_policy"],
        inputs["c_baseline"],
        n_boot=N_BOOT,
        seed=BOOT_SEED,
    )
    row_ci = _ci(advs)
    checks = {
        "point_estimate": {
            "expected": expected_adv,
            "actual": inputs["advantage"],
            "passed": abs(inputs["advantage"] - expected_adv) <= 1e-9,
        },
        "row_ci_lower": {
            "expected": expected_ci[0],
            "actual": row_ci[0],
            "passed": abs(row_ci[0] - expected_ci[0]) <= 1e-4,
        },
        "row_ci_upper": {
            "expected": expected_ci[1],
            "actual": row_ci[1],
            "passed": abs(row_ci[1] - expected_ci[1]) <= 1e-4,
        },
        "K": {
            "expected": int(primary["K"]),
            "actual": int(inputs["K"]),
            "passed": int(primary["K"]) == int(inputs["K"]),
        },
        "thresholds": {
            "expected": [
                float(primary["comparator_a"]["t_lo"]),
                float(primary["comparator_a"]["t_hi"]),
            ],
            "actual": [inputs["t_lo"], inputs["t_hi"]],
            "passed": (
                abs(inputs["t_lo"] - float(primary["comparator_a"]["t_lo"])) <= 1e-12
                and abs(inputs["t_hi"] - float(primary["comparator_a"]["t_hi"]))
                <= 1e-12
            ),
        },
    }
    checks["all_passed"] = all(
        v["passed"] for k, v in checks.items() if k != "all_passed"
    )
    checks["row_ci"] = row_ci
    checks["row_cost_difference_ci"] = _ci(diffs)
    return checks


def run_g2(inputs: dict, checks: dict) -> dict:
    d = inputs["d_sorted"]
    c_baseline = inputs["c_baseline_sorted"]
    months = inputs["months_sorted"]

    # The published G1a row CI is the reference; it was computed in the
    # original row order. The L=1 block bootstrap is the month-stratified
    # row bootstrap and is used only for the design-effect denominator.
    row_ci = checks["row_ci"]
    row_advs_l1 = circular_block_advantages(d, c_baseline, months, 1, N_BOOT, BOOT_SEED)

    block_results = []
    for L in BLOCK_LENGTHS:
        advs = circular_block_advantages(d, c_baseline, months, L)
        ci = _ci(advs)
        design_effect = float(np.var(advs, ddof=1) / np.var(row_advs_l1, ddof=1))
        perm = permutation_p_value(d, months, L)
        block_results.append(
            {
                "L": int(L),
                "ci_95": ci,
                "width": float(ci[1] - ci[0]),
                "design_effect": design_effect,
                "permutation": perm,
            }
        )

    widest = max(block_results, key=lambda r: r["width"])
    row_width = float(row_ci[1] - row_ci[0])
    lower_bounds = [r["ci_95"][0] for r in block_results]
    lower_range = float(max(lower_bounds) - min(lower_bounds))
    p_min = min(r["permutation"]["p_value"] for r in block_results)
    width_diff = widest["width"] - row_width

    if lower_range > ADVANTAGE_THRESHOLD:
        verdict = "not_identified"
        reason = (
            "The lower bound ranges by more than 5pp across the "
            "pre-registered block lengths; the dependence correction is not "
            "identified from two months."
        )
    elif widest["ci_95"][0] <= 0 or width_diff > ADVANTAGE_THRESHOLD:
        verdict = "fragile"
        reason = (
            "The widest block interval includes zero or is more than 5pp "
            "wider than the row interval. The claim is dependence-sensitive."
        )
    elif p_min > 0.05 and width_diff <= 0.01:
        verdict = "row_adequate"
        reason = (
            "The permutation null does not reject random within-month order, "
            "and the block intervals are close to the row interval. The row "
            "CI stands."
        )
    elif widest["ci_95"][0] > 0 and inputs["advantage"] >= ADVANTAGE_THRESHOLD:
        verdict = "robust"
        reason = (
            "There is some evidence of within-month dependence, but the "
            "widest pre-registered block interval excludes zero and the "
            "point estimate clears 5%."
        )
    else:
        verdict = "fragile"
        reason = (
            "The widest block interval includes zero or the point estimate is below 5%."
        )

    return {
        "experiment": "G2",
        "status": "executed",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "preregistration": (
            "docs/specialization/G2_temporal_dependence_preregistration.md"
        ),
        "test_rows": len(d),
        "months": [int(x) for x in np.unique(months)],
        "K": int(inputs["K"]),
        "thresholds": {"t_lo": inputs["t_lo"], "t_hi": inputs["t_hi"]},
        "point_estimate": float(inputs["advantage"]),
        "row_ci_95": row_ci,
        "row_cost_difference_ci_95": checks["row_cost_difference_ci"],
        "block_lengths": [int(L) for L in BLOCK_LENGTHS],
        "block_results": block_results,
        "widest": widest,
        "lower_bound_range": lower_range,
        "min_permutation_p": p_min,
        "month_cluster": month_cluster_diagnostic(d, c_baseline, months),
        "autocorrelation": autocorrelation_table(d, months),
        "verdict": verdict,
        "verdict_reason": reason,
        "pre_run_checks": checks,
    }


def _fmt_pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def _fmt_ci(ci: list[float]) -> str:
    return f"[{_fmt_pct(ci[0])}, {_fmt_pct(ci[1])}]"


def write_report(result: dict) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    checks = result["pre_run_checks"]
    verdict = result["verdict"]

    lines: list[str] = []
    lines.append("# G2 — Temporal Dependence Audit")
    lines.append("")
    lines.append("> **Status:** Executed pre-registered exploratory uncertainty audit")
    lines.append("> **Date:** 2026-12-04")
    lines.append(
        "> **Pre-registration:** "
        "[`docs/specialization/G2_temporal_dependence_preregistration.md`]"
        "(../../docs/specialization/G2_temporal_dependence_preregistration.md)"
    )
    lines.append(
        "> **Scope:** G1a only. G1b per-row artifacts are not saved; its "
        "temporal dependence remains unverified."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Verdict")
    lines.append("")
    lines.append(f"**{verdict.upper().replace('_', ' ')}.** {result['verdict_reason']}")
    lines.append("")
    lines.append("| Estimate | Value |")
    lines.append("|---|---:|")
    lines.append(f"| G1a point estimate | {_fmt_pct(result['point_estimate'])} |")
    lines.append(f"| G1a row-bootstrap 95% CI | {_fmt_ci(result['row_ci_95'])} |")
    widest = result["widest"]
    lines.append(
        f"| Widest block CI (L = {widest['L']:,}) | {_fmt_ci(widest['ci_95'])} |"
    )
    lines.append(f"| Widest block width | {_fmt_pct(widest['width'])} |")
    lines.append(f"| Minimum permutation p | {result['min_permutation_p']:.4f} |")
    lines.append("")
    lines.append(
        "The widest interval is a **robustness bound**, not a nominal 95% "
        "confidence interval: the block length is not identified from two "
        "months without day-level timestamps."
    )
    lines.append("")
    lines.append(
        "The block bootstrap is stratified by month; the G1a row bootstrap "
        "is global. Design effects below 1.0 are therefore expected and are "
        "not evidence of negative dependence. The permutation null is the "
        "direct test of within-month order dependence."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Pre-run checks")
    lines.append("")
    lines.append("| Check | Expected | Actual | Status |")
    lines.append("|---|---:|---:|---|")
    for name, item in checks.items():
        if name in ("all_passed", "row_ci", "row_cost_difference_ci"):
            continue
        status = "PASS" if item["passed"] else "FAIL"
        exp = item["expected"]
        act = item["actual"]
        if isinstance(exp, list):
            lines.append(f"| {name} | `{exp}` | `{act}` | {status} |")
        else:
            lines.append(f"| {name} | {exp} | {act} | {status} |")
    lines.append("")
    lines.append(f"All checks passed: **{checks['all_passed']}**.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Block-length sensitivity")
    lines.append("")
    lines.append("| L (rows) | 95% CI | Width | Design effect | Permutation p |")
    lines.append("|---:|---|---:|---:|---:|")
    for r in result["block_results"]:
        lines.append(
            f"| {r['L']:,} | {_fmt_ci(r['ci_95'])} | "
            f"{_fmt_pct(r['width'])} | {r['design_effect']:.3f} | "
            f"{r['permutation']['p_value']:.4f} |"
        )
    lines.append("")
    lines.append(
        f"Lower-bound range across the grid: "
        f"**{_fmt_pct(result['lower_bound_range'])}**. "
        "A range above 5pp is treated as not identified."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Month-cluster diagnostic")
    lines.append("")
    mc = result["month_cluster"]
    lines.append("| Month | n | Mean difference | Mean baseline cost | Advantage |")
    lines.append("|---:|---:|---:|---:|---:|")
    for row in mc["per_month"]:
        lines.append(
            f"| {row['month']} | {row['n']:,} | "
            f"{row['mean_difference']:.6f} | "
            f"{row['mean_baseline_cost']:.6f} | "
            f"{_fmt_pct(row['advantage'])} |"
        )
    lines.append("")
    lines.append(
        f"Month resample range: **[{_fmt_pct(mc['resample_min'])}, "
        f"{_fmt_pct(mc['resample_max'])}]**. {mc['note']}"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Autocorrelation of the per-row cost difference")
    lines.append("")
    lines.append("| Month | Lag 1 | Lag 10 | Lag 100 | Lag 1000 |")
    lines.append("|---:|---:|---:|---:|---:|")
    months = sorted({r["month"] for r in result["autocorrelation"]})
    for m in months:
        vals = {
            r["lag"]: r["autocorr"]
            for r in result["autocorrelation"]
            if r["month"] == m
        }
        cells = []
        for lag in (1, 10, 100, 1_000):
            v = vals.get(lag)
            cells.append("n/a" if v is None else f"{v:+.4f}")
        lines.append(f"| {m} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    if verdict == "row_adequate":
        lines.append(
            "The row interval stands. The permutation null does not reject "
            "random within-month order, and the block intervals are close to "
            "the row interval. This is evidence that within-month dependence "
            "is not materially narrowing the G1a interval."
        )
        lines.append("")
        lines.append(
            "This verdict applies to **within-month** dependence only. "
            "Between-month dependence is not identified from two clusters; "
            "the month-cluster range is diagnostic, not a confidence interval."
        )
    elif verdict == "robust":
        lines.append(
            "The claim survives the pre-registered dependence grid: the "
            "widest block interval excludes zero and the point estimate "
            "clears 5%. The row interval is somewhat optimistic, but the "
            "substantive conclusion is unchanged."
        )
    elif verdict == "fragile":
        lines.append(
            "The claim is dependence-sensitive: the widest block interval "
            "includes zero or is materially wider than the row interval. The "
            "G1a result should be reported as a point estimate with a "
            "temporal-dependence caveat, not as a robust interval."
        )
    else:
        lines.append(
            "The dependence correction is **not identified** from two months "
            "without day-level timestamps. The lower bound ranges across the "
            "pre-registered grid by more than 5pp. Report the range and the "
            "row interval; do not select a favorable block length."
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Limitations")
    lines.append("")
    lines.append(
        "1. **Only two months.** The month-cluster interval is not "
        "identified; the within-month block bootstrap does not capture "
        "between-month dependence."
    )
    lines.append(
        "2. **No day-level timestamps.** Block length is in rows, not "
        "calendar time; the grid is a robustness check, not an estimate of "
        "the true autocorrelation length."
    )
    lines.append(
        "3. **Stationarity assumption.** The circular block bootstrap "
        "assumes approximate stationarity within a month; fraud campaigns "
        "may not be stationary."
    )
    lines.append(
        "4. **Used test window.** G2 is an exploratory re-analysis of the "
        "G1a test window, not an independent confirmation."
    )
    lines.append(
        "5. **G1b not tested.** Its per-row cost artifacts are not saved; "
        "the 2-month result's temporal dependence remains unverified."
    )
    lines.append(
        "6. **No causal claim.** G2 is an uncertainty audit, not an "
        "identification strategy."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Claim-ledger update")
    lines.append("")
    lines.append("| Claim | Status | Evidence |")
    lines.append("|---|---|---|")
    if verdict == "row_adequate":
        status = (
            "Row CI stands for within-month dependence; between-month not identified"
        )
    elif verdict == "robust":
        status = "Robust across the pre-registered block grid"
    elif verdict == "fragile":
        status = "Dependence-sensitive; downgrade to point estimate"
    else:
        status = "Not identified from two months; report the range"
    lines.append(
        f"| G1a 16.55% advantage under temporal dependence | {status} | This report |"
    )
    lines.append(
        "| G1b temporal dependence | **Not tested** | Per-row artifacts not saved |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Reproduction")
    lines.append("")
    lines.append("```bash")
    lines.append("python -m src.v3.g2_temporal --checks")
    lines.append("python -m src.v3.g2_temporal --run")
    lines.append("```")
    lines.append("")
    lines.append("The result JSON is `reports/v3/intermediate/g2_temporal.json`.")

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[g2] Wrote {REPORT_PATH}")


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
        help="run only the G1a reproduction checks",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="run the checks and, if they pass, execute G2",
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
    inputs = load_g1a_inputs(costs)
    checks = pre_run_checks(inputs)
    print("[g2] G1a reproduction checks")
    for name, item in checks.items():
        if name in ("all_passed", "row_ci", "row_cost_difference_ci"):
            continue
        status = "PASS" if item["passed"] else "FAIL"
        print(
            f"  {status}  {name}: expected={item['expected']} actual={item['actual']}"
        )
    print(f"[g2] All checks passed: {checks['all_passed']}")
    if not checks["all_passed"]:
        raise SystemExit(
            "[g2] G1a reproduction checks failed. The dependence audit was not run."
        )
    if args.checks:
        return

    result = run_g2(inputs, checks)
    result["code_commit"] = _git_head()
    result["code_dirty"] = _git_dirty("src/v3/g2_temporal.py")
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(f"[g2] Wrote {OUT_JSON}")
    write_report(result)


if __name__ == "__main__":
    main()
