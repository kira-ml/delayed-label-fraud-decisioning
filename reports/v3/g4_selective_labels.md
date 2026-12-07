# G4 — Selective-Label Bias Scoping

> **Status:** Executed pre-registered simulation. Exploratory re-analysis of the G1a window.
> **Date:** 2026-12-05; corrected 2026-12-07
> **Pre-registration:** [`docs/specialization/G4_selective_labels_preregistration.md`](../../docs/specialization/G4_selective_labels_preregistration.md)

> **CORRECTION 2026-12-07.** Under **known** propensities and positivity, IPW is design-unbiased and AIPW is consistent; the recovery is an **identity**, not an empirical test of a real correction. The empirical contribution is the naive bias magnitude. The worst corrected relative bias is **1.15%**. Real-queue validity is **not established**. See [`correction_audit.md`](correction_audit.md).

---

## Verdict

**Pre-registered verdict (best-of-two rule): SELECTION CORRECTABLE.** The best corrected estimator is within 5% relative bias in every scenario, and the naive bias is reduced by at least half in the review-heavy scenario.

**Corrected interpretation: KNOWN PROPENSITY IDENTITY.** Under known propensities and positivity, IPW is design-unbiased and AIPW is consistent; the recovery is an identity, not a real-queue validation. The worst corrected relative bias is 1.15%.

Full-label truth: **16.55%**. Maximum best-corrected relative bias: **0.98%**; worst corrected relative bias: **1.15%**.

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
| Action-mixed | 26.69% | 21.22% | 4.67pp | 16.60% | 0.05pp | 16.55% | 0.00pp |
| Risk-mixed | 61.41% | 18.51% | 1.96pp | 16.58% | 0.03pp | 16.58% | 0.02pp |
| Review-heavy | 13.53% | 22.83% | 6.28pp | 16.71% | 0.16pp | 16.73% | 0.18pp |
| Compound | 17.50% | 23.13% | 6.58pp | 16.71% | 0.16pp | 16.74% | 0.19pp |

Bias is the mean estimate minus the full-label truth. Positive means the estimator is optimistic; negative means pessimistic.

---

## Interpretation

Under the pre-registered observation mechanisms, inverse propensity weighting and AIPW reduce the selection bias below the 5% threshold. With **known** propensities and positivity, this recovery is an **identity** (IPW is design-unbiased; AIPW is consistent); it is not evidence that a real review queue has known propensities, correct overlap, or a correctly specified outcome model. The empirical result is the direction and magnitude of the **naive** bias.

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
| G1a 16.55% under selective labels | Known-propensity identity; naive bias only; real queue not established | This report |
| Selective-label validity | Not established in a real queue | Simulation only; propensity logs required |

---

## Reproduction

```bash
python -m src.v3.g4_selective_labels
```

The result JSON is `reports/v3/intermediate/g4_selective_labels.json`.
