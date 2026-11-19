# V3 Pilot — Pre-Registered Protocol

> **Status (2026-11-19): SUPERSEDED — do not run as written.**
> This pilot evaluates a **transaction** policy on BAF. BAF is **account-opening**
> data; the corrected flagship is audit-ready evaluation of account-opening
> fraud policies under selective and delayed labels. The decision memo is
> [`reports/Philippine fintech fraud problem evidence.md`](../../reports/Philippine%20fintech%20fraud%20problem%20evidence.md).
> This protocol is kept for history; the new pilot spec will replace it.

**Status:** Frozen before the final run.
**Date:** 2026-11-19.
**Owner:** Ken Ira Lacson Talingting.
**Predecessor:** `delayed-label-fraud-decisioning` v2.1.
**Purpose:** Decide whether the V3 premise is real before building the package.

---

## 1. Decision this pilot informs

V3 asks whether offline evaluation of a fraud policy is trustworthy when the
logging policy chooses which transactions are labeled and labels arrive late.

The pilot answers one go/no-go question:

> Under a realistic action-dependent observation mechanism, is the naive
> labeled-subset estimate materially biased, and can a corrected estimator
> recover the true policy value?

It is a **premise test**, not the paper. It does not build the CLI, the
replication, or the full estimator suite.

**Decision rule (pre-registered):**

| Outcome | Verdict |
|---|---|
| Naive relative bias > 5% in the main scenario, **or** at least one pairwise policy-rank inversion vs the true ranking | Premise is real; proceed to full V3 |
| Premise real **and** at least one corrected estimator has relative bias <= 5% and 95% CI coverage >= 80% | Correction is credible; build the tool and replication |
| Premise real but no corrected estimator meets the bar | Narrow to a diagnostic / logging-protocol paper |
| Naive relative bias <= 5% and no rank inversion | Premise is weak; pivot per Proposal §11 |

The 5% threshold is relative to the policy's true value. The pilot also reports
absolute bias and the cost of misranking, because a relative threshold near a
small policy value can be misleading.

---

## 2. Estimand and identification

### 2.1 Target

For a deterministic policy `pi` that maps transaction features `X` to an action
`A` in `{approve, review, block}`:

```
V(pi) = E[ C(pi(X), Y) ]
```

over the evaluation population. `Y` is the true fraud label. `C(a, y)` is the
frozen V2 realized-cost function. This is a **counterfactual policy value under
a stated observation model**, not a causal deployment effect.

### 2.2 Observation

Let `M = 1` if the label is observed and resolved by the evaluation cutoff.
The identifying assumption is:

```
M  independent of  Y  given  (X, A0)
```

where `A0` is the logging action. The pilot makes the assumption true by
construction. The observation probability

```
e(X, A0) = P(M = 1 | X, A0)
```

is known by design. Under the assumption:

```
E[ C(pi(X), Y) ]
  = E[ (M / e(X, A0)) * C(pi(X), Y) ]
```

because `E[M | X, A0, Y] = e(X, A0)`. The audit arm guarantees `e > 0` in the
approve region, so positivity holds. This is a **missing-outcome** problem: a
labeled row reveals `Y`, so the cost of *any* action can be computed for that
row. It is not the standard logged-bandit problem, where only the logged
action's reward is observed.

### 2.3 What is deliberately not identified

- Outcome-dependent observation (chargebacks): if `M` depends on `Y`, the
  action-only propensity is insufficient. Extension, not pilot.
- Outcome-dependent delay: if fraud labels arrive faster or slower, the
  censoring mechanism is informative. Extension, not pilot.
- Deployment effects: the candidate policy is evaluated on a fixed population.
  No claim about how fraudsters would respond.

---

## 3. Data

| Item | Choice |
|---|---|
| Primary dataset | BAF `Base.csv` (Bank Account Fraud), 1,000,000 rows |
| Evaluation window | Months 5-6, `data/processed/scored_test.parquet`, 227,491 rows |
| Labels | `fraud_bool`, known ground truth; base rate 1.2576% |
| Amount | `amount_proxy = proposed_credit_limit` |
| Scores | Frozen V2 scores: `p_fraud` (logistic regression, V2 selected) and `p_fraud_lgbm` (LightGBM) |
| Score provenance | Trained on months 0-2, validated on 3-4; no evaluation labels used |
| Cost matrix | `configs/costs.yaml`: amount-scaled fraud loss rate 0.0019187869, false-positive cost 0.1, review cost 0.02, residual fraud loss 0.3 |
| Replication | IEEE-CIS, pre-registered for the next phase; not in this pilot |

