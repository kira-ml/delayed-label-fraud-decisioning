# G3 — Cost-Misspecification Frontier


> **Historical body.** The body retains the original A2 framing. The correction above and in [`correction_audit.md`](correction_audit.md) supersede the interpretation; the arithmetic is unchanged.

> **CORRECTED 2026-12-07.** Amendment A2 (capacity-matched oracle) was committed
> with the final result, so it is **post-hoc**, not pre-registered. The original
> unconstrained oracle's worst relative regret was 110.56%; the post-hoc
> capacity-matched oracle gives 22.51%. Part B's re-optimized policy **is** the
> capacity-matched oracle by construction; its zero regret is a definition, not
> a finding. The non-tautological Part B result is the win rate against the
> re-tuned baseline. See [`correction_audit.md`](correction_audit.md).
>
> **Status:** Executed pre-registered exploratory cost-sensitivity analysis; A2
> oracle post-hoc
> **Date:** 2026-12-05
> **Pre-registration:** [`docs/specialization/G3_cost_frontier_preregistration.md`](../../docs/specialization/G3_cost_frontier_preregistration.md)
> **Scope:** G1a test window; fixed rules (Part A) and re-optimized rules (Part B). G1b/G2 are not re-tested.

---

## Verdict

**CONDITIONAL.** The fixed policy beats the baseline in 100.00% of the grid, but its worst capacity-matched relative regret is 22.51%, above the 5% robust threshold. It is a cost-sensitive fixed deployment; when both rules are re-optimized, the policy wins 100.00% of the cells.

| Summary | Part A (fixed) | Part B (re-optimized) |
|---|---:|---:|
| Win rate | 100.00% (125/125) | 100.00% (27/27) |
| Mean relative regret vs oracle | 5.96% | 0.00% |
| Worst relative regret vs oracle | 22.51% | 0.00% |
| Mean absolute regret vs oracle | 0.000518 | 0.000000 |
| Worst absolute regret vs oracle | 0.001742 | 0.000000 |
| Mean advantage vs baseline | 16.25% | 18.19% |

The win rate is a descriptive robustness summary over an uncertainty set, not a posterior probability.

Part B re-optimizes the policy under each cell's costs; it **is** the capacity-matched oracle by construction, so its regret is zero. The meaningful Part B result is the 100% win rate against the re-tuned baseline.

---

## Center reproduction

| Metric | Value |
|---|---:|
| G1a published advantage | 16.55% |
| Part A center advantage | 16.55% |
| Part B center advantage | 16.55% |
| Part A center policy cost | 0.009923 |
| Part A center baseline cost | 0.011891 |
| Part A center oracle cost | 0.009923 |
| Part A center capacity-matched regret | 0.000000 |

---

## Design amendment A2

The first G3 design check used an **unconstrained** oracle. Its worst relative regret was **110.56%**, dominated by the 2% capacity gap: at the center, the policy cost 0.009923 versus an unconstrained oracle 0.007491, a 32.46% gap before any cost misspecification. Amendment A2 uses the **capacity-matched** oracle: the argmin rule under the cell's costs with the same `K = 4,550` savings capacity rule. The first run is preserved as a discarded design check and is **not** a result. The win rate (100%) is unchanged by the amendment.

---

## Part A — fixed-rule grid

Win rate: **100.00%** (125/125); ties: 0.

**Marginal win rate by false-positive cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0500 | 25 | 25 | 100.00% | 18.55% |
| 0.0750 | 25 | 25 | 100.00% | 5.73% |
| 0.1000 | 25 | 25 | 100.00% | 0.57% |
| 0.1500 | 25 | 25 | 100.00% | 1.18% |
| 0.2000 | 25 | 25 | 100.00% | 3.79% |

**Marginal win rate by review cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0100 | 25 | 25 | 100.00% | 6.17% |
| 0.0150 | 25 | 25 | 100.00% | 6.10% |
| 0.0200 | 25 | 25 | 100.00% | 6.02% |
| 0.0300 | 25 | 25 | 100.00% | 5.89% |
| 0.0400 | 25 | 25 | 100.00% | 5.65% |

**Marginal win rate by residual fraud loss**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.1500 | 25 | 25 | 100.00% | 5.25% |
| 0.2250 | 25 | 25 | 100.00% | 5.50% |
| 0.3000 | 25 | 25 | 100.00% | 5.64% |
| 0.4500 | 25 | 25 | 100.00% | 6.27% |
| 0.6000 | 25 | 25 | 100.00% | 7.17% |

---

## Part B — re-optimized grid

Win rate: **100.00%** (27/27); ties: 0.

**Marginal win rate by false-positive cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0500 | 9 | 9 | 100.00% | 0.00% |
| 0.1000 | 9 | 9 | 100.00% | 0.00% |
| 0.2000 | 9 | 9 | 100.00% | 0.00% |

**Marginal win rate by review cost**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.0100 | 9 | 9 | 100.00% | 0.00% |
| 0.0200 | 9 | 9 | 100.00% | 0.00% |
| 0.0400 | 9 | 9 | 100.00% | 0.00% |

