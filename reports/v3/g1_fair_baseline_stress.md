# G1 — Fair-Baseline Stress Test


> **Historical body.** The tables and tail paragraph below are the frozen original run. The tail paragraph uses the signed definition; the corrected absolute decomposition is in [`correction_audit.md`](correction_audit.md).

> **CORRECTED 2026-12-07.** See [`correction_audit.md`](correction_audit.md).
> The headline concentration figure used the **signed** top 1%; the
> pre-registration specifies the **absolute** top 1%. The signed tail is 11.1%
> fraud and lower-amount; the absolute tail is 24.1% fraud and higher-amount.
> The net advantage reverses outside the tail by 0.000141/application under the
> absolute definition. The A1 comparator was adopted after the original
> pre-registered comparator produced a null design check; the final result is
> **post-design-check exploratory**, not confirmatory. The original comparator
> gave 0.00% at 1%, 2%, and 5%; a capacity-filling test-tuned diagnostic gives
> 11.27%.
>
> **Status:** Executed pre-registered exploratory re-analysis (Amendment A1; V1 test window reused)
> **Date:** 2026-12-04
> **Pre-registration:** [`docs/specialization/G1_fair_baseline_preregistration.md`](../../docs/specialization/G1_fair_baseline_preregistration.md)
> **Scope:** Capacity only (G1a). The 2-month delay test (G1b) is conditional on G1a surviving.
> **G1b:** executed; see [`g1b_delay.md`](g1b_delay.md).
> **Post-hoc null:** see [`g1a_null_test.md`](g1a_null_test.md).

---

## Verdict

**SURVIVED.** The policy's advantage over the capacity-aware fair baseline is at least 5% at K = 2%, and the 95% CI excludes zero.

| Primary endpoint (K = 2%) | Value |
|---|---:|
| Policy cost per application | 0.009923 |
| Capacity-aware fair baseline cost | 0.011891 |
| Advantage vs capacity-aware baseline | 16.55% |
| 95% CI (paired bootstrap) | [14.09%, 19.10%] |
| Frozen V2.1 baseline cost | 0.012949 |
| Advantage vs frozen V2.1 baseline | 23.37% |
| 95% CI (frozen V2.1) | [20.89%, 25.93%] |

**Primary endpoint uncertainty.**

| Comparator | Advantage | 95% row CI | 95% month-stratified CI |
|---|---:|---|---|
| A: capacity-aware | 16.55% | [14.09%, 19.10%] | [14.12%, 18.95%] |
| B: frozen V2.1 | 23.37% | [20.89%, 25.93%] | [20.75%, 25.84%] |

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

## Design amendment A1

The first design check applied the policy's savings rule to the threshold baseline. It selected a band covering **272,998 of 278,627** validation rows and a validation cost equal to `K × review_cost`, and its test cost equaled the policy's at 1%, 2%, and 5% capacity. That comparator was not a threshold rule; the overflow rule let it mimic the policy.

Amendment A1 changes the baseline capacity rule to **highest-p K in the review band, overflow approved**. The policy's H1 savings rule is unchanged, so the 44.25% reproduction check still applies. The design-check artifacts are preserved under `reports/v3/` and are **not** a result. The amendment is a construct-validity correction, recorded before this final run.

---

## Capacity curve

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: frozen V2.1 | B advantage | B 95% CI |
|---:|---:|---:|---:|---:|---|---:|---:|---|
| 2,275 | 1% | 0.010344 | 0.012133 | 14.74% | [12.23%, 17.21%] | 0.014540 | 28.86% | [26.07%, 31.58%] |
| 4,550 | 2% | 0.009923 | 0.011891 | 16.55% | [14.09%, 19.10%] | 0.012949 | 23.37% | [20.89%, 25.93%] |
| 11,375 | 5% | 0.008346 | 0.010702 | 22.02% | [19.25%, 24.69%] | 0.010500 | 20.52% | [17.78%, 23.18%] |
| 22,750 | 10% | 0.007491 | 0.009769 | 23.32% | [20.44%, 26.17%] | 0.009640 | 22.29% | [19.71%, 24.95%] |

Reference: unconstrained policy cost **0.007491**. The naive LGBM + 0.5 comparator costs **0.017798** and has no review action, so capacity does not affect it. It is reported for continuity only.

Reading the curve: comparator A re-tunes under capacity; comparator B is frozen. At 1–2% capacity A is the stronger baseline; at 5–10% B is at least as strong because its unconstrained review band fits inside the capacity and A's 100-point grid is coarser. The primary endpoint is 2%, where A is the stronger test. The 10% column is descriptive, not a monotone policy gain.

---

## Capacity-aware baseline tuning

| K frac | K_val | t_lo | t_hi | Validation cost | Validation review band | Reviewed |
|---:|---:|---:|---:|---:|---:|---:|
| 1% | 2,787 | 0.058397 | 0.069485 | 0.011776 | 2,815 | 2,787 |
| 2% | 5,573 | 0.058397 | 0.085305 | 0.011233 | 5,629 | 5,573 |
| 5% | 13,932 | 0.043560 | 0.110702 | 0.009813 | 14,072 | 13,932 |
| 10% | 27,863 | 0.028228 | 0.159883 | 0.008641 | 28,144 | 27,863 |