The V2 `observed` and `label_month` columns are **ignored**. V3 simulates its
own observation mechanism. The true `fraud_bool` is used only for ground truth
and for the estimators' labeled rows.

---

## 4. Data-generating process

### 4.1 Policies

`A = argmin` of expected cost over `{approve, review, block}`, with a review
capacity cap. The cap keeps the top-`K` review-band rows by savings and reroutes
the overflow by the approve-vs-block argmin. This is the V2 policy, unchanged.

| Policy | Score | Review capacity | Role |
|---|---|---:|---|
| `incumbent` | `p_fraud` (LR) | 2% | Logging policy and self-evaluation case |
| `better_model` | `p_fraud_lgbm` | 2% | Same capacity, stronger score |
| `aggressive_approve` | `p_fraud_lgbm` | 0.5% | Fewer reviews; explores approve region |
| `strict_review` | `p_fraud_lgbm` | 10% | More reviews; better true value |

The logging policy is always the `incumbent` unless a scenario changes the cost
matrix. The candidate policies are evaluated on the same population.

### 4.2 Decision time and delay

- Decision day `T`: uniform within month 5 (`[0, 30)`) or month 6 (`[30, 60)`).
- Delay `D ~ LogNormal(median = 30 days, sigma = 0.6)`, independent of `Y` and
  `A0` given `T`.
- Evaluation cutoff: day 90 (end of month 7).
- Resolved: `R = 1{T + D <= 90}`. The resolution probability `p_R(T)` is the
  lognormal CDF evaluated at `90 - T`.

### 4.3 Label-observation channels

| Channel | Applies to | Probability |
|---|---|---:|
| Investigation | `review` | 0.95 |
| Investigation | `block` | 0.90 |
| Investigation | `approve` | 0 |
| Servicing / dispute | `approve` | 0.01 |
| Random audit | all actions | 0.01 (main scenario) |

Channels are independent draws. A row is examined if any channel fires. The row
is observed if it is examined **and** resolved:

```
M = R * (I or S or A)
e(X, A0) = p_R(T) * [1 - (1 - kappa_A0) * (1 - q_A0) * (1 - rho)]
```

where `kappa` is the investigation rate, `q` the servicing rate, and `rho` the
audit rate. The audit arm is the positivity device for approved transactions.

The main scenario yields roughly 4-5% observed labels. Review and block rows are
well observed; approved rows are sparsely observed. This is the selection
mechanism under test.

---

## 5. Estimators

All estimators target `V(pi)` for each candidate policy. `n` is the full
evaluation population.

| Estimator | Definition |
|---|---|
| **Naive** | `mean(C_i(pi) | M_i = 1)` |
| **IPW-HT** | `(1/n) * sum_i (M_i / e_i) * C_i(pi)` |
| **IPW-Hajek** | `sum_i (M_i / e_i) C_i(pi) / sum_i (M_i / e_i)` |
| **Audit-only** | weighted mean of `C_i(pi)` over `audit_i = 1 and R_i = 1`, weight `1 / p_R(T_i)` |
| **DR** | `(1/n) sum_i mu_hat(X_i, pi) + (1/n) sum_i (M_i / e_i) [C_i(pi) - mu_hat(X_i, pi)]` |
| **Oracle** | `mean(C_i(pi))` over all rows; reference only, not an estimator |

### 5.1 DR outcome model

`mu_hat(X, a)` is the expected cost of action `a` given features, computed from
an estimated fraud probability `p_hat(X)`:

```
mu_hat(X, approve) = p_hat * amount * fraud_loss_rate
mu_hat(X, review)  = review_cost + p_hat * residual_fraud_loss
mu_hat(X, block)   = (1 - p_hat) * false_positive_cost
```

