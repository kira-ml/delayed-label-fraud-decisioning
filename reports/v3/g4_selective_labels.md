# G4 — Selective-Label Bias Scoping


> **Historical body.** The body retains the original "selection-correctable" verdict. The correction above supersedes the interpretation; the arithmetic is unchanged.

> **CORRECTED 2026-12-07.** Under **known** propensities and positivity, the
> IPW/AIPW estimators recover the full-label truth by construction; the
> simulation quantifies the **naive bias**, not the performance of a correction
> in a real queue. The verdict used the **best** of IPW and AIPW per scenario;
> the worst corrected estimator is also within the 5% threshold, but the
> "selection-correctable" language overstates what a known-propensity identity
> establishes. Real-queue validity remains **not established**. See
> [`correction_audit.md`](correction_audit.md).
>
> **Status:** Executed pre-registered simulation. Exploratory re-analysis of the G1a window.
> **Date:** 2026-12-05
> **Pre-registration:** [`docs/specialization/G4_selective_labels_preregistration.md`](../../docs/specialization/G4_selective_labels_preregistration.md)

---

## Verdict

**SELECTION CORRECTABLE.** The best corrected estimator is within 5% relative bias in every scenario, and the naive bias is reduced by at least half in the review-heavy scenario.

Full-label truth: **16.55%**. Maximum best-corrected relative bias: **0.98%**.

---

## Pre-run checks

| Check | Expected | Actual | Status |
|---|---:|---:|---|
| policy_cost | 0.009923 | 0.009923 | PASS |
| baseline_cost | 0.011891 | 0.011891 | PASS |
| truth | 0.165505 | 0.165505 | PASS |
| null_observation | 0.165505 | 0.165505 | PASS |

All checks passed: **True**.

---

## Scenarios and estimates

| Scenario | Observed share | Naive | Naive bias | IPW | IPW bias | AIPW | AIPW bias |
|---|---:|---:|---:|---:|---:|---:|---:|
| Action-mixed | 26.69% | 21.22% | 4.67% | 16.60% | 0.05% | 16.55% | 0.00% |
| Risk-mixed | 61.41% | 18.51% | 1.96% | 16.58% | 0.03% | 16.58% | 0.02% |
| Review-heavy | 13.53% | 22.83% | 6.28% | 16.71% | 0.16% | 16.73% | 0.18% |
| Compound | 17.50% | 23.13% | 6.58% | 16.71% | 0.16% | 16.74% | 0.19% |

Bias is the mean estimate minus the full-label truth. Positive means the estimator is optimistic; negative means pessimistic.

---

## Interpretation

Under the pre-registered observation mechanisms, inverse propensity weighting and AIPW reduce the selection bias below the 5% threshold. This is evidence that the bias is correctable when the propensities are known and overlap holds; it is not evidence that a real review queue has known propensities.

The selection problem is structural: the observed set is chosen by the incumbent review process, and the candidate and baseline action distributions differ on that set. A real deployment needs logged review decisions, estimated propensities with overlap diagnostics, and a selective-label estimator before the claim can be called operational.

---

## Limitations

1. **Simulation, not a real queue.** The propensities are known by construction; a real system must estimate them.
2. **One incumbent.** The observation mechanism uses the unconstrained V1 policy; another incumbent would produce a different selected sample.
3. **Simple outcome model.** AIPW uses `p_fraud` and amount only.
4. **No unobserved confounding.** The simulation assumes the propensity model is correct.
5. **Used test window.** G4 is an exploratory re-analysis, not an independent confirmation.
6. **No production claim.** A correctable simulation does not establish operational validity.

---

## Claim-ledger update

| Claim | Status | Evidence |
|---|---|---|
| G1a 16.55% under selective labels | Correctable under known propensities | This report |
| Selective-label validity | Not established in a real queue | Simulation only; propensity logs required |

---

## Reproduction

```bash
python -m src.v3.g4_selective_labels
```

The result JSON is `reports/v3/intermediate/g4_selective_labels.json`.
