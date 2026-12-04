# G2 — Temporal Dependence Audit

> **Status:** Executed pre-registered exploratory uncertainty audit
> **Date:** 2026-12-04
> **Pre-registration:** [`docs/specialization/G2_temporal_dependence_preregistration.md`](../../docs/specialization/G2_temporal_dependence_preregistration.md)
> **Scope:** G1a only. G1b per-row artifacts are not saved; its temporal dependence remains unverified.

---

## Verdict

**ROW ADEQUATE.** The permutation null does not reject random within-month order, and the block intervals are close to the row interval. The row CI stands.

| Estimate | Value |
|---|---:|
| G1a point estimate | 16.55% |
| G1a row-bootstrap 95% CI | [14.09%, 19.10%] |
| Widest block CI (L = 5,000) | [14.13%, 19.03%] |
| Widest block width | 4.90% |
| Minimum permutation p | 0.1908 |

The widest interval is a **robustness bound**, not a nominal 95% confidence interval: the block length is not identified from two months without day-level timestamps.

The block bootstrap is stratified by month; the G1a row bootstrap is global. Design effects below 1.0 are therefore expected and are not evidence of negative dependence. The permutation null is the direct test of within-month order dependence.

---

## Pre-run checks

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| point_estimate | 0.16550517043327614 | 0.16550517043327648 | PASS |
| row_ci_lower | 0.14085939461364008 | 0.14085939461364008 | PASS |
| row_ci_upper | 0.19100812959031507 | 0.19100812959031507 | PASS |
| K | 4550 | 4550 | PASS |
| thresholds | `[0.0583973939871622, 0.08530472389387586]` | `[0.0583973939871622, 0.08530472389387586]` | PASS |

All checks passed: **True**.

---

## Block-length sensitivity

| L (rows) | 95% CI | Width | Design effect | Permutation p |
|---:|---|---:|---:|---:|
| 250 | [14.26%, 19.05%] | 4.79% | 0.915 | 0.6953 |
| 500 | [14.12%, 18.84%] | 4.72% | 0.955 | 0.1968 |
| 1,000 | [14.23%, 18.92%] | 4.69% | 0.937 | 0.4086 |
| 2,275 | [14.30%, 18.88%] | 4.59% | 0.908 | 0.6054 |
| 5,000 | [14.13%, 19.03%] | 4.90% | 1.009 | 0.1908 |

Lower-bound range across the grid: **0.18%**. A range above 5pp is treated as not identified.

---

## Month-cluster diagnostic

| Month | n | Mean difference | Mean baseline cost | Advantage |
|---:|---:|---:|---:|---:|
| 5 | 119,323 | 0.001907 | 0.011018 | 17.31% |
| 6 | 108,168 | 0.002035 | 0.012854 | 15.83% |

Month resample range: **[15.83%, 17.31%]**. Two months; the month-cluster interval is not identified.

---

## Autocorrelation of the per-row cost difference

| Month | Lag 1 | Lag 10 | Lag 100 | Lag 1000 |
|---:|---:|---:|---:|---:|
| 5 | -0.0009 | +0.0002 | -0.0016 | -0.0005 |
| 6 | +0.0004 | +0.0003 | -0.0016 | +0.0092 |

---

## Interpretation

The row interval stands. The permutation null does not reject random within-month order, and the block intervals are close to the row interval. This is evidence that within-month dependence is not materially narrowing the G1a interval.

This verdict applies to **within-month** dependence only. Between-month dependence is not identified from two clusters; the month-cluster range is diagnostic, not a confidence interval.

---

## Limitations

1. **Only two months.** The month-cluster interval is not identified; the within-month block bootstrap does not capture between-month dependence.
2. **No day-level timestamps.** Block length is in rows, not calendar time; the grid is a robustness check, not an estimate of the true autocorrelation length.
3. **Stationarity assumption.** The circular block bootstrap assumes approximate stationarity within a month; fraud campaigns may not be stationary.
4. **Used test window.** G2 is an exploratory re-analysis of the G1a test window, not an independent confirmation.
5. **G1b not tested.** Its per-row cost artifacts are not saved; the 2-month result's temporal dependence remains unverified.
6. **No causal claim.** G2 is an uncertainty audit, not an identification strategy.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| G1a 16.55% advantage under temporal dependence | Row CI stands for within-month dependence; between-month not identified | This report |
| G1b temporal dependence | **Not tested** | Per-row artifacts not saved |

---

## Reproduction

```bash
python -m src.v3.g2_temporal --checks
python -m src.v3.g2_temporal --run
```

The result JSON is `reports/v3/intermediate/g2_temporal.json`.