`p_hat` is a logistic regression with L2 penalty `C = 0.5`, `max_iter = 300`,
fit on the observed rows with sample weights `1 / e_i`, 5-fold cross-fitted.
Features: `p_fraud`, `p_fraud_rf`, `p_fraud_lgbm`, `customer_age`,
`credit_risk_score`, `velocity_6h`, `velocity_24h`, `velocity_4w`,
`bank_months_count`, `zip_count_4w`, `session_length_in_minutes`,
`log1p(amount_proxy)`, `month`. All are available at decision time. No
post-decision field, no label, no observation flag.

The DR residual uses `C_i(pi)` for every observed row, not only rows where
`A0 = pi`. The label identifies the counterfactual cost for any action; the
restriction to `A0 = pi` is only required when the logged action's reward is the
only observable one.

### 5.2 Standard errors and coverage

- Naive: `sd(C_obs) / sqrt(n_obs)`.
- IPW-HT: influence values `psi_i = (M_i/e_i) C_i - V_HT`; `SE = sd(psi)/sqrt(n)`.
- IPW-Hajek: delta-method influence values around the Hajek value.
- Audit-only: ratio influence values with weights `1/p_R`.
- DR: `psi_i = mu_hat_i + (M_i/e_i)(C_i - mu_hat_i) - V_DR`; `SE = sd(psi)/sqrt(n)`.
- Coverage: 95% CI `V_hat +/- 1.96 SE` contains the true value.

The SEs treat the outcome model as fixed. They do not include model-selection
uncertainty. This is a limitation, stated in the report.

### 5.3 What is not in the pilot

- IPCW with an estimated survival model. The propensity already includes
  `p_R(T)`, so the pilot's IPW is a known-censoring IPCW. An estimated-delay
  variant is a V3 extension.
- Estimated propensities. The pilot uses oracle propensities to isolate
  estimator behavior. A real team must estimate them; that is a V3 extension.
- Outcome-dependent observation or delay.
- Candidate policy training. Scores are frozen from V2.

---

## 6. Metrics

For each scenario, policy, and estimator, over `R` Monte Carlo replications:

| Metric | Definition |
|---|---|
| Bias | `mean(V_hat) - V_true` |
| Relative bias | `bias / V_true` |
| RMSE | `sqrt(mean((V_hat - V_true)^2))` |
| 95% CI coverage | fraction of replications whose CI contains `V_true` |
| Mean SE | mean of the estimated standard errors |
| ESS | `(sum w)^2 / sum w^2` for IPW weights |
| Max weight | `max(1/e)` among observed rows |
| Overlap | fraction of rows with `e < 0.01`, quantiles of `e` |

Ranking metrics, computed per replication across the four policies:

| Metric | Definition |
|---|---|
| Spearman rho | rank correlation between estimated and true policy values |
| Pairwise inversions | number of policy pairs ordered differently from the truth |
| P(select true best) | fraction of replications where the lowest estimate is the true best policy |
| Cost of misranking | `V_true(estimated best) - V_true(true best)`; zero if correct |

**Bias decomposition (simulation-only diagnostic):**

To separate action selection from censoring, the pilot also computes oracle
means that a real team could not compute:

- `naive_observed`: the actual naive estimator.
- `naive_resolved`: mean cost over all resolved rows, ignoring whether they
  were examined. Isolates censoring.
- `naive_selected`: mean cost over all examined rows, ignoring resolution.
  Isolates action selection.
- `oracle`: mean cost over all rows.

This decomposition explains the mechanism. It is not an estimator and must not
be reported as one.

**Monte Carlo precision:** report the Monte Carlo standard error of the mean
estimate (`sd(V_hat)/sqrt(R)`). A result is only interpreted if the MC SE is
small relative to the effect.

---

## 7. Scenario grid

All scenarios use the main observation model unless the column changes it.
Common random numbers are used within a scenario: the same delay, audit, and
channel draws are shared across estimators.

