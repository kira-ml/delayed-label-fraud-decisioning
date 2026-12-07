# G4 — Selective-Label Bias Scoping: Pre-Registration

> **Repository:** `delayed-label-fraud-decisioning`  
> **Document:** G4 pre-registration  
> **Status:** **Frozen before execution** — 2026-12-05  
> **Owner:** Ken Ira Lacson Talingting  
> **Parent:** [`docs/decision_reliability_charter.md`](../decision_reliability_charter.md) §7, G4  
> **Protocol:** `research-protocol`  
> **Rule:** This document is committed before the G4 simulation runs. No
> scenario, propensity, estimator, or verdict rule may change after the results
> are seen.

---

## 0. Decision and estimand

**Decision.** Is the G1a capacity result — **16.55%** [14.09%, 19.10%] — an
estimate that survives selective observation, or is it a full-label benchmark
result that is **not identified** when labels are observed only for cases the
incumbent policy investigated?

**Who uses it.** The project owner and any reader deciding whether the policy
claim is operational or benchmark-only.

**Estimand.** The relative cost advantage of the candidate policy over the
capacity-aware fair baseline, estimated from a selectively observed label set,
compared with the full-label truth (16.55%).

**Unit / time / label.** One bank-account application; frozen G1a test window;
observed fraud label. No new model, split, or cost matrix.

**Cost of errors (Assumed).** Same frozen matrix: false positive 0.1; missed
fraud = `amount × 0.0019187869`; review 0.02 + 0.3 × p residual.

**Smallest effect that changes the decision.** An absolute relative bias above
**5%** of the full-label advantage. If the naive or best corrected estimate
exceeds this in any plausible scenario, the G1a estimate is **not identified
under selective labels** and must be reported as a benchmark estimate.

**Value of information.** High. This is the largest remaining label threat. A
negative result is as valuable as a positive one: it bounds the operational
claim and sets the next research step.

**Opportunity cost.** G4 is chosen over G5 (second dataset) because the current
claim is not operational until the label-selection bias is bounded.

**Stopping rule.** Stop after the four pre-registered scenarios and 100
replicates each. Do not add a favorable scenario or estimator after seeing the
result.

---

## 1. Competing hypotheses

**H0 — selection is ignorable.** Observation does not depend on the incumbent
action or risk. The naive observed-only estimate is approximately unbiased, and
the G1a claim survives selective observation.

**H1 — selection is informative.** Observation depends on the incumbent action
and/or risk. The naive observed-only estimate is biased; inverse-propensity
weighting and a doubly robust estimator reduce the bias, but may not eliminate
it if the observation mechanism is strong or the outcome model is poor.

**Mechanism.** A review queue generates labels for investigated cases. Approved
and blocked applications are less likely to be investigated. Fraud risk also
affects investigation. The observed set is therefore a selected sample of the
full test window, and the candidate and baseline action distributions differ on
that sample.

---

## 2. Design

### 2.1 Data and frozen inputs

- `data/processed/scored_test.parquet`: 227,491 rows, months 5–6.
- `data/processed/val.parquet` and the saved classifier for the risk threshold.
- `reports/v3/intermediate/g1a_capacity.json`: G1a comparator-A thresholds and
  `K = 4,550`.
- `configs/costs.yaml`.
- No retraining, no test-window tuning, no cost-matrix change.

### 2.2 Incumbent, candidate, and baseline

- **Incumbent:** the unconstrained V1 argmin policy. Its review band defines
  which cases are likely to be investigated. The incumbent is used only to
  generate the observation mechanism; it is not the candidate.
- **Candidate:** the G1a policy at `K = 4,550` (2% capacity).
- **Baseline:** the capacity-aware fair two-threshold baseline at `K = 4,550`.

The full-label truth is the candidate-versus-baseline advantage on all 227,491
rows.

### 2.3 Risk stratum