The baseline thresholds are selected on the validation window under the same capacity fraction, then frozen and applied to the test window. The policy is not tuned.

Capacity is a maximum, not a quota. At 2%, comparator A reviews 3,135 rows (below K = 4,550) because its tuned band is narrower on the test window; the policy reviews 4,550. At 10%, the policy's review band (21,371) is below K, so capacity no longer binds.

---

## Grid sensitivity (secondary)

The primary test uses the pre-registered 100-point grid. A 200-point grid was run as a secondary robustness check at the same 2% capacity endpoint.

- Selected thresholds: `t_lo = 0.058654`, `t_hi = 0.085534`
- Baseline test cost: **0.011905**
- Advantage: **16.65%** [14.18%, 19.22%]
- Month-stratified CI: [14.24%, 19.04%]
- Verdict: the finer grid passes the same 5% / CI rule; the primary result is not a coarse-grid artifact.

---

## Interpretation

The policy survives the capacity-aware fair-baseline test at K = 2%. The V2.1 fair-baseline advantage is not purely an unconstrained-review artifact: it remains above the 5% threshold against a baseline that was re-tuned under the same capacity constraint.

The unconstrained advantage was 22.29%. At the primary 2% capacity endpoint the advantage is 16.55%. The capacity curve shows the price of finite review; the frozen V2.1 column isolates the capacity effect from the effect of re-tuning the baseline.

### Concentration diagnostic

The top 1% of rows by paired cost difference account for **99.0%** of the positive difference. A high share means the advantage is tail-driven; a low share means it is broad-based.

The positive differences total **654.04**; the negative differences total **-206.33**; the net difference is **447.71** over 227,491 applications (0.001968 per application). The policy is not uniformly better; the claim is about net cost.

The top 1% are **11.1%** fraud (overall 1.3%), with mean amount **421.81** (overall 483.70). They contain **8.8%** of all fraud cases and **0.9%** of total amount.

This is a **tail-risk claim** about a small number of applications with large realized-cost differences, not a broad-based average-case improvement. Those applications are disproportionately fraudulent but are not higher-amount than average.

---

## Limitations

1. **Used test window.** G1a re-analyzes the V1 test window; it is not an independent out-of-sample confirmation.
2. **Single dataset and cost matrix.** BAF is a public synthetic account-opening benchmark; the cost matrix is an assumption.
3. **Grid resolution.** The capacity-aware baseline uses 100 quantile cut points. A 200-point sensitivity is reported above and passes the same rule; a still finer grid is not tested.
4. **Tuning uncertainty.** The bootstrap does not re-tune the baseline thresholds.
5. **Temporal dependence.** The row bootstrap likely understates dependence; the month-stratified CI is a partial check.
6. **G1b is a separate conditional run.** The earlier-split check is not part of G1a; the two-month delay is not identified.
7. **Comparator amendment.** The original common-savings capacity rule was discarded after a design check; see Amendment A1 in the pre-registration. A1 was adopted after the original comparator gave 0.00% at 1%, 2%, and 5%; the final result is post-design-check exploratory.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| Policy beats the best fair baseline by 22.29% (unconstrained) | Measured net mean; **absolute top 1% = 103% of net**; rest net worse by 0.000064/row | `reports/ablation.md`; `reports/v3/correction_audit.md` |
| Advantage at 2% capacity vs the capacity-aware fair baseline | **Post-design-check exploratory**; 16.55% under A1 | This report; 16.55% [14.09%, 19.10%]; absolute top 1% = 107.2% of net; rest net worse by 0.000141/row |
| Original pre-registered comparator at 2% capacity | **0.00%**; `killed` | `reports/v3/intermediate/discarded_g1a_capacity_design_check_1.json` |
| Capacity-filling test-tuned diagnostic | **11.27%**; not deployable | `reports/v3/correction_audit.md` |
| V2 H1/H2 are about LGBM + 0.5, not the fair baseline | Confirmed | `docs/decision_reliability_charter.md` R6 |
| Grid sensitivity (200-point) | Secondary pass | `reports/v3/intermediate/g1a_grid_sensitivity.json`; 16.65% [14.18%, 19.22%] |

**Claim-ledger status (corrected 2026-12-07).** The 22.29% unconstrained headline is a concentrated tail effect, not a broad improvement. The 16.55% capacity result is post-design-check exploratory; the original comparator gave 0.00%, and a capacity-filling diagnostic gives 11.27%. The 22.29% claim is not reliable under R1–R7. See [`correction_audit.md`](correction_audit.md).

---

## Reproduction

```bash
python -m src.v3.g1_capacity --checks
python -m src.v3.g1_capacity --run
```

The result JSON is `reports/v3/intermediate/g1a_capacity.json`.
