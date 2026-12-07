"""G4 — Selective-label bias scoping.

Pre-registration:
    docs/specialization/G4_selective_labels_preregistration.md

The frozen G1a test window is used to simulate an incumbent review process:
labels are observed with known action- and risk-dependent propensities. Naive
observed-only, IPW, and AIPW estimates are compared with the full-label truth.

Run: python -m src.v3.g4_selective_labels
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

from src.common import DATA_PROCESSED, REPORTS, load_costs
from src.common import SEED as DEFAULT_SEED
from src.evaluation.backtest import realized_cost
from src.evaluation.baselines import actions_two_threshold, score_validation
from src.policy.decide import choose_actions
from src.policy.decide_capacity import apply_capacity_to_actions
from src.v3.g1_capacity import apply_baseline_capacity

TEST_PATH = DATA_PROCESSED / "scored_test.parquet"
G1A_JSON = REPORTS / "v3" / "intermediate" / "g1a_capacity.json"
OUT_JSON = REPORTS / "v3" / "intermediate" / "g4_selective_labels.json"
REPORT_PATH = REPORTS / "v3" / "g4_selective_labels.md"

PRIMARY_FRACTION = 0.02
K = 4_550
N_REP = 100
BOOT_SEED = DEFAULT_SEED
HIGH_RISK_Q = 0.90
PROP_CLIP = (0.01, 0.95)
BIAS_THRESHOLD = 0.05

SCENARIOS = {
    "S1_action_mixed": {
        "label": "Action-mixed",
        "base": {"review": 0.90, "block": 0.60, "approve": 0.20},
        "high_risk_add": 0.0,
        "low_risk_review_add": 0.0,
    },
    "S2_risk_mixed": {
        "label": "Risk-mixed",
        "base": {"review": 0.60, "block": 0.60, "approve": 0.60},
        "high_risk_add": 0.20,
        "low_risk_review_add": 0.0,
    },
    "S3_review_heavy": {
        "label": "Review-heavy",
        "base": {"review": 0.95, "block": 0.30, "approve": 0.05},
        "high_risk_add": 0.0,
        "low_risk_review_add": 0.0,
    },
    "S4_compound": {
        "label": "Compound",
        "base": {"review": 0.90, "block": 0.50, "approve": 0.10},
        "high_risk_add": 0.05,
        "low_risk_review_add": -0.10,
    },
}


def _git_head() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None


def load_inputs(costs: dict) -> dict:
    g1a = json.loads(G1A_JSON.read_text(encoding="utf-8"))
    primary = next(
        r for r in g1a["results"] if abs(float(r["K_frac"]) - PRIMARY_FRACTION) < 1e-12
    )
    t_lo = float(primary["comparator_a"]["t_lo"])
    t_hi = float(primary["comparator_a"]["t_hi"])

    df = pd.read_parquet(TEST_PATH)
    p = df["p_fraud"].to_numpy()
    y = df["fraud_bool"].to_numpy()
    amounts = df["amount_proxy"].to_numpy()

    incumbent_actions, _, _ = choose_actions(p, costs, amounts)
    policy_actions, _, (c_app, c_rev, c_blk) = choose_actions(p, costs, amounts)
    policy_capped = apply_capacity_to_actions(policy_actions, c_app, c_rev, c_blk, K)
    baseline_actions = actions_two_threshold(p, t_lo, t_hi)
    baseline_capped = apply_baseline_capacity(baseline_actions, p, K)

    c_policy = realized_cost(policy_capped, y, costs, amounts=amounts)
    c_baseline = realized_cost(baseline_capped, y, costs, amounts=amounts)
    truth = float((c_baseline.mean() - c_policy.mean()) / c_baseline.mean())

    val = score_validation()
    p_val = val["p_fraud"].to_numpy()
    risk_threshold = float(np.quantile(p_val, HIGH_RISK_Q))
    high_risk = p >= risk_threshold

    return {
        "p": p,
        "y": y,
        "amounts": amounts,
        "incumbent_actions": incumbent_actions,
        "policy_actions": policy_capped,
        "baseline_actions": baseline_capped,
        "c_policy": c_policy,
        "c_baseline": c_baseline,
        "truth": truth,
        "risk_threshold": risk_threshold,
        "high_risk": high_risk,
        "costs": costs,
    }


def pre_run_checks(inputs: dict) -> dict:
    checks = {
        "policy_cost": {
            "expected": 0.009923,
            "actual": float(inputs["c_policy"].mean()),
            "passed": bool(abs(inputs["c_policy"].mean() - 0.009923) <= 1e-6),
        },
        "baseline_cost": {
            "expected": 0.011891,
            "actual": float(inputs["c_baseline"].mean()),
            "passed": bool(abs(inputs["c_baseline"].mean() - 0.011891) <= 1e-6),
        },
        "truth": {
            "expected": 0.16550517043327614,
            "actual": inputs["truth"],
            "passed": bool(abs(inputs["truth"] - 0.16550517043327614) <= 1e-9),
        },
    }
    # Null observation: all rows observed with propensity 1 returns the truth.
    n = len(inputs["p"])
    ones = np.ones(n, dtype=int)
    e = np.ones(n, dtype=float)
    est = estimators(inputs, ones, e)
    checks["null_observation"] = {
        "expected": inputs["truth"],
        "actual": est["naive"]["advantage"],
        "passed": bool(abs(est["naive"]["advantage"] - inputs["truth"]) <= 1e-12),
    }
    checks["all_passed"] = all(
        bool(v["passed"]) for k, v in checks.items() if k != "all_passed"
    )
    return checks


def propensity(inputs: dict, scenario: dict) -> np.ndarray:
    base = np.array(
        [scenario["base"][a] for a in inputs["incumbent_actions"]],
        dtype=float,
    )
    high = inputs["high_risk"]
    base = base + scenario["high_risk_add"] * high
    low_review = (~high) & (inputs["incumbent_actions"] == "review")
    base = base + scenario["low_risk_review_add"] * low_review
    return np.clip(base, PROP_CLIP[0], PROP_CLIP[1])


def _mu_for_actions(
    actions: np.ndarray,
    p_hat: np.ndarray,
    amounts: np.ndarray,
    costs: dict,
) -> np.ndarray:
    rate = float(costs["fraud_loss_rate"])
    rc = float(costs["review_cost"])
    rfl = float(costs["residual_fraud_loss"])
    fp = float(costs["false_positive_cost"])
    mu = np.empty(len(actions), dtype=float)
    approve = actions == "approve"
    review = actions == "review"
    block = actions == "block"
    mu[approve] = p_hat[approve] * amounts[approve] * rate
    mu[review] = rc + p_hat[review] * rfl
    mu[block] = (1.0 - p_hat[block]) * fp
    return mu


def _aipw_cost(
    c_observed: np.ndarray,
    mu: np.ndarray,
    observed: np.ndarray,
    e: np.ndarray,
) -> float:
    correction = np.where(observed == 1, (c_observed - mu) / e, 0.0)
    return float(mu.mean() + correction.mean())


def estimators(inputs: dict, observed: np.ndarray, e: np.ndarray) -> dict:
    c_policy = inputs["c_policy"]
    c_baseline = inputs["c_baseline"]
    mask = observed == 1

    cp_naive = float(c_policy[mask].mean())
    cb_naive = float(c_baseline[mask].mean())
    adv_naive = float((cb_naive - cp_naive) / cb_naive)

    w = observed / e
    cp_ipw = float(np.sum(w * c_policy) / np.sum(w))
    cb_ipw = float(np.sum(w * c_baseline) / np.sum(w))
    adv_ipw = float((cb_ipw - cp_ipw) / cb_ipw)

    features = np.column_stack([inputs["p"], np.log1p(inputs["amounts"])])
    model = LogisticRegression(max_iter=1000)
    model.fit(features[mask], inputs["y"][mask])
    p_hat = model.predict_proba(features)[:, 1]
    mu_policy = _mu_for_actions(
        inputs["policy_actions"], p_hat, inputs["amounts"], inputs["costs"]
    )
    mu_baseline = _mu_for_actions(
        inputs["baseline_actions"], p_hat, inputs["amounts"], inputs["costs"]
    )
    cp_aipw = _aipw_cost(c_policy, mu_policy, observed, e)
    cb_aipw = _aipw_cost(c_baseline, mu_baseline, observed, e)
    adv_aipw = float((cb_aipw - cp_aipw) / cb_aipw)

    return {
        "naive": {"advantage": adv_naive, "observed_share": float(mask.mean())},
        "ipw": {"advantage": adv_ipw},
        "aipw": {"advantage": adv_aipw},
    }


def summarize(estimates: list[dict], truth: float) -> dict:
    out = {}
    for key in ("naive", "ipw", "aipw"):
        vals = np.array([x[key]["advantage"] for x in estimates])
        mean = float(vals.mean())
        bias = mean - truth
        out[key] = {
            "mean": mean,
            "bias": float(bias),
            "relative_bias": float(bias / truth),
            "rmse": float(np.sqrt(np.mean((vals - truth) ** 2))),
            "sd": float(vals.std(ddof=1)),
            "min": float(vals.min()),
            "max": float(vals.max()),
        }
    out["observed_share"] = float(
        np.mean([x["naive"]["observed_share"] for x in estimates])
    )
    return out


def run_g4(inputs: dict) -> dict:
    scenario_results = {}
    rng = np.random.default_rng(BOOT_SEED)
    for key, scenario in SCENARIOS.items():
        e = propensity(inputs, scenario)
        estimates = []
        for _ in range(N_REP):
            observed = rng.binomial(1, e)
            estimates.append(estimators(inputs, observed, e))
        scenario_results[key] = {
            "label": scenario["label"],
            "propensity_min": float(e.min()),
            "propensity_max": float(e.max()),
            "summary": summarize(estimates, inputs["truth"]),
        }
        print(
            f"[g4] {scenario['label']}: naive "
            f"{100 * scenario_results[key]['summary']['naive']['mean']:.2f}%, "
            f"IPW {100 * scenario_results[key]['summary']['ipw']['mean']:.2f}%, "
            f"AIPW {100 * scenario_results[key]['summary']['aipw']['mean']:.2f}%"
        )

    corrected = []
    for key, result in scenario_results.items():
        summary = result["summary"]
        corrected.append(
            min(
                abs(summary["ipw"]["relative_bias"]),
                abs(summary["aipw"]["relative_bias"]),
            )
        )
    max_corrected_bias = float(max(corrected))
    worst_corrected_bias = float(
        max(
            max(
                abs(result["summary"]["ipw"]["relative_bias"]),
                abs(result["summary"]["aipw"]["relative_bias"]),
            )
            for result in scenario_results.values()
        )
    )

    s3 = scenario_results["S3_review_heavy"]["summary"]
    naive_abs = abs(s3["naive"]["relative_bias"])
    best_abs = min(
        abs(s3["ipw"]["relative_bias"]),
        abs(s3["aipw"]["relative_bias"]),
    )
    reduction = 1.0 - (best_abs / naive_abs) if naive_abs > 0 else 0.0

    if max_corrected_bias <= BIAS_THRESHOLD and reduction >= 0.5:
        preregistered_verdict = "selection_correctable"
        preregistered_reason = (
            "The best corrected estimator is within 5% relative bias in every "
            "scenario, and the naive bias is reduced by at least half in the "
            "review-heavy scenario."
        )
    else:
        preregistered_verdict = "not_identified"
        preregistered_reason = (
            "The best corrected estimator exceeds 5% relative bias in at least "
            "one scenario. The G1a estimate is a full-label benchmark result, "
            "not an operational estimate under selective labels."
        )

    if worst_corrected_bias <= BIAS_THRESHOLD:
        verdict = "known_propensity_identity"
        reason = (
            "The worst corrected estimator is within 5% relative bias, but "
            "with known propensities and positivity IPW is design-unbiased and "
            "AIPW is consistent; recovery is an identity, not a real-queue "
            "validation."
        )
    else:
        verdict = "not_identified"
        reason = (
            "The worst corrected estimator exceeds 5% relative bias in at "
            "least one scenario. The G1a estimate is a full-label benchmark "
            "result, not an operational estimate under selective labels."
        )

    return {
        "experiment": "G4 selective-label scoping",
        "status": "executed pre-registered simulation",
        "generated_at": datetime.now(timezone.utc).isoformat(),  # noqa: UP017
        "preregistration": (
            "docs/specialization/G4_selective_labels_preregistration.md"
        ),
        "test_rows": len(inputs["p"]),
        "K": K,
        "replicates": N_REP,
        "seed": BOOT_SEED,
        "risk_threshold": inputs["risk_threshold"],
        "high_risk_quantile": HIGH_RISK_Q,
        "truth": inputs["truth"],
        "scenarios": scenario_results,
        "max_corrected_relative_bias": max_corrected_bias,
        "worst_corrected_relative_bias": worst_corrected_bias,
        "naive_bias_reduction_review_heavy": float(reduction),
        "preregistered_verdict": preregistered_verdict,
        "preregistered_verdict_reason": preregistered_reason,
        "verdict": verdict,
        "verdict_reason": reason,
        "corrected_interpretation": "known_propensity_identity",
        "correction_note": (
            "Under known propensities and positivity, IPW is design-unbiased "
            "and AIPW is consistent; the recovery is an identity, not a "
            "real-queue validation. The worst corrected relative bias is "
            f"{100 * worst_corrected_bias:.2f}%."
        ),
        "code_commit": _git_head(),
    }


def _fmt_pct(x: float) -> str:
    return f"{100.0 * x:.2f}%"


def write_report(result: dict, checks: dict) -> None:
    lines: list[str] = []
    lines.append("# G4 — Selective-Label Bias Scoping")
    lines.append("")
    lines.append(
        "> **Status:** Executed pre-registered simulation. Exploratory "
        "re-analysis of the G1a window."
    )
    lines.append("> **Date:** 2026-12-05; corrected 2026-12-07")
    lines.append(
        "> **Pre-registration:** "
        "[`docs/specialization/G4_selective_labels_preregistration.md`]"
        "(../../docs/specialization/G4_selective_labels_preregistration.md)"
    )
    lines.append("")
    lines.append(
        "> **CORRECTION 2026-12-07.** Under **known** propensities and "
        "positivity, IPW is design-unbiased and AIPW is consistent; the recovery "
        "is an **identity**, not an empirical test of a real correction. The "
        "empirical contribution is the naive bias magnitude. The worst corrected "
        f"relative bias is **{_fmt_pct(result['worst_corrected_relative_bias'])}**. "
        "Real-queue validity is **not established**. See "
        "[`correction_audit.md`](correction_audit.md)."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Verdict")
    lines.append("")
    lines.append(
        f"**Pre-registered verdict (best-of-two rule): "
        f"{result['preregistered_verdict'].upper().replace('_', ' ')}.** "
        f"{result['preregistered_verdict_reason']}"
    )
    lines.append("")
    lines.append(
        f"**Corrected interpretation: "
        f"{result['corrected_interpretation'].upper().replace('_', ' ')}.** "
        f"{result['correction_note']}"
    )
    lines.append("")
    lines.append(
        f"Full-label truth: **{_fmt_pct(result['truth'])}**. "
        f"Maximum best-corrected relative bias: "
        f"**{_fmt_pct(result['max_corrected_relative_bias'])}**; worst corrected "
        f"relative bias: **{_fmt_pct(result['worst_corrected_relative_bias'])}**."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Pre-run checks")
    lines.append("")
    lines.append("| Check | Expected | Actual | Status |")
    lines.append("|---|---:|---:|---|")
    for name, item in checks.items():
        if name == "all_passed":
            continue
        lines.append(
            f"| {name} | {item['expected']:.6f} | {item['actual']:.6f} | "
            f"{'PASS' if item['passed'] else 'FAIL'} |"
        )
    lines.append("")
    lines.append(f"All checks passed: **{checks['all_passed']}**.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Scenarios and estimates")
    lines.append("")
    lines.append(
        "| Scenario | Observed share | Naive | Naive bias | IPW | IPW bias | "
        "AIPW | AIPW bias |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for scenario in result["scenarios"].values():
        s = scenario["summary"]
        lines.append(
            f"| {scenario['label']} | {_fmt_pct(s['observed_share'])} | "
            f"{_fmt_pct(s['naive']['mean'])} | "
            f"{100 * s['naive']['bias']:.2f}pp | "
            f"{_fmt_pct(s['ipw']['mean'])} | "
            f"{100 * s['ipw']['bias']:.2f}pp | "
            f"{_fmt_pct(s['aipw']['mean'])} | "
            f"{100 * s['aipw']['bias']:.2f}pp |"
        )
    lines.append("")
    lines.append(
        "Bias is the mean estimate minus the full-label truth. Positive means "
        "the estimator is optimistic; negative means pessimistic."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    if result["preregistered_verdict"] == "selection_correctable":
        lines.append(
            "Under the pre-registered observation mechanisms, inverse "
            "propensity weighting and AIPW reduce the selection bias below the "
            "5% threshold. With **known** propensities and positivity, this "
            "recovery is an **identity** (IPW is design-unbiased; AIPW is "
            "consistent); it is not evidence that a real review queue has known "
            "propensities, correct overlap, or a correctly specified outcome "
            "model. The empirical result is the direction and magnitude of the "
            "**naive** bias."
        )
    else:
        lines.append(
            "The corrected estimators do not bring the bias below 5% in every "
            "scenario. The G1a 16.55% estimate is therefore a **full-label "
            "benchmark result**, not an operational estimate under selective "
            "labels. The naive observed-only estimate is directionally "
            "optimistic or pessimistic depending on the scenario; the correction "
            "reduces but does not eliminate the bias."
        )
    lines.append("")
    lines.append(
        "The selection problem is structural: the observed set is chosen by "
        "the incumbent review process, and the candidate and baseline action "
        "distributions differ on that set. A real deployment needs logged "
        "review decisions, estimated propensities with overlap diagnostics, and "
        "a selective-label estimator before the claim can be called "
        "operational."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Limitations")
    lines.append("")
    lines.append(
        "1. **Simulation, not a real queue.** The propensities are known by "
        "construction; a real system must estimate them."
    )
    lines.append(
        "2. **One incumbent.** The observation mechanism uses the unconstrained "
        "V1 policy; another incumbent would produce a different selected sample."
    )
    lines.append("3. **Simple outcome model.** AIPW uses `p_fraud` and amount only.")
    lines.append(
        "4. **No unobserved confounding.** The simulation assumes the "
        "propensity model is correct."
    )
    lines.append(
        "5. **Used test window.** G4 is an exploratory re-analysis, not an "
        "independent confirmation."
    )
    lines.append(
        "6. **No production claim.** A correctable simulation does not establish "
        "operational validity."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Claim-ledger update")
    lines.append("")
    lines.append("| Claim | Status | Evidence |")
    lines.append("|---|---|---|")
    lines.append(
        "| G1a 16.55% under selective labels | Known-propensity identity; "
        "naive bias only; real queue not established | This report |"
    )
    lines.append(
        "| Selective-label validity | Not established in a real queue | "
        "Simulation only; propensity logs required |"
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Reproduction")
    lines.append("")
    lines.append("```bash")
    lines.append("python -m src.v3.g4_selective_labels")
    lines.append("```")
    lines.append("")
    lines.append(
        "The result JSON is `reports/v3/intermediate/g4_selective_labels.json`."
    )

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[g4] wrote {REPORT_PATH}")


def main() -> None:
    costs = load_costs()
    inputs = load_inputs(costs)
    checks = pre_run_checks(inputs)
    print("[g4] pre-run checks")
    for name, item in checks.items():
        if name == "all_passed":
            continue
        print(
            f"  {'PASS' if item['passed'] else 'FAIL'}  {name}: "
            f"expected={item['expected']} actual={item['actual']}"
        )
    if not checks["all_passed"]:
        raise SystemExit("[g4] pre-run checks failed")
    result = run_g4(inputs)
    result["pre_run_checks"] = checks
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"[g4] wrote {OUT_JSON}")
    write_report(result, checks)


if __name__ == "__main__":
    main()