High-risk is defined by the **validation-window 90th percentile** of `p_fraud`.
The threshold is computed on validation, not test, to avoid test-window tuning.
Rows at or above the threshold are high-risk.

### 2.4 Observation scenarios

Observation is Bernoulli with known propensity `e_i = P(O_i = 1 | action_i,
risk_i)`. Four scenarios are pre-registered:

| Scenario | Review | Block | Approve | Risk adjustment |
|---|---:|---:|---:|---|
| S1 Action-mixed | 0.90 | 0.60 | 0.20 | none |
| S2 Risk-mixed | 0.60 | 0.60 | 0.60 | high-risk +0.20 |
| S3 Review-heavy | 0.95 | 0.30 | 0.05 | none |
| S4 Compound | 0.90 | 0.50 | 0.10 | high-risk +0.05; low-risk review −0.10 |

All propensities are clipped to `[0.01, 0.95]` to preserve overlap after the
risk adjustment. The propensity model is known by construction; this is a
simulation study, not an attempt to estimate a real observation mechanism.

### 2.5 Replicates

`R = 100` independent observation masks per scenario, seed 42. Each replicate
draws `O_i ~ Bernoulli(e_i)`, computes the estimators, and compares them with
the full-label truth.

---

## 3. Estimators

### 3.1 Naive observed-only

Compute candidate and baseline realized costs on the observed rows only:

```text
adv_naive = (mean(c_baseline | O=1) - mean(c_candidate | O=1))
            / mean(c_baseline | O=1)
```

This is the estimate a team would report if it treated the observed labels as
the evaluation sample.

### 3.2 Inverse-propensity weighted (IPW)

Weight each observed row by `1/e_i`:

```text
adv_ipw = (sum(O_i c_baseline_i / e_i) / sum(O_i / e_i)
         - sum(O_i c_candidate_i / e_i) / sum(O_i / e_i))
         / (sum(O_i c_baseline_i / e_i) / sum(O_i / e_i))
```

This is the Horvitz–Thompson ratio estimator under known propensities.

### 3.3 Augmented IPW / doubly robust (AIPW)

Fit a logistic outcome model on the observed rows:

```text
P(fraud | p_fraud, log1p(amount))
```

The model is trained on observed rows only. For each policy action, compute the
model-implied expected cost:

```text
mu_approve = p_hat * amount * fraud_loss_rate
mu_review  = review_cost + p_hat * residual_fraud_loss
mu_block   = (1 - p_hat) * false_positive_cost
```

The AIPW cost estimate is:

```text
mean_i(mu_i) + mean_i( O_i * (c_i - mu_i) / e_i )
```

where `mu_i` is the model cost for the action the policy assigns to row `i` and
`c_i` is the realized cost on observed rows. The relative advantage is computed
from the candidate and baseline AIPW costs.

The outcome model is deliberately simple. A poor outcome model is part of the
scoping question; the IPW estimator is the design-unbiased fallback.

### 3.4 Truth

The full-label candidate-versus-baseline advantage on all rows, computed with
the frozen actions and costs. It should equal the G1a point estimate 16.55%.

---

## 4. Metrics

For each scenario:

- Mean observed share.
- Mean naive estimate, bias (pp), relative bias, RMSE.
- Mean IPW estimate, bias, relative bias, RMSE.
- Mean AIPW estimate, bias, relative bias, RMSE.
- The sign of the bias (optimistic or pessimistic).
- The best corrected estimator by absolute relative bias.

Bias is `mean(estimate) - truth`; relative bias is `bias / truth`. RMSE is
`sqrt(mean((estimate - truth)^2))`. No confidence-interval coverage is claimed
in this scoping study; the replicates estimate the sampling distribution of the
estimators under the simulation.

---

## 5. Verdict rules