| ID | Audit | Candidate capacity | Delay median | False-positive cost | Reps | Purpose |
|---|---:|---:|---:|---:|---:|---|
| `main` | 1% | 2% | 30 d | 0.1 | 200 | Headline |
| `audit_0` | 0% | 2% | 30 d | 0.1 | 100 | Value of the audit arm |
| `audit_05` | 0.5% | 2% | 30 d | 0.1 | 100 | Audit sweep |
| `audit_2` | 2% | 2% | 30 d | 0.1 | 100 | Audit sweep |
| `capacity_1` | 1% | 1% | 30 d | 0.1 | 100 | Candidate capacity |
| `capacity_5` | 1% | 5% | 30 d | 0.1 | 100 | Candidate capacity |
| `capacity_10` | 1% | 10% | 30 d | 0.1 | 100 | Candidate capacity |
| `delay_0` | 1% | 2% | 0.5 d | 0.1 | 100 | No delay control |
| `delay_2` | 1% | 2% | 60 d | 0.1 | 100 | Longer delay |
| `delay_3` | 1% | 2% | 90 d | 0.1 | 100 | Severe censoring |
| `fpc_001` | 1% | 2% | 30 d | 0.01 | 100 | Direction check: cheap block |
| `fpc_100` | 1% | 2% | 30 d | 1.00 | 100 | Direction check: expensive block |

The logging policy uses the scenario's cost matrix and a 2% review capacity in
every scenario. The candidate capacity varies only in the capacity scenarios.
The cost-matrix scenarios rebuild both the logging and candidate policies, so
the observation mechanism changes with the policy; this is intentional.

---

## 8. Falsification and negative controls

These are run before interpreting the headline. A failure is a bug or a
violation of the identifying assumption, not a finding.

| ID | Test | Pass criterion |
|---|---|---|
| F1 | Full observation: `kappa=1`, `q=1`, `rho=1`, delay 0 | Naive = IPW = DR = oracle to machine precision |
| F2 | Full audit, no delay: `rho=1`, delay 0 | All corrected estimators equal the oracle |
| F3 | Known-propensity recovery | Mean IPW across reps within 2 MC SE of the true value |
| F4 | Label permutation | Permuting `Y` leaves policy actions unchanged; estimates track the permuted truth; no leakage |
| F5 | Audit-only at 10% audit | Unbiased within 2 SE; coverage near nominal |
| F6 | Monte Carlo convergence | MC SE of the main-scenario bias < 1% of the true value |
| F7 | Capacity | Review count <= `ceil(capacity * n)` in every scenario |
| F8 | No label leakage | Policy actions are a deterministic function of scores and amounts only |

F1-F2 are unit-test level. F3-F8 are reported in the pilot output.

---

## 9. Calibration disclosure

A 30-replication exploratory run (seed `20261119`) was used to validate the
simulation code and to size the Monte Carlo. It is **not** part of the evidence.
It showed a large naive bias and a rank inversion between the incumbent and the
better-model policy. The final run uses seed `20261120` and the grid above. The
main scenario is therefore not a blind pre-registration; the sweep, the
negative controls, and the direction checks are confirmatory. The paper must
disclose this.

---

## 10. Reproducibility

- Master seed: `20261120`.
- Per-scenario seed: `master_seed + 1000 * scenario_index`.
- Per-replication outcome-model fold seed: `scenario_seed + rep`.
- Package versions and git commit are written to the JSON output.
- The pilot is run with `python -m src.v3.pilot --config configs/v3_pilot.yaml`.
- The JSON is the source of truth; the Markdown report is generated from it.

---

## 11. What would change the conclusion

- The naive bias is small in every scenario, not just the main one.
- The rank inversion disappears when the candidate policies are restricted to a
  narrow capacity range.
- The corrected estimators only work because the propensities are oracle-known;
  a propensity-estimation check would remove the advantage. This is not tested
  in the pilot and is the main threat to external validity.
- The direction of the bias is entirely a cost-matrix artifact. The `fpc`
  scenarios test this; if the sign flips with `false_positive_cost`, the paper
  must frame the result as "the sign depends on the cost structure," not
  "naive evaluation flatters the incumbent."
- The audit arm is doing all the work; without it, positivity fails. The
  `audit_0` scenario tests the variance cost, not the identification failure,
  because the servicing channel remains.

---

## 12. Non-goals

- No `fraudlab` package, CLI, or HTML report.
- No IEEE-CIS replication.
- No candidate policy training.
- No outcome-dependent chargebacks.
- No survival/IPCW model with estimated delay.
- No propensity estimation.
- No causal deployment claim.
- No new cost matrix, no classifier search, no new BAF split.

---

## 13. Claim ledger (filled after the run)

| Claim | Status | Evidence | What would change it |
|---|---|---|---|
| _pending_ | | | |
