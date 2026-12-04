# G2 — Temporal Dependence Audit: Pre-Registration

> **Repository:** `delayed-label-fraud-decisioning`  
> **Document:** G2 pre-registration  
> **Status:** **Frozen before execution** — 2026-12-04  
> **Owner:** Ken Ira Lacson Talingting  
> **Parent:** [`docs/decision_reliability_charter.md`](../decision_reliability_charter.md) §7, G2  
> **Protocol:** `research-protocol`  
> **Rule:** This document is committed before the G2 block-bootstrap analysis
> runs. After test-block results are seen, no block length, estimator, or
> verdict rule may change.

---

## 0. Decision and estimand

**Decision.** Does the G1a capacity result — **16.55%** [14.09%, 19.10%] at 2%
capacity — remain defensible when the uncertainty is estimated with
within-month dependence instead of independent rows?

**Who uses it.** The project owner and any reader deciding whether the G1a
claim is a robust result or a point estimate whose interval is too narrow.

**Estimand.** The relative reduction in realized cost per application of the
deployed policy versus the capacity-aware fair baseline, at `K = 2%` on the
frozen V1 test window, with a dependence-aware interval.

**Unit / time / label.** One bank-account application; test months 5–6;
observed fraud label. No new model, split, cost matrix, or label.

**Cost of errors (Assumed).** Same frozen matrix as G1a: false positive 0.1;
missed fraud = `amount × 0.0019187869`; review 0.02 + 0.3 × p residual.

**Smallest effect that changes the decision.** 5% relative advantage. A 95%
interval whose lower bound is ≤0 means the claim is not robust.

**Value of information.** Low cost, high value: the G1a result is already
computed; G2 only changes the interval. If the row and block intervals agree,
the row interval stands. If they diverge, the claim is downgraded. This is the
cheapest remaining check on the flagship result.

**Opportunity cost.** G2 is chosen over G3 (cost frontier) and G4 (selective
labels) because it directly protects the headline claim. G3/G4 remain gated.

**Stopping rule.** Stop after the pre-registered block-length grid and the
permutation null. Do not search for a block length that makes the result
significant or insignificant.

---

## 1. Competing hypotheses

**H0 — row independence.** Conditional on month, the per-row cost differences
are approximately independent. The paired row bootstrap is adequate; the G1a
interval [14.09%, 19.10%] is not materially too narrow.

**H1 — temporal dependence.** The per-row cost differences are positively
autocorrelated within a month. The effective sample size is smaller than the
row count, so the row interval is too narrow. A block bootstrap will widen the
interval; it may include zero.

**Why this matters.** Fraud and cost differences cluster by application
campaigns and time. The row bootstrap assumes exchangeability that the temporal
process may violate. The test window has only two months, so the dependence
structure is weakly identified. G2 must say so rather than assert a precise
correction.

---

## 2. Design

### 2.1 Data and frozen inputs

- `data/processed/scored_test.parquet` (227,491 rows; months 5–6).
- `configs/costs.yaml`.
- G1a result `reports/v3/intermediate/g1a_capacity.json`:
  - `K = 4,550`;
  - comparator A thresholds at `K_frac = 0.02`;
  - policy and baseline action rules.
- No retraining, no test-score recomputation, no threshold changes.

### 2.2 Per-row cost difference

Recompute the G1a policy and comparator-A actions at `K = 4,550`:

```text
d_i = c_A(i) - c_policy(i)      # positive means the policy is cheaper
```

The point estimate is `mean(d) / mean(c_A)`. The pre-run check must reproduce
the G1a point estimate **16.55%** and the row-bootstrap CI **before** any block
result is inspected.

### 2.3 Dependence-aware estimators

**Primary: circular moving block bootstrap within month.**

- For each month (5 and 6) separately, resample blocks of consecutive rows of
  length `L` with replacement, wrapping circularly at the month boundary.
- Concatenate the resampled blocks; truncate to the original month length.
- Compute the relative advantage on the resampled rows.
- 2,000 iterations; seed 42; percentile 95% interval.
- This preserves the within-month order and the month sizes.

**Block-length grid (pre-registered):** `L ∈ {250, 500, 1,000, 2,275, 5,000}`
rows. These span roughly 0.1%–2.2% of the test window. The grid is fixed; no
adaptive search.

**Primary uncertainty statement:** the **widest** 95% interval across the
pre-registered grid. This is a **robustness bound**, not a nominal 95% CI,
because the block length is not identified from data with only two months and
no day timestamps.

**Secondary: month-cluster diagnostic.** Resample the two months with
replacement. With only two clusters, this is reported as a diagnostic, not a
reliable interval. The month-level means and their range are reported.

**Falsification: within-month permutation null.** For each `L`, compute the
block-bootstrap variance of the mean `d` under the observed order. Then
randomly permute the within-month order 1,000 times (seed 42) and recompute the
same statistic. Report the permutation p-value:
`p = (# permuted variances >= observed + 1) / (n_perm + 1)`.
If `p > 0.05`, there is no evidence that the observed order has more
block-level variance than random order; the row interval is adequate. If
`p <= 0.05`, dependence is present; the block interval is the relevant one.