| Verdict | Condition |
|---|---|
| **Selection-correctable** | The best corrected estimator (IPW or AIPW) has absolute relative bias ≤ 5% in every scenario, and the naive bias is reduced by at least half in the review-heavy scenario. |
| **Not identified** | The **best corrected estimator** has absolute relative bias > 5% in any scenario. The naive estimate is the uncorrected baseline, not a kill trigger by itself. The G1a estimate is then a full-label benchmark result, not an operational estimate. |
| **Inconclusive** | A scenario has no overlap, the outcome model fails, or the simulation cannot be reproduced. |

**No rescue rule.** A favorable scenario does not override a failing one. A
corrected estimator that is unbiased on average but has large RMSE is reported
as high-variance, not as a success.

---

## 6. Analysis plan

1. Freeze and commit this pre-registration.
2. Implement `src/v3/g4_selective_labels.py` and its unit tests.
3. Reproduce the full-label truth 16.55% before simulating.
4. Run the four scenarios × 100 replicates.
5. Write `reports/v3/g4_selective_labels.md` with all estimates and the
   verdict.
6. Update the research ledger, the paper, and the claim ledger only after the
   report.

### 6.1 Pre-run checks

- Full-label candidate cost 0.009923 and baseline cost 0.011891; truth 16.55%.
- Incumbent review band and candidate/baseline action counts are stable.
- The high-risk threshold is computed on validation, not test.
- The propensity arrays are in `[0.01, 0.95]`.
- A null observation (all rows observed) returns the full-label truth.

---

## 7. What would change the conclusion

| Trigger | Consequence |
|---|---|
| Naive or best corrected relative bias >5% | G1a is not identified under selective labels |
| IPW and AIPW both ≤5% in every scenario | Selection is correctable under known propensities |
| AIPW is unbiased but high-RMSE | Report the variance, not a point-estimate success |
| A different observation mechanism | New pre-registration; does not overwrite G4 |
| Real propensity logs become available | Re-run with estimated propensities and diagnostic checks |

**Review date:** 2026-12-31 (G4 report).

---

## 8. Limitations

1. **Simulation, not a real review queue.** The propensities are known by
   construction. A real system must estimate them and check overlap.
2. **One incumbent.** The observation mechanism is tied to the unconstrained V1
   policy; another incumbent would produce a different selected sample.
3. **Simple outcome model.** The AIPW model uses `p_fraud` and amount only.
4. **No unobserved confounding.** The simulation assumes the propensity model
   is correct; real selection can depend on unmeasured variables.
5. **One test window.** G4 is an exploratory re-analysis, not an independent
   confirmation.
6. **No production claim.** A correctable simulation does not establish
   operational validity.

---

## 9. Protocol compliance

| Requirement | G4 |
|---|---|
| Decision and estimand | §0 |
| Competing hypotheses | §1 (H0/H1) |
| Data provenance | §2.1 |
| Split and reuse label | Frozen G1a test; exploratory |
| Baseline | Capacity-aware fair threshold |
| Primary and counter-metrics | Bias, relative bias, RMSE |
| Pre-registration before execution | This document |
| Estimators | Naive, IPW, AIPW |
| Negative result allowed | §5 (not identified) |
| Reproducibility | Seed 42; code commit in JSON |
| Limits | §8 |

---

## 10. Amendments

| Date | Amendment | Reason | Results seen? |
|---|---|---|---|
| A1 | 2026-12-05 | Verdict uses the best corrected estimator, not the naive estimate | The naive estimate is the bias being corrected; using it as a kill trigger would prevent a successful correction from being recognized. No G4 result had been seen. | No |

**Disclosure added 2026-12-07.** With **known** propensities and positivity, IPW
is design-unbiased and AIPW is consistent; the recovery is an **identity**, not
an empirical test of a real correction. The worst corrected relative bias is
**1.15%** (best-of was 0.98%). The verdict is therefore reported as
**known-propensity identity**, not as a real-queue "selection-correctable"
result. The empirical contribution is the naive bias magnitude
(1.96–6.58pp). Real-queue validity remains **not established**.
