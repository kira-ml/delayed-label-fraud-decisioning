# DISCARDED ? G1 Design Check 1 (Not a Result)

> **DISCARDED DESIGN-CHECK ARTIFACT.** The comparator applied the policy's
> savings rule to the threshold baseline and degenerated into an argmin policy.
> It was replaced by Amendment A1 before the final run. Do not cite the verdict
> below.

# G1 — Fair-Baseline Stress Test

> **Status:** Executed pre-registered re-analysis
> **Date:** 2026-12-04
> **Pre-registration:** [`docs/specialization/G1_fair_baseline_preregistration.md`](../../docs/specialization/G1_fair_baseline_preregistration.md)
> **Scope:** Capacity only (G1a). The 2-month delay test (G1b) is conditional on G1a surviving.

---

## Verdict

**KILLED.** The policy's advantage over the capacity-aware fair baseline is below 5% or its 95% CI includes zero at K = 2%.

| Primary endpoint (K = 2%) | Value |
|---|---:|
| Policy cost per application | 0.009923 |
| Capacity-aware fair baseline cost | 0.009923 |
| Advantage vs capacity-aware baseline | 0.00% |
| 95% CI (paired bootstrap) | [0.00%, 0.00%] |
| Frozen V2.1 baseline cost | 0.009945 |
| Advantage vs frozen V2.1 baseline | 0.22% |
| 95% CI (frozen V2.1) | [-0.31%, 0.86%] |

The primary claim is the **capacity-aware** comparison. The frozen V2.1 comparison is supporting evidence and cannot rescue a failed primary endpoint.

---

## Pre-run reproduction checks

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| v1_policy_cost | 0.007491 | 0.007491 | PASS |
| v1_action_counts | `{'approve': 205395, 'review': 21371, 'block': 725}` | `{'approve': 205395, 'review': 21371, 'block': 725}` | PASS |
| v2_1_fair_two_cost | 0.009640 | 0.009640 | PASS |
| v2_1_fair_two_advantage | 0.222892 | 0.222892 | PASS |
| h1_k2_cost | 0.009923 | 0.009923 | PASS |
| h1_k2_advantage | 0.442472 | 0.442472 | PASS |
| lgbm_05_cost | 0.017798 | 0.017798 | PASS |

All checks passed: **True**.

---

## Capacity curve

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: frozen V2.1 | B advantage | B 95% CI |
|---:|---:|---:|---:|---:|---|---:|---:|---|
| 2,275 | 1% | 0.010344 | 0.010344 | 0.00% | [0.00%, 0.00%] | 0.010351 | 0.07% | [-0.11%, 0.40%] |
| 4,550 | 2% | 0.009923 | 0.009923 | 0.00% | [0.00%, 0.00%] | 0.009945 | 0.22% | [-0.31%, 0.86%] |
| 11,375 | 5% | 0.008346 | 0.008346 | 0.00% | [0.00%, 0.00%] | 0.009057 | 7.86% | [5.35%, 10.21%] |
| 22,750 | 10% | 0.007491 | 0.007480 | -0.15% | [-1.05%, 0.65%] | 0.009640 | 22.29% | [19.71%, 24.95%] |

Reference: unconstrained policy cost **0.007491**. The naive LGBM + 0.5 comparator costs **0.017798** and has no review action, so capacity does not affect it. It is reported for continuity only.

---

## Capacity-aware baseline tuning

| K frac | K_val | t_lo | t_hi | Validation cost | Validation review band |
|---:|---:|---:|---:|---:|---:|
| 1% | 2,787 | 0.000216 | 0.771187 | 0.000200 | 272,998 |
| 2% | 5,573 | 0.000216 | 0.771187 | 0.000400 | 272,998 |
| 5% | 13,932 | 0.000216 | 0.771187 | 0.001000 | 272,998 |
| 10% | 27,863 | 0.000216 | 0.771187 | 0.002000 | 272,998 |

The baseline thresholds are selected on the validation window under the same capacity fraction, then frozen and applied to the test window. The policy is not tuned.

---

## Interpretation

The policy does not survive the capacity-aware fair-baseline test at K = 2%. The V2.1 advantage is bounded by the capacity regime; report the capacity at which it breaks rather than re-tuning the policy to recover it.

The unconstrained advantage was 22.29%. The capacity curve shows the price of finite review; the frozen V2.1 column isolates the capacity effect from the effect of re-tuning the baseline.

### Concentration diagnostic

No positive paired cost difference; the diagnostic is not informative.

---

## Limitations

1. **Used test window.** G1a re-analyzes the V1 test window; it is not an independent out-of-sample confirmation.
2. **Single dataset and cost matrix.** BAF is a public synthetic account-opening benchmark; the cost matrix is an assumption.
3. **Grid resolution.** The capacity-aware baseline uses 100 quantile cut points. A finer grid could find a better baseline.
4. **Tuning uncertainty.** The bootstrap does not re-tune the baseline thresholds.
5. **Temporal dependence.** The row bootstrap likely understates dependence; the month-stratified CI is a partial check.
6. **G1b is a separate conditional run.** The 2-month delay test is not part of G1a.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| Policy beats the best fair baseline by 22.29% (unconstrained) | Unchanged | `reports/ablation.md` |
| Advantage at 2% capacity vs the capacity-aware fair baseline | Killed | This report; 0.00% [0.00%, 0.00%] |
| V2 H1/H2 are about LGBM + 0.5, not the fair baseline | Confirmed | `docs/decision_reliability_charter.md` R6 |

**No headline change yet.** The README and charter are updated only after this report is reviewed.

---

## Reproduction

```bash
python -m src.v3.g1_capacity --checks
python -m src.v3.g1_capacity --run
```

The result JSON is `reports/v3/intermediate/g1a_capacity.json`.
