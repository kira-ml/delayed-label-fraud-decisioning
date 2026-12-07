# G1b — Earlier-Split Fair-Baseline Re-Development Check


> **Historical body.** The body retains the original "2-month split" wording for audit continuity. The identification correction above supersedes it; the result is an earlier-split sensitivity.

> **CORRECTED 2026-12-07.** The "2-month delay" is **not identified**: the H2
> split (train 0–1, validation 2–3, test 4–5) uses the same rows and labels
> under one- and two-month delays; the censored months 6–7 are never used. This
> report is an **earlier-split re-development check**, not a delay
> manipulation. See [`correction_audit.md`](correction_audit.md). The headline
> concentration used the signed top 1%; the pre-registered absolute top 1% is
> 25.6% fraud, higher-amount, and accounts for 127.8% of the net difference;
> the other 99% are net worse by 0.000559/application.
>
> **Status:** Executed pre-registered exploratory re-analysis on the H2 split (test window reused)
> **Date:** 2026-12-04
> **Pre-registration:** [`docs/specialization/G1_fair_baseline_preregistration.md`](../../docs/specialization/G1_fair_baseline_preregistration.md)
> **Caveat:** different split and retrained classifier; this is an exploratory re-development check, not a like-for-like delay comparison or an independent confirmation.

---

## Verdict

**SURVIVED.** The policy's advantage over the capacity-aware fair baseline is at least 5% at K = 2% on the 2-month split, and the 95% CI excludes zero.

| Primary endpoint (K = 2%) | Value |
|---|---:|
| Policy cost per application | 0.009367 |
| Capacity-aware fair baseline cost | 0.011377 |
| Advantage vs capacity-aware baseline | 17.67% |
| 95% CI (paired bootstrap) | [15.10%, 20.14%] |
| H2 unconstrained fair baseline cost | 0.012671 |
| Advantage vs H2 fair baseline | 26.07% |
| 95% CI (H2 fair baseline) | [23.15%, 28.75%] |

The primary claim is the **capacity-aware** comparison. The H2 unconstrained fair baseline is supporting only and cannot rescue a failed primary endpoint.

**Primary endpoint uncertainty.**

| Comparator | Advantage | 95% row CI | 95% month-stratified CI |
|---|---:|---|---|
| A: capacity-aware | 17.67% | [15.10%, 20.14%] | [15.09%, 20.18%] |
| B: H2 unconstrained fair | 26.07% | [23.15%, 28.75%] | [23.17%, 28.74%] |

---

## H2 reproduction checks

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| val_cost_logistic_regression | 0.006287 | 0.006287 | PASS |
| val_cost_random_forest | 0.006783 | 0.006783 | PASS |
| val_cost_lightgbm | 0.006105 | 0.006105 | PASS |
| selected_algorithm | `logistic_regression` | `logistic_regression` | PASS |
| policy_cost | 0.007289 | 0.007289 | PASS |
| baseline_Random | 0.047043 | 0.047043 | PASS |
| baseline_Approve-all | 0.018502 | 0.018502 | PASS |
| baseline_Block-all | 0.098841 | 0.098841 | PASS |
| baseline_LR+0.5 | 0.018228 | 0.018228 | PASS |
| baseline_RF+0.5 | 0.018475 | 0.018475 | PASS |
| baseline_LGBM+0.5 | 0.017386 | 0.017386 | PASS |
| strongest_baseline | `LGBM+0.5` | `LGBM+0.5` | PASS |
| h2_advantage | 0.580755 | 0.580755 | PASS |
| ece_val | 0.003476 | 0.003476 | PASS |
| brier_val | 0.008426 | 0.008426 | PASS |
| split_n_train | 260,060 | 260,060 | PASS |
| split_n_val | 287,915 | 287,915 | PASS |
| split_n_test | 247,014 | 247,014 | PASS |
| split_n_censored | 205,011 | 205,011 | PASS |

All checks passed: **True**.

---