### 2.4 Counter-metrics

- Row-bootstrap CI (reference).
- Block-bootstrap CI for every `L`; interval width.
- Design effect: `var_block(mean d) / var_row(mean d)`.
- Autocorrelation of `d` at lags 1, 10, 100, 1,000 rows, by month.
- Month-level mean `d` and relative advantage.
- Top-1% concentration of `d` (already reported in G1a).

### 2.5 Multiplicity and scope

- G1a is the only confirmatory target.
- G1b is **not** tested in G2 because its per-row cost artifacts are not saved;
  it remains a limitation. No rescue of G1b through G2.
- The block-length grid is a sensitivity analysis; the widest interval is the
  primary uncertainty statement. No correction for multiple `L` is claimed.

---

## 3. Verdict rules

| Verdict | Condition |
|---|---|
| **Row adequate** | Permutation null `p > 0.05` at the primary grid, and the block intervals are close to the row interval (max width difference ≤ 1pp). The row CI stands. |
| **Robust** | Permutation null `p <= 0.05`, but the widest block CI lower bound is > 0 and the point estimate is ≥ 5%. The claim survives a dependence-aware bound. |
| **Fragile** | The widest block CI includes zero, or the widest interval is more than 5pp wider than the row interval. The claim is downgraded to a point estimate that is sensitive to temporal dependence. |
| **Not identified** | The block-length results are unstable (range of lower bounds > 5pp), or the month-cluster diagnostic shows that two time blocks cannot identify the dependence structure. Report the range; do not pick a favorable `L`. |

**No rescue rule.** A narrow interval at one `L` does not override a wide
interval at another. The widest pre-registered interval is the bound.

---

## 4. Analysis plan

1. Freeze and commit this pre-registration.
2. Implement `src/v3/g2_temporal.py` and its unit tests.
3. Run the pre-run check: reproduce G1a 16.55% and [14.09%, 19.10%].
4. Compute the block bootstrap for every `L`, the permutation null, and the
   month-cluster diagnostic.
5. Write `reports/v3/g2_temporal_dependence.md` with every interval, the
   design effect, the permutation p-value, and the verdict.
6. Update the research ledger and the G1a claim ledger only after the report.

### 4.1 Pre-run checks (must pass before block results are inspected)

- Reproduce the G1a point estimate 16.55% within 1e-6.
- Reproduce the row-bootstrap CI [14.09%, 19.10%] within 0.01pp.
- Confirm `K = 4,550` and the comparator-A thresholds.
- Confirm the per-row cost difference has the expected mean and sign.
- Unit tests for the circular block resampler:
  - block length 1 returns the row bootstrap;
  - block length >= month length returns a constant month;
  - resampled month lengths are preserved;
  - deterministic with seed 42.

### 4.2 What is reported

- Point estimate and row CI.
- Block CI for each `L`, with width and design effect.
- Widest block CI and its `L`.
- Permutation p-value for each `L`.
- Month-cluster diagnostic.
- Autocorrelation table.
- Verdict and limitations.

---

## 5. What would change the conclusion

| Trigger | Consequence |
|---|---|
| Permutation p > 0.05 and block intervals close to row | Row CI stands; no downgrade |
| Permutation p <= 0.05 and widest block CI > 0 | Claim robust to dependence grid |
| Widest block CI includes zero | Claim downgraded to point estimate only |
| Lower-bound range across L > 5pp | Not identified; report the range, do not choose an L |
| A different cost matrix or split | New experiment; does not overwrite G2 |

**Review date:** 2026-12-31 (G2 report).

---

## 6. Limitations

1. **Only two months.** The test window has two time blocks; the dependence
   structure is weakly identified. The month-cluster diagnostic is not a
   reliable interval.
2. **No day-level timestamps.** Block length is measured in rows, not calendar
   time. The grid is a robustness check, not an estimate of the true
   autocorrelation length.
3. **Block bootstrap is not a magic fix.** It assumes approximate stationarity
   within a month; fraud campaigns may be non-stationary.
4. **Used test window.** G2 reuses the G1a test window; it is exploratory.
5. **G1b not tested.** Its per-row cost artifacts are not saved; G1b temporal
   dependence remains unverified.
6. **No causal claim.** G2 is an uncertainty audit, not an identification
   strategy.

---

## 7. Protocol compliance

| Requirement | G2 |
|---|---|
| Decision and estimand | §0 |
| Competing hypotheses | §1 (H0/H1) |
| Data provenance | §2.1 |
| Split and reuse label | §2.1; exploratory |
| Baseline | G1a comparator A |
| Primary and counter-metrics | §2.3–§2.4 |
| Intervals | Block and row CIs |
| Falsification | Permutation null |
| Multiple testing | §2.5; no rescue |
| Reproducibility | Seed 42; code commit in JSON |
| Negative / not-identified result allowed | §3 |
| Limits | §6 |

---

## 8. Amendments

| Date | Amendment | Reason | Results seen? |
|---|---|---|---|
| — | None at freeze | — | No |

Any amendment must be dated and committed before the affected analysis runs.