**Marginal win rate by residual fraud loss**

| Value | Cells | Wins | Win rate | Mean relative regret |
|---:|---:|---:|---:|---:|
| 0.1500 | 9 | 9 | 100.00% | 0.00% |
| 0.3000 | 9 | 9 | 100.00% | 0.00% |
| 0.6000 | 9 | 9 | 100.00% | 0.00% |

### Sanity checks

- PASS: `center_matches_g1a`
- PASS: `review_falls_as_review_cost_rises`
- PASS: `block_falls_as_fp_cost_rises`
- PASS: `review_falls_as_residual_rises`

---

## Worst cells by policy regret

| FP cost | Review cost | Residual | Policy | Baseline | Oracle | Absolute regret | Relative regret | Advantage |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0500 | 0.0100 | 0.6000 | 0.009479 | 0.011398 | 0.007737 | 0.001742 | 22.51% | 16.84% |
| 0.0500 | 0.0150 | 0.6000 | 0.009579 | 0.011467 | 0.007837 | 0.001742 | 22.23% | 16.47% |
| 0.0500 | 0.0200 | 0.6000 | 0.009679 | 0.011536 | 0.007937 | 0.001742 | 21.95% | 16.10% |
| 0.0500 | 0.0300 | 0.6000 | 0.009879 | 0.011673 | 0.008137 | 0.001742 | 21.41% | 15.38% |
| 0.0500 | 0.0100 | 0.4500 | 0.009281 | 0.011201 | 0.007679 | 0.001602 | 20.87% | 17.13% |
| 0.0500 | 0.0150 | 0.4500 | 0.009381 | 0.011270 | 0.007779 | 0.001602 | 20.60% | 16.75% |
| 0.0500 | 0.0400 | 0.6000 | 0.010079 | 0.011811 | 0.008368 | 0.001710 | 20.44% | 14.67% |
| 0.0500 | 0.0200 | 0.4500 | 0.009481 | 0.011339 | 0.007879 | 0.001602 | 20.34% | 16.38% |
| 0.0500 | 0.0300 | 0.4500 | 0.009681 | 0.011476 | 0.008079 | 0.001602 | 19.83% | 15.64% |
| 0.0500 | 0.0100 | 0.3000 | 0.009084 | 0.011004 | 0.007659 | 0.001425 | 18.61% | 17.44% |

---

## Interpretation

The fixed policy beats the baseline in 100.00% of the grid, but its worst capacity-matched relative regret is 22.51%, above the 5% robust threshold. It is a **cost-sensitive fixed deployment**, not a narrow-corner rule: when both rules are re-optimized, the policy wins 100.00% of the cells.

The worst cell is FP = 0.05, review = 0.010, residual = 0.60. The fixed policy is 22.51% above the capacity-matched oracle but 16.84% below the baseline.

The oracle is **capacity-matched**: it uses the same `K = 4,550` savings rule as the policy. Regret therefore isolates cost misspecification, not the capacity gap.

---

## Limitations

1. **Part A freezes the actions.** A team that knew the true costs would re-optimize; Part B partially addresses this on a coarser grid.
2. **Grid, not distribution.** The 125 cells are an uncertainty set, not a probability distribution; the win rate is not a posterior.
3. **Capacity-matched oracle.** The original unconstrained oracle was discarded after a design check (Amendment A2); it conflated the 2% capacity gap with cost misspecification.
4. **Single dataset and used test window.** G3 is exploratory, not an independent confirmation.
5. **Baseline family.** The baseline is a two-threshold rule; a richer simple rule could be stronger.
6. **No causal claim.** G3 is a cost-sensitivity analysis.
7. **Post-hoc oracle amendment.** The capacity-matched oracle was adopted after the first design check exposed the capacity-gap artifact; the final G3 result is exploratory.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| Policy beats the fixed fair baseline across the joint cost grid | Conditional; 100.00% win rate | This report |
| Worst capacity-matched regret | 22.51%; **A2 post-hoc** | This report; `reports/v3/intermediate/g3_cost_frontier.json` |
| Worst unconstrained-oracle regret | **110.56%**; diagnostic only | `reports/v3/intermediate/discarded_g3_cost_frontier_design_check_1.json` |
| Re-optimized rule class vs the re-tuned baseline | 100.00% win rate; the policy is the capacity-matched oracle by construction | This report |
| G1a/G1b/G2 results | Unchanged | Separate reports; G3 does not re-test them |

**Correction status (2026-12-07).** A2 was committed with the final result, so it is post-hoc, not pre-registered. The paper and README report both oracles and label Part B's zero regret definitional. See [`correction_audit.md`](correction_audit.md).

---

## Reproduction

```bash
python -m src.v3.g3_cost_frontier --checks
python -m src.v3.g3_cost_frontier --run
```

The result JSON is `reports/v3/intermediate/g3_cost_frontier.json`.