## Capacity curve

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: H2 fair | B advantage | B 95% CI |
|---:|---:|---:|---:|---:|---|---:|---:|---|
| 2,471 | 1% | 0.009842 | 0.011728 | 16.08% | [13.56%, 18.62%] | 0.014132 | 30.35% | [27.38%, 33.02%] |
| 4,941 | 2% | 0.009367 | 0.011377 | 17.67% | [15.10%, 20.14%] | 0.012671 | 26.07% | [23.15%, 28.75%] |
| 12,351 | 5% | 0.008054 | 0.009858 | 18.30% | [15.55%, 20.85%] | 0.010277 | 21.63% | [18.84%, 24.33%] |
| 24,702 | 10% | 0.007256 | 0.009165 | 20.83% | [18.21%, 23.32%] | 0.009043 | 19.76% | [17.12%, 22.33%] |

Reference: H2 policy cost without capacity is **0.007289**; the naive LGBM + 0.5 comparator costs **0.017386** and has no review action, so capacity does not affect it. It is reported for continuity only.

Reading the curve: comparator A is stronger at 1–5%; at 10% B is slightly stronger because its unconstrained band fits inside the capacity and A's 100-point grid is coarser. The primary endpoint is 2%, where A is the stronger test.

At 10%, capacity truncation slightly lowers the policy's realized cost (0.007256 vs 0.007289 unconstrained) because the review band is larger than K and the lowest-savings reviews are not realized-cost-beneficial. This is descriptive, not the primary endpoint.

---

## Capacity-aware baseline tuning

| K frac | K_val | t_lo | t_hi | Validation cost | Validation review band | Reviewed |
|---:|---:|---:|---:|---:|---:|---:|
| 1% | 2,880 | 0.060810 | 0.075831 | 0.010113 | 2,908 | 2,880 |
| 2% | 5,759 | 0.060810 | 0.099570 | 0.009584 | 5,816 | 5,759 |
| 5% | 14,396 | 0.043655 | 0.148213 | 0.008291 | 14,541 | 14,396 |
| 10% | 28,792 | 0.027474 | 0.756036 | 0.007568 | 29,083 | 28,792 |

The H2 unconstrained fair baseline thresholds are `t_lo = 0.023665` and `t_hi = 0.268864`; they are frozen and capacity-capped at test.

---

## Interpretation

The policy survives the capacity-aware fair-baseline test at K = 2% on the 2-month split. The advantage is not a 1-month-only artifact, although the different split and retrained classifier mean this is a re-development check.

The advantage is **tail-driven**: the top 1% of rows by paired cost difference account for **97.2%** of the positive difference.

The positive differences total **843.72**; the negative differences total **-347.27**; the net difference is **496.46** over 247,014 applications (0.002010 per application). The policy is not uniformly better; the claim is about net cost.

The top 1% are **17.4%** fraud (overall 1.2%), with mean amount **478.61** (overall 493.68). They contain **15.0%** of all fraud cases and **1.0%** of total amount.

This is a **tail-risk claim** about a small number of applications with large realized-cost differences, not a broad-based average-case improvement.

---

## Limitations

1. **Different split and retrained classifier.** This is a re-development check, not a like-for-like delay comparison.
2. **Used test window.** The H2 test window (months 4–5) was already used; this is a pre-registered re-analysis.
3. **Single dataset and cost matrix.** BAF is a public synthetic account-opening benchmark; the cost matrix is an assumption.
4. **Grid resolution.** The capacity-aware baseline uses 100 quantile cut points.
5. **Tuning uncertainty.** The bootstrap does not re-tune the baseline thresholds.
6. **Temporal dependence.** The row bootstrap likely understates dependence; the month-stratified CI is a partial check.
7. **Comparator amendment.** The baseline capacity rule is the A1 rule from G1; the policy's H1 rule is unchanged.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| Advantage at 2% capacity on the H2 earlier split | **Earlier-split sensitivity**; 17.67% | This report; 17.67% [15.10%, 20.14%]; absolute top 1% = 127.8% of net; rest net worse by 0.000559/row |
| Two-month delay is identified | **Not claimed** | H2 uses the same rows and labels under one- and two-month delays; censored months 6–7 are never used |
| G1b is an independent confirmation | **Not claimed** | Reused H2 window; retrained classifier |

**Correction status (2026-12-07).** The "2-month delay" result is not a delay manipulation. The corrected statement is an earlier-split re-development check. The net advantage is a tail effect, not a broad improvement. See [`correction_audit.md`](correction_audit.md).

---

## Reproduction

```bash
python -m src.v3.g1b_delay --checks
python -m src.v3.g1b_delay --run
```

The result JSON is `reports/v3/intermediate/g1b_delay.json`.
