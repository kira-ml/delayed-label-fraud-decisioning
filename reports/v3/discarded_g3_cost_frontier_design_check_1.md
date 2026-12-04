# DISCARDED ? G3 Design Check 1 (Not a Result)

> **DISCARDED DESIGN-CHECK ARTIFACT.** The first G3 grid used an unconstrained
> oracle. Its regret was dominated by the 2% capacity gap, not by cost
> misspecification. It was replaced by Amendment A2 before the final run.
> Do not cite the verdict below.

# G3 — Cost-Misspecification Frontier

> **Status:** Executed pre-registered exploratory cost-sensitivity analysis
> **Date:** 2026-12-04
> **Pre-registration:** [`docs/specialization/G3_cost_frontier_preregistration.md`](../../docs/specialization/G3_cost_frontier_preregistration.md)
> **Scope:** G1a test window; fixed rules (Part A) and re-optimized rules (Part B). G1b/G2 are not re-tested.

---

## Verdict

**CONDITIONAL.** The policy wins a majority of the fixed-rule cells but does not meet the robust win-rate and regret thresholds. The recommendation depends on the cost region.

| Summary | Part A (fixed) | Part B (re-optimized) |
|---|---:|---:|
| Win rate | 100.00% (125/125) | 100.00% (27/27) |
| Mean relative regret vs oracle | 36.05% | 29.67% |
| Worst relative regret vs oracle | 110.56% | 101.53% |
| Mean advantage vs baseline | 16.25% | 18.19% |

The win rate is a descriptive robustness summary over an uncertainty set, not a posterior probability.

---

## Center reproduction

| Metric | Value |
|---|---:|
| G1a published advantage | 16.55% |
| Part A center advantage | 16.55% |
| Part B center advantage | 16.55% |
| Part A center policy cost | 0.009923 |
| Part A center baseline cost | 0.011891 |

---

## Part A — fixed-rule grid

Win rate: **100.00%** (125/125); ties: 0.

**Marginal win rate by false-positive cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0500 | 25 | 25 | 100.00% | 33.97% |
| 0.0750 | 25 | 25 | 100.00% | 30.99% |
| 0.1000 | 25 | 25 | 100.00% | 32.17% |
| 0.1500 | 25 | 25 | 100.00% | 37.95% |
| 0.2000 | 25 | 25 | 100.00% | 45.18% |

**Marginal win rate by review cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0100 | 25 | 25 | 100.00% | 60.22% |
| 0.0150 | 25 | 25 | 100.00% | 45.37% |
| 0.0200 | 25 | 25 | 100.00% | 35.99% |
| 0.0300 | 25 | 25 | 100.00% | 23.85% |
| 0.0400 | 25 | 25 | 100.00% | 14.83% |

**Marginal win rate by residual fraud loss**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.1500 | 25 | 25 | 100.00% | 52.25% |
| 0.2250 | 25 | 25 | 100.00% | 42.83% |
| 0.3000 | 25 | 25 | 100.00% | 36.12% |
| 0.4500 | 25 | 25 | 100.00% | 27.31% |
| 0.6000 | 25 | 25 | 100.00% | 21.74% |

---

## Part B — re-optimized grid

Win rate: **100.00%** (27/27); ties: 0.

**Marginal win rate by false-positive cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0500 | 9 | 9 | 100.00% | 14.60% |
| 0.1000 | 9 | 9 | 100.00% | 32.92% |
| 0.2000 | 9 | 9 | 100.00% | 41.50% |

**Marginal win rate by review cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0100 | 9 | 9 | 100.00% | 51.59% |
| 0.0200 | 9 | 9 | 100.00% | 28.45% |
| 0.0400 | 9 | 9 | 100.00% | 8.98% |

**Marginal win rate by residual fraud loss**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.1500 | 9 | 9 | 100.00% | 45.61% |
| 0.3000 | 9 | 9 | 100.00% | 29.54% |
| 0.6000 | 9 | 9 | 100.00% | 13.88% |

### Sanity checks

- PASS: `center_matches_g1a`
- PASS: `review_falls_as_review_cost_rises`
- PASS: `block_falls_as_fp_cost_rises`
- PASS: `review_falls_as_residual_rises`

---

## Worst cells by policy regret

| FP cost | Review cost | Residual | Policy | Baseline | Oracle | Relative regret | Advantage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.2000 | 0.0100 | 0.1500 | 0.010803 | 0.013056 | 0.005131 | 110.56% | 17.25% |
| 0.1500 | 0.0100 | 0.1500 | 0.010165 | 0.012306 | 0.005126 | 98.30% | 17.40% |
| 0.2000 | 0.0100 | 0.2250 | 0.010902 | 0.013154 | 0.005756 | 89.39% | 17.12% |
| 0.1000 | 0.0100 | 0.1500 | 0.009526 | 0.011556 | 0.005121 | 86.02% | 17.57% |
| 0.2000 | 0.0150 | 0.1500 | 0.010903 | 0.013124 | 0.005957 | 83.02% | 16.92% |
| 0.0750 | 0.0100 | 0.1500 | 0.009207 | 0.011181 | 0.005109 | 80.19% | 17.66% |
| 0.1500 | 0.0100 | 0.2250 | 0.010263 | 0.012404 | 0.005756 | 78.31% | 17.26% |
| 0.0500 | 0.0100 | 0.1500 | 0.008887 | 0.010806 | 0.005051 | 75.95% | 17.76% |
| 0.2000 | 0.0100 | 0.3000 | 0.011000 | 0.013253 | 0.006347 | 73.32% | 16.99% |
| 0.1500 | 0.0150 | 0.1500 | 0.010265 | 0.012375 | 0.005954 | 72.39% | 17.05% |

---

## Interpretation

The policy is a **conditional recommendation**: it wins a majority of the cost grid but not the robust threshold. The marginal tables identify where the conclusion changes.

The oracle is unconstrained; the policy and baseline are capacity-constrained. Regret therefore includes the capacity gap, not only cost misspecification.

---

## Limitations

1. **Part A freezes the actions.** A team that knew the true costs would re-optimize; Part B partially addresses this on a coarser grid.
2. **Grid, not distribution.** The 125 cells are an uncertainty set, not a probability distribution; the win rate is not a posterior.
3. **Oracle is unconstrained.** The per-row oracle can review every row; policy/baseline are capacity-constrained.
4. **Single dataset and used test window.** G3 is exploratory, not an independent confirmation.
5. **Baseline family.** The baseline is a two-threshold rule; a richer simple rule could be stronger.
6. **No causal claim.** G3 is a cost-sensitivity analysis.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| Policy is robust across the joint cost grid | Conditional | This report; Part A win rate 100.00%; worst regret 110.56% |
| G1a/G1b/G2 results | Unchanged | Separate reports; G3 does not re-test them |

---

## Reproduction

```bash
python -m src.v3.g3_cost_frontier --checks
python -m src.v3.g3_cost_frontier --run
```

The result JSON is `reports/v3/intermediate/g3_cost_frontier.json`.
