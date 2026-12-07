# Auditing Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress: Capacity, Delayed and Selective Labels, Temporal Dependence, and Cost Misspecification

**Ken Ira Lacson Talingting**  
College of Computing and Information Technologies  
National University Philippines  
Manila, Philippines

Version 3.1.0 — 2026-12-05

---

## Abstract

Financial machine-learning systems make decisions before their labels arrive.
They operate under asymmetric costs, finite review capacity, censored and
selective observation, distribution drift, and uncertain cost parameters. A
model can pass calibration and still support a decision claim that should not be
believed. This paper presents a **decision-reliability audit** of a
cost-sensitive account-opening fraud policy on the Bank Account Fraud (BAF)
dataset. The audit has seven gates: construct, labels, time, probability,
decision, stress, and evidence.

The project's own correction motivates the framework. The original V1 headline
of **57.91%** lower cost than a 0.5 cut-off falls to **22.29%** (95% CI
[19.71%, 24.95%]) against the best fair cost-optimal baseline. Most of the
original gap was threshold placement, not modeling. We then run five
pre-registered stress audits. At **2% review capacity**, the policy beats a
capacity-aware fair baseline by **16.55%** (95% CI [14.09%, 19.10%]). On a
**2-month delay** split, it beats the analogous comparator by **17.67%**
[15.10%, 20.14%]. Both results are **exploratory re-analyses** because the test
windows were already used, and both are **tail-driven**: the top 1% of
applications account for 99.0% and 97.2% of the positive cost difference. A
temporal-dependence audit finds the row interval adequate **within month**
(permutation p = 0.19; widest block CI [14.13%, 19.03%]), but between-month
dependence is **not identified** from two months. A 125-cell
cost-misspecification grid finds the fixed policy beats the baseline in every
cell, but its worst **capacity-matched** regret is **22.51%**, so the fixed
deployment is cost-sensitive; the re-optimized rule class wins every cell. A
selective-label scoping simulation finds the naive observed-only estimate
optimistic by **1.96–6.58 percentage points**; inverse-propensity weighting and
AIPW recover the full-label truth when propensities are known, but a real review
queue requires estimated propensities and overlap diagnostics.

The contribution is not a new classifier and not a production fraud system. It
is a reusable reliability audit, an honest claim ledger, and a reproducible
case study showing how a headline can survive operational stress tests and
still fail an evidence audit.

**Keywords** — decision reliability, cost-sensitive learning, fraud
detection, account opening, delayed labels, selective labels, calibration,
temporal validation, block bootstrap, model risk.

---

## 1. Introduction

A fraud decision is made before the outcome is known. An application must be
approved, reviewed, or rejected in an operational window measured in seconds or
minutes; the fraud label may not arrive for weeks. The label can be censored
when the observation window closes, and it can be selective when only reviewed
cases are investigated. The costs of the two error types are asymmetric, the
review queue is finite, and the cost matrix itself is an assumption. Under these
conditions, the central question is not "how accurate is the classifier?" but
"when should anyone believe the decision claim?"

This paper treats that question as a measurement problem. A decision claim is
**decision-reliable** when it survives an adversarial audit of the decision
construct, the labels, the time order, the probability, the cost model, the
operating stress, and the evidence. The audit is claim-relative: the same policy
can be reliable for "lower cost than approve-all" and unreliable for "lower cost
than the best cost-optimal rule."

The motivating example is the project's own correction. V1 reported a **57.91%**
cost reduction against a 0.5 cut-off. At a 1.1% base rate, a 0.5 cut-off is
almost approve-all, so the comparison measured threshold placement rather than
policy value. Against the best fair cost-optimal baseline, the advantage is
**22.29%** [19.71%, 24.95%]. The correction is not a failure to hide; it is the
strongest evidence for the framework. A result can pass operational stress tests
and still fail an evidence audit. **Robustness is not reliability.**

A second construct error reinforces the point. BAF is one million online
**bank-account applications**, not transaction authorization data. The original
narrative described rows as transactions and used `proposed_credit_limit` as a
transaction-amount proxy. The numerical result remains a valid account-opening
study, but the framing was wrong. Construct validity is the first gate for a
reason.

### A. Contributions

This paper makes six contributions.

1. **A seven-gate reliability audit.** R1–R7 formalize construct, label, time,
   probability, decision, stress, and evidence validity as a conjunctive
   checklist with explicit failure modes.
2. **A fair-baseline correction.** The unconstrained policy advantage is
   restated from the inflated 57.91% to 22.29% against the strongest fair
   baseline, with a sequential decomposition of the gain.
3. **Capacity and delay stress audits.** G1a and G1b compare the policy against
   a capacity-aware fair baseline at 2% review capacity, on the 1-month and
   2-month splits. Both meet the pre-registered survival rule, but both are
   exploratory and tail-driven.
4. **A temporal-dependence audit.** G2 uses a circular block bootstrap and a
   within-month permutation null. The row interval is adequate within month;
   between-month dependence is not identified from two months.
5. **A cost-misspecification frontier.** G3 evaluates 125 fixed-rule cost cells
   and 27 re-optimized cells against a capacity-matched oracle. The fixed
   policy beats the baseline everywhere but is cost-sensitive; the re-optimized
   rule class is robust.
6. **A selective-label scoping study.** G4 simulates an incumbent review queue
   with known action- and risk-dependent propensities. The naive observed-only
   estimate is optimistic by 1.96–6.58pp; IPW and AIPW recover the full-label
   truth, while real-queue validity remains unestablished.

### B. Findings in brief

The unconstrained fair-baseline advantage is 22.29%. At 2% capacity it is
16.55%; on the 2-month split it is 17.67%. G2 finds no material within-month
dependence in the G1a interval, but cannot identify between-month dependence.
G3 finds a 100% win rate against the baseline in both grids, but a worst
capacity-matched regret of 22.51%, so the fixed deployment is conditional while
the rule class is robust. G4 finds the naive selective-label estimate optimistic
by 1.96–6.58pp; known-propensity correction recovers the 16.55% truth, but
real-queue validity is not established. The results are concentrated in a small
share of high-cost applications; they are not broad-based average-case
improvements.

### C. Scope

The paper is a research and measurement study. It is not a production fraud
system, not a claim about any bank or proprietary dataset, and not an
independent out-of-sample confirmation. All stress results are exploratory
re-analyses on used test windows. The cost matrix is an assumption. The paper
does not claim causal effects, external validity, or regulatory certification.

---

## 2. Related Work

### A. Cost-Sensitive Learning and Decision Curves

Cost-sensitive learning reframes classification around the asymmetric cost of
errors rather than the symmetric error rate [1]. Elkan formalized the
Bayes-optimal decision rule under an arbitrary cost matrix: the optimal
threshold on the posterior probability is a function of the cost ratio, not a
fixed value such as 0.5 [1]. Decision-curve analysis makes the same point in a
clinical setting, evaluating a prediction model over a range of threshold
preferences rather than at a single operating point [11]. In fraud, approving a
fraudulent application exposes the institution to the fraud loss, while
rejecting a legitimate one creates friction and lost business. A classifier
optimized for accuracy or F1 treats these errors as symmetric and selects the
wrong operating point. This is the foundation of the decision-centric framing:
the classifier is an input; the policy is the object of study.

### B. Delayed, Censored, and Selective Labels

Chapelle modeled delayed feedback in display advertising as a survival problem,
estimating conversion rates under an unknown delay distribution rather than
assuming the label is either present or absent [2]. Fraud shares the structural
property that a decision must be made before the outcome is known, but the
label is often censored rather than merely delayed: when the observation window
closes before a chargeback or investigation resolves, the outcome is missing,
not negative [3]. Treating censored labels as negatives biases the classifier
toward under-detection and inflates apparent precision.

A second problem is selective observation. When the incumbent policy chooses
which cases to review, the labeled set is a biased sample of the population.
Lakkaraju et al. formalized the selective-labels problem and showed that
evaluating a policy on the observed subset can reverse its apparent ranking
[5]. Off-policy evaluation provides estimators for the counterfactual
performance of a policy using logged decisions and propensities [6], [7]. This
paper scopes that problem with a pre-registered simulation. It compares a naive
observed-only estimate with inverse-propensity weighting and augmented IPW
under known action- and risk-dependent propensities, and reports the bias
direction and magnitude. It does not estimate a real queue's propensities or
claim operational validity; those require logged review decisions and overlap
diagnostics.

### C. Calibration

Dal Pozzolo et al. showed that probability calibration degrades under severe
class imbalance and that uncalibrated scores undermine downstream
cost-sensitive thresholds [4]. The expected cost of each action is linear in the
predicted probability, so an uncalibrated score produces wrong expected costs
and therefore wrong decisions. Modern calibration work shows that even
high-capacity classifiers can be badly calibrated despite good discrimination
[10]. This paper treats calibration as a gate rather than a diagnostic: ECE
must be below 0.05 on the validation window, or a documented calibration step
must bring it below. A classifier that fails the gate is rejected as a policy
input regardless of its ranking performance.

### D. Fraud Benchmarks and Temporal Evaluation

The Bank Account Fraud dataset was introduced as a realistic, temporal,
imbalanced benchmark for machine-learning evaluation [3]. It includes a month
index that supports chronological splitting, a mixed-type feature set that
reflects account-application data, and documented biases that make it suitable
for stress-testing evaluation protocols rather than only ranking models. We use
BAF because its month-level granularity supports a defensible delay simulation,
its approximately 1.1% fraud rate forces the cost asymmetry to matter, and its
public availability makes the results reproducible.

Leakage is a first-order threat in temporal and behavioral data. Kaufman et al.
formalized leakage as the introduction of information about the target that
would not be available at prediction time, and showed how preprocessing,
entity overlap, and target construction can produce optimistic estimates [9].
The present protocol uses chronological splits, fits preprocessing within each
training window, excludes post-decision fields, and records the construct
correction that BAF is account-opening rather than transaction data.

### E. Model Risk, Audit, and Technical Debt

Sculley et al. describe machine-learning systems as accumulating hidden
technical debt at the boundaries between data, models, and configuration [12].
The reliability audit in this paper is a response to that boundary problem: it
treats the cost matrix, the baseline, the label process, and the evaluation
window as part of the claim, not as external details. In the Philippine
context, BSP Circular 1170 governs eKYC and digital identity proofing [13], BSP
Circular 1213 requires calibration, stress testing, independent review, and
audit for fraud management systems [14], and RA 12010 ties inadequate controls
to restitution [15]. These instruments create a demand for evaluation methods
without prescribing one. The audit protocol is a candidate measurement layer,
not a compliance certification.

### F. The Gap

Existing work tends to evaluate either classifiers or policies, but rarely the
**evidence** for a policy claim under a joint set of operational stresses.
Studies on imbalanced fraud data often optimize ranking metrics without
connecting them to operational cost. Studies on cost-sensitive learning often
assume the label is available at decision time. Studies on delayed feedback
often focus on advertising, where the delay distribution is better understood.
Studies on selective labels and off-policy evaluation provide the right
statistical tools, but are rarely combined with fair baselines, capacity
constraints, dependence-aware intervals, and a written claim ledger on a public
fraud benchmark.

This paper bridges those threads by treating the decision claim as the object
of study. It contributes a reusable audit protocol, a fair-baseline correction,
five pre-registered stress audits, and a reproducibility package. It does not
claim a novel classifier; expected-cost minimization is standard. The
contribution is the discipline that surrounds it.

---

## 3. The Reliability Framework

### A. Definition

A decision policy is **decision-reliable** for a stated claim when its measured
advantage survives an adversarial audit of seven gates:

1. **R1 Construct.** The decision unit, action set, and population match the
   data-generating process.
2. **R2 Labels.** Delay, censoring, selection, and noise are represented or
   bounded.
3. **R3 Time.** Features are point-in-time and the split is chronological.
4. **R4 Probability.** The score means what the expected-cost rule assumes.
5. **R5 Decision.** Costs, actions, and capacity are explicit and stress-tested.
6. **R6 Stress.** The advantage survives capacity, delay, drift, retraining,
   and subgroup variation.
7. **R7 Evidence.** The baseline is the strongest fair one, the uncertainty is
   appropriate, and the claim is reproducible.

The gates are sequential in presentation but **conjunctive in verdict**. A
failure at any gate blocks the claim. R7 can invalidate a result that passed
R1–R6; that is exactly what happened in this project.

### B. Three Layers

**Table 1. Three layers of decision reliability.**

| Layer | Question | Typical failure |
|---|---|---|
| Prediction reliability | Is `p` calibrated and discriminative? | Good AUC, wrong probabilities |
| Decision reliability | Does the policy minimize cost under the operating constraints? | Right probabilities, wrong action set or cost model |
| Evidence reliability | Would the measured advantage survive a fair comparison and a re-run? | Right policy, weak baseline, optimistic interval |

The course-era project spent most of its effort on the first two layers. The
flagship continuation makes the third the primary object.

### C. What Reliability Is Not

Reliability is not accuracy, AUC, F1, or calibration alone. It is not "the model
generalizes" in the abstract. It is not a compliance certification or a
production-readiness claim. It is not a guarantee that the policy is optimal. It
is a judgment that the evidence for the policy is adequate for the stated
decision, and it is always relative to a claim.

---

## 4. Data and Decision Problem

### A. Dataset and Construct Correction

BAF contains 1,000,000 online bank-account applications, 32 raw features, and
approximately 1.1% fraud. The dataset is built around identity-theft and
fictional-identity fraud. It is **account-opening** data, not transaction
authorization data. The row identifier is `transaction_id` in the code, but the
decision unit in this paper is an application. `proposed_credit_limit` is used
as an amount proxy; it is not a transaction amount. The construct correction is
recorded in `ARCHIVE.md` and applies to every result in this paper.

Twenty-eight features are used after excluding the row identifier, target,
split fields, amount fields, and post-decision fields. The categorical features
are `payment_type`, `employment_status`, `housing_status`, `source`, and
`device_os`. The dataset is public and is not redistributed with this
repository.

### B. Delay, Censoring, and Splits

The primary regime uses a one-month delay. `decision_time = month` and
`label_time = month + 1`; a label is observed if `label_time <= 7`. The
chronological split is:

**Table 2. Chronological splits for the one-month delay regime.**

| Split | Months | Rows | Fraud rate | Purpose |
|---|---|---:|---:|---|
| Train | 0–2 | 397,039 | 0.9813% | Fit classifier and preprocessing |
| Validation | 3–4 | 278,627 | 1.0207% | Calibration gate and tuning |
| Test | 5–6 | 227,491 | 1.2576% | Policy evaluation |
| Censored | 7 | 96,843 | — | Excluded and counted |

The censored month is 9.68% of the dataset. Censored labels are never treated
as negatives. The two-month delay regime uses `label_time = month + 2`, which
observes months 0–5 and censors months 6–7. Its split is train 0–1 (260,060
rows), validation 2–3 (287,915), test 4–5 (247,014), censored 6–7 (205,011,
20.50%). The two-month split is a re-development check, not a like-for-like
delay comparison: the training window is smaller and the classifier is
retrained.

### C. Cost Matrix

The policy uses a frozen cost matrix:

**Table 3. Frozen cost matrix.**

| Parameter | Value |
|---|---:|
| False-positive cost | 0.1 |
| Review cost | 0.02 |
| Residual fraud loss after review | 0.3 |
| Amount-scaled fraud-loss rate | 0.0019187869 |
| Mean amount proxy on train | 521.1626 |

The fraud-loss rate is the inverse of the mean amount proxy on the training
window. It is a modeling assumption, not a measured operational cost. The cost
matrix is stress-tested in the original 2× one-at-a-time sweep and in the G3
joint frontier.

### D. Decision Policy

Given a calibrated probability `p` and an amount proxy `m`, the policy computes
the expected cost of each action:

```text
E[cost(approve)] = p * a * fraud_loss_rate
E[cost(review)]  = review_cost + p * residual_fraud_loss
E[cost(block)]   = (1 - p) * false_positive_cost
action           = argmin over {approve, review, block}
```

Here `A`, `R`, and `B` denote approve, review, and block; `λ` is the
amount-scaled fraud-loss rate; `c_R` is the review cost; `ρ` is the residual
fraud loss after review; and `c_F` is the false-positive cost.

The argmin rule is the source of truth. Derived thresholds are a diagnostic
view only. The classifier is a logistic regression selected under a
pre-registered noise-band guard. LightGBM had a slightly lower cross-validated
realized cost, but the gap was 1.07% relative, below the 5% threshold; the tie
was broken by simplicity. The selected classifier is
`LogisticRegression(C=10.0, max_iter=1000)`. Validation ECE is 0.0033. The
classifiers are implemented with scikit-learn [16]; LightGBM uses its own
implementation [17].

### E. Baselines

The paper uses three comparators:

1. **Frozen V2.1 fair baseline.** A two-threshold rule tuned on validation
   without capacity; thresholds are then frozen and applied to test. This is
   the fair comparator for the unconstrained result.
2. **Capacity-aware fair baseline.** A two-threshold rule tuned on validation
   under the same capacity fraction, with the highest-risk rows reviewed first
   and overflow approved. This is the primary G1a/G1b comparator.
3. **LGBM + 0.5.** The naive operating point from V1; it is reported for
   continuity and reproduction, not as a fair comparator.

The baseline family is deliberately simple. The paper asks whether the policy
beats the best simple rule a competent team could deploy, not whether it beats
the weakest threshold.

---

## 5. Methods

### A. Fair-Baseline Correction

The V2.1 ablation tunes a cost-optimal single threshold and a cost-optimal
two-threshold rule on the validation window using realized cost, then applies
the thresholds unchanged to test. The two-threshold rule is:

```text
approve if p < t_lo
review  if t_lo <= p < t_hi
block   if p >= t_hi
```

The fair thresholds are `t_lo = 0.0239250180`, `t_hi = 0.2757056296`. On test,
the rule costs 0.009640 per application; the deployed policy costs 0.007491.
The relative advantage is 22.29% [19.71%, 24.95%], computed with a paired
bootstrap over 2,000 test-row resamples (seed 42) [18]. The 57.91% figure
against a 0.5 cut-off is retained only as a disclosed inflated comparison.

The gain decomposes sequentially, not additively:

**Table 4. Sequential cost decomposition of the fair-baseline correction.**

| Step | Cost per application | Reduction vs previous step |
|---|---:|---:|
| Approve-all | 0.018928 | — |
| + cost-optimal single threshold | 0.012512 | 33.89% |
| + review action (two thresholds) | 0.009640 | 22.96% |
| + amount-conditioned loss (deployed) | 0.007491 | 22.29% |

The final reduction is the product of the steps, not their sum. Most of the
original 57.91% gap was threshold placement, not modeling.

### B. G1a: Capacity Audit

The policy's unconstrained review band includes 21,371 of 227,491 test rows
(9.39%). A real review team cannot review 9.4% of applications at that scale.
G1a caps the review queue at `K = ceil(0.02 × 227,491) = 4,550`.

The policy and the baseline use different capacity-allocation rules because
they are different decision rules:

- **Policy.** Rank the argmin review band by
  `min(c_approve, c_block) - c_review` descending; keep the top K; overflow to
  the cheaper non-review action.
- **Two-threshold baseline.** Rank the threshold review band by `p` descending;
  keep the top K; overflow is approved. Rows below `t_lo` are approved; rows at
  or above `t_hi` are blocked. This preserves the threshold structure.

The capacity-aware baseline is tuned on validation under
`K_val = ceil(0.02 × 278,627) = 5,573`, using 100 quantile-spaced cut points.
The selected thresholds are frozen and applied to test under `K = 4,550`.
Comparator B is the frozen V2.1 fair baseline with the same capacity override.

The audit reports a paired row bootstrap (2,000 iterations, seed 42), a
month-stratified bootstrap as a dependence diagnostic, action distributions,
review utilization, and a top-1% concentration diagnostic. A 200-point grid
sensitivity checks whether the result is a coarse-grid artifact.

### C. G1b: Delay Audit

G1b repeats the capacity audit on the two-month split. The H2 pipeline selected
LogisticRegression with a top gap of 2.97% relative to LightGBM, below the 5%
noise band. The selected config is reused, not re-opened. The test capacity is
`K = ceil(0.02 × 247,014) = 4,941`; the validation capacity for tuning is
`K_val = ceil(0.02 × 287,915) = 5,759`.

Comparator A is the capacity-aware two-threshold baseline tuned on validation
under the same capacity fraction. Comparator B is the H2 unconstrained fair
two-threshold baseline, capacity-capped at test. The H2 reproduction is checked
before the fair comparison: policy cost 0.007289, strongest baseline 0.017386,
advantage 58.08%, ECE 0.003476, Brier 0.008426, and all split counts must match.
The result is a re-development check, not a like-for-like delay comparison.

### D. G2: Temporal-Dependence Audit

The paired row bootstrap assumes exchangeable rows. G2 audits that assumption
using the G1a per-row cost difference `d_i = c_A(i) - c_policy(i)`.

The primary estimator is a circular moving block bootstrap within each month
[8]. For each block length `L ∈ {250, 500, 1000, 2275, 5000}`, blocks of consecutive
rows are resampled with replacement within each month, concatenated, and
truncated to the original month length. The relative advantage is recomputed on
2,000 resamples (seed 42). The widest interval across the pre-registered grid
is reported as a **robustness bound**, not a nominal 95% confidence interval,
because the block length is not identified from two months without day-level
timestamps.

A within-month permutation null tests whether the observed order has more
block-level variance than random order. For each `L`, the block-variance
statistic is computed on the observed order and on 1,000 within-month
permutations (seed 42); the p-value is the fraction of permuted statistics at
least as large as the observed. A month-cluster diagnostic resamples the two
months with replacement; with two clusters it is reported as a diagnostic, not
a reliable interval.

### E. G3: Cost-Misspecification Frontier

G3 asks whether the policy remains the best rule when the cost matrix is wrong.
Part A is the primary fixed-rule analysis. The policy and the frozen fair
baseline actions are held at the assumed costs and rescored under a 5×5×5 grid:

**Table 5. G3 joint cost grid.**

| Parameter | Values |
|---|---|
| False-positive cost | 0.05, 0.075, 0.1, 0.15, 0.2 |
| Review cost | 0.01, 0.015, 0.02, 0.03, 0.04 |
| Residual fraud loss | 0.15, 0.225, 0.3, 0.45, 0.6 |

The oracle is **capacity-matched**: the argmin rule under the cell's costs,
followed by the same `K = 4,550` savings-capacity rule. This isolates cost
misspecification from the capacity gap. The earlier unconstrained oracle was
discarded in Amendment A2 because it conflated the 2% capacity gap (center:
policy 0.009923 versus unconstrained oracle 0.007491) with cost misspecification.

Part B is a secondary 3×3×3 re-optimized analysis. The policy is recomputed
under each cell's costs with the same capacity rule; the capacity-aware
baseline is re-tuned on validation under the cell's costs. The re-optimized
policy is the capacity-matched oracle by construction, so its regret is zero;
the meaningful Part B result is the policy-versus-baseline advantage.

The grid is an uncertainty set, not a probability distribution over costs. The
win rate is a descriptive robustness summary, not a posterior probability.

### F. G4: Selective-Label Audit

G4 asks how much the measured advantage would change if labels were observed
only for cases the incumbent policy investigated. The frozen G1a test window is
used, with the candidate and baseline actions held fixed. The incumbent is the
unconstrained V1 argmin policy; its action defines the observation mechanism.
Four observation scenarios are pre-registered: action-mixed, risk-mixed,
review-heavy, and compound. Each assigns Bernoulli observation propensities by
incumbent action and by a high-risk stratum defined at the validation-window
90th percentile of `p_fraud`; propensities are clipped to `[0.01, 0.95]`.

For each scenario, 100 independent observation masks are drawn (seed 42). The
naive estimator computes the candidate and baseline costs on observed rows only.
The IPW estimator reweights each observed row by the inverse of its known
propensity. The AIPW estimator adds a logistic outcome model for
`P(fraud | p_fraud, log1p(amount))`, fitted on observed rows only, and combines
the model-implied cost with the inverse-propensity residual correction. The
full-label truth is 16.55%. The pre-registered verdict compares the **best
corrected** estimator with a 5% relative-bias threshold; the naive estimate is
the uncorrected baseline, not a kill trigger by itself.

### G. Pre-Registration and Amendments

G1a–G4 were pre-registered before execution. G1a and G1b reuse used test
windows and are labeled **exploratory**. Three amendments are recorded:

- **A1 (G1a):** the first design check applied the policy's savings rule to the
  threshold baseline; the baseline degenerated into an argmin policy. A1
  replaced it with the structure-preserving rule (highest `p`, overflow
  approved). The design check is preserved and is not a result.
- **A2 (G3):** the first design check used an unconstrained oracle; its worst
  regret (110.56%) was dominated by the 2% capacity gap. A2 replaced it with the
  capacity-matched oracle. The design check is preserved and is not a result.
- **G4 amendment:** the selective-label verdict is based on the **best
  corrected estimator**, not the naive estimate, because the naive estimate is
  the bias being corrected. The amendment was recorded before the G4 run.

The amendments are construct-validity corrections, not changes to the
hypotheses, grids, or verdict rules. They are disclosed here because the
reliability of the evidence includes the history of the evidence.

---

## 6. Results

### A. Fair-Baseline Correction

Table 6 restates the unconstrained result. The strongest 0.5 baseline is
LGBM + 0.5 at 0.017798. The fair two-threshold baseline costs 0.009640, and the
deployed policy costs 0.007491. The fair advantage is 22.29% [19.71%, 24.95%].
The 57.91% figure against a 0.5 cut-off is inflated because a 0.5 cut-off is
almost approve-all at a 1.1% base rate.

**Table 6. Unconstrained cost per application.**

| Strategy | Cost per application |
|---|---:|
| Approve-all | 0.018928 |
| LGBM + 0.5 (V1 strongest 0.5 baseline) | 0.017798 |
| Cost-optimal single threshold (validation-tuned) | 0.012512 |
| Cost-optimal two-threshold (validation-tuned, best fair baseline) | 0.009640 |
| Deployed policy (amount-conditioned, three actions) | **0.007491** |

The classifier comparison is a non-finding. LightGBM, Logistic Regression, and
Random Forest had cross-validated realized costs of 0.005852 ± 0.000300,
0.005915 ± 0.000338, and 0.006515 ± 0.000579. The top gap was 1.07% relative,
below the 5% noise band; Logistic Regression was selected by simplicity. The
policy result is a policy result, not evidence that the classifier is superior.

### B. G1a: Capacity

Table 7 reports the capacity curve. At 2% capacity, the policy costs 0.009923
and the capacity-aware fair baseline costs 0.011891. The advantage is **16.55%**
[14.09%, 19.10%]. The month-stratified CI is [14.12%, 18.95%]. A 200-point grid
sensitivity gives 16.65% [14.18%, 19.22%], so the result is not a coarse-grid
artifact.

**Table 7. G1a capacity curve (1-month delay, frozen V1 test window).**

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: frozen V2.1 | B advantage |
|---:|---:|---:|---:|---:|---|---:|---:|
| 2,275 | 1% | 0.010344 | 0.012133 | 14.74% | [12.23%, 17.21%] | 0.014540 | 28.86% |
| 4,550 | 2% | 0.009923 | 0.011891 | **16.55%** | **[14.09%, 19.10%]** | 0.012949 | 23.37% |
| 11,375 | 5% | 0.008346 | 0.010702 | 22.02% | [19.25%, 24.69%] | 0.010500 | 20.52% |
| 22,750 | 10% | 0.007491 | 0.009769 | 23.32% | [20.44%, 26.17%] | 0.009640 | 22.29% |

Comparator A is stronger than the frozen V2.1 comparator at 1–2% capacity; at
5–10% the frozen comparator is at least as strong because its unconstrained
review band fits inside the capacity and A's 100-point grid is coarser. The
primary endpoint is 2%, where A is the stronger test. At 10%, the policy's
review band is 21,371 rows, below K, so capacity no longer binds.

![Figure 1. Capacity-constrained fair-baseline advantage for G1a and G1b, with 95% row-bootstrap intervals.](figures/fig_capacity_delay_advantages.png)

*Fig. 1. Capacity-constrained fair-baseline advantage for G1a (1-month delay, V1 test window) and G1b (2-month delay, H2 split). Points are relative advantages; bars are 95% paired-bootstrap intervals. The dotted line is the pre-registered 5% survival rule. Both panels are exploratory re-analyses.*

The advantage is **tail-driven**. The top 1% of rows by paired cost difference
(2,275 rows) account for 99.0% of the positive difference. Those rows are 11.1%
fraud (overall 1.3%) but are not higher-amount than average (mean 421.81 versus
483.70). They contain 8.8% of all fraud cases and 0.9% of total amount. Positive
differences total 654.04, negative differences total -206.33, and the net
difference is 447.71 over 227,491 applications (0.001968 per application). The
policy is not uniformly better; the claim is about net cost, concentrated in a
small share of applications.

### B.1 Label-Permutation Null (Post-Hoc)

To test whether the G1a advantage is an artifact of the alignment between fixed
actions and observed labels, we shuffle fraud labels within each test month 500
times (seed 42), holding the policy and baseline actions fixed. The observed
advantage is 16.55%. The null distribution has mean **4.35%**, 95% interval
[3.32%, 5.50%], and maximum 6.84%; the observed value is above all 500
permutations (p = 0.002, the resolution floor). The null is **not centered at
zero**: the action distributions and cost matrix produce a structural advantage
under random labels. The relevant signal is the excess over the null, about
**12.2 percentage points**. This rules out a simple label-alignment artifact for
G1a; it is not a selective-label correction, and G1b is not tested because its
per-row artifacts are not saved.

### C. G1b: Two-Month Delay

Table 8 reports the delay curve. At 2% capacity, the policy costs 0.009367 and
the capacity-aware fair baseline costs 0.011377. The advantage is **17.67%**
[15.10%, 20.14%]; the month-stratified CI is [15.09%, 20.18%]. The H2
reproduction checks pass exactly across 19 checks.

**Table 8. G1b two-month delay curve (H2 split).**

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: H2 fair | B advantage |
|---:|---:|---:|---:|---:|---|---:|---:|
| 2,471 | 1% | 0.009842 | 0.011728 | 16.08% | [13.56%, 18.62%] | 0.014132 | 30.35% |
| 4,941 | 2% | 0.009367 | 0.011377 | **17.67%** | **[15.10%, 20.14%]** | 0.012671 | 26.07% |
| 12,351 | 5% | 0.008054 | 0.009858 | 18.30% | [15.55%, 20.85%] | 0.010277 | 21.63% |
| 24,702 | 10% | 0.007256 | 0.009165 | 20.83% | [18.21%, 23.32%] | 0.009043 | 19.76% |

The G1b advantage is also tail-driven: the top 1% (2,471 rows) account for
97.2% of the positive difference. Those rows are 17.4% fraud (overall 1.2%),
with mean amount 478.61 versus 493.68; they contain 15.0% of all fraud cases
and 1.0% of total amount. Positive differences total 843.72, negative
differences total -347.27, and the net difference is 496.46 over 247,014
applications (0.002010 per application). The split and classifier differ from
V1, so this is a re-development check, not a like-for-like delay comparison.

### D. G2: Temporal Dependence

Table 9 reports the block-length sensitivity for the G1a 2% endpoint. The
published row CI is [14.09%, 19.10%]. The widest block interval is [14.13%,
19.03%] at `L = 5,000`; the design effect is 1.009. The within-month permutation
null does not reject random order: the minimum p-value is 0.1908. The
lower-bound range across the grid is 0.18pp. The verdict is **row adequate
within month**.

**Table 9. G2 block-length sensitivity (G1a, 2% capacity).**

| L (rows) | 95% block CI | Width | Design effect | Permutation p |
|---:|---|---:|---:|---:|
| 250 | [14.26%, 19.05%] | 4.79% | 0.915 | 0.6953 |
| 500 | [14.12%, 18.84%] | 4.72% | 0.955 | 0.1968 |
| 1,000 | [14.23%, 18.92%] | 4.69% | 0.937 | 0.4086 |
| 2,275 | [14.30%, 18.88%] | 4.59% | 0.908 | 0.6054 |
| 5,000 | [14.13%, 19.03%] | 4.90% | 1.009 | 0.1908 |

The block bootstrap is stratified by month while the row bootstrap is global;
design effects below 1.0 are therefore expected and are not evidence of
negative dependence. The permutation null is the direct test of within-month
order dependence. Month-level advantages are 17.31% (month 5) and 15.83%
(month 6). The month-cluster range is [15.83%, 17.31%], but with two clusters
it is diagnostic only. **Between-month dependence is not identified.** The G1b
per-row artifacts are not saved, so G1b temporal dependence remains unverified.

### E. G3: Cost Misspecification

Table 10 summarizes the cost frontier. Part A: the fixed policy beats the fixed
baseline in **125 of 125** cells (100%), with mean advantage 16.25%. Its mean
relative regret versus the capacity-matched oracle is 5.96%; the worst is
**22.51%** at false-positive cost 0.05, review cost 0.01, and residual fraud
loss 0.60. In that cell the policy costs 0.009479, the baseline costs 0.011398,
and the capacity-matched oracle costs 0.007737; the policy is 16.84% cheaper
than the baseline but 22.51% above the oracle. The mean absolute regret is
0.000518 and the worst absolute regret is 0.001742 per application.

Part B: the re-optimized policy wins **27 of 27** cells (100%), with mean
advantage 18.19%. Its regret against the capacity-matched oracle is zero by
construction. The verdict is **conditional**: the fixed deployment is
cost-sensitive, but the rule class is robust. A high win rate does not erase
the regret; a large regret does not erase the win rate. Both are reported.

**Table 10. G3 cost-misspecification summary.**

| Summary | Part A (fixed) | Part B (re-optimized) |
|---|---:|---:|
| Win rate vs baseline | 100.00% (125/125) | 100.00% (27/27) |
| Mean relative regret vs oracle | 5.96% | 0.00% |
| Worst relative regret vs oracle | 22.51% | 0.00% |
| Mean absolute regret vs oracle | 0.000518 | 0.000000 |
| Worst absolute regret vs oracle | 0.001742 | 0.000000 |
| Mean advantage vs baseline | 16.25% | 18.19% |

![Figure 2. Fixed-policy relative regret versus the capacity-matched oracle across the G3 cost grid at review cost 0.02.](figures/fig_cost_frontier.png)

*Fig. 2. Fixed-policy relative regret versus the capacity-matched oracle across the false-positive cost and residual fraud-loss grid at review cost 0.02. Cells are percentages. Negative finite-sample values are possible; the color scale is centered at zero. The fixed policy is furthest from the oracle when false-positive cost is underestimated (0.05) and residual fraud loss is high (0.60).*

The marginal regret is lowest at the assumed false-positive cost of 0.10
(0.57%) and rises at 0.05 (18.55%) and 0.20 (3.79%). It falls slightly as the
review cost rises (6.17% at 0.01 to 5.65% at 0.04) and rises as residual fraud
loss rises (5.25% at 0.15 to 7.17% at 0.60). The deployment is most sensitive
to underestimating the false-positive cost and to underestimating the residual
fraud loss. The grid is an uncertainty set, not a probability distribution.

### F. G4: Selective-Label Scoping

The G1a estimate assumes labels are observed for all test rows. In a real review
queue, only investigated cases are labeled. G4 simulates an incumbent review
process on the frozen test window: labels are observed with known action- and
risk-dependent propensities, while the candidate and baseline actions are held
fixed. Four scenarios are pre-registered; the full-label truth is 16.55%.

**Table 11. G4 selective-label scoping against the 16.55% full-label truth.**

| Scenario | Observed share | Naive | Naive bias | IPW | IPW bias | AIPW | AIPW bias |
|---|---:|---:|---:|---:|---:|---:|---:|
| Action-mixed | 26.69% | 21.22% | 4.67pp | 16.60% | 0.05pp | 16.55% | 0.00pp |
| Risk-mixed | 61.41% | 18.51% | 1.96pp | 16.58% | 0.03pp | 16.58% | 0.02pp |
| Review-heavy | 13.53% | 22.83% | 6.28pp | 16.71% | 0.16pp | 16.73% | 0.18pp |
| Compound | 17.50% | 23.13% | 6.58pp | 16.71% | 0.16pp | 16.74% | 0.19pp |

The naive observed-only estimate is optimistic in every scenario, by
**1.96–6.58pp** (roughly 12–40% relative). IPW and AIPW reduce the bias to at
most 0.19pp; the maximum best-corrected relative bias is **0.98%**. The
pre-registered verdict is **selection-correctable under known propensities**,
not operational validity. The result shows the direction and magnitude of the
selection problem: a team that ignores selection overstates the advantage, and
a team that knows the propensities can correct it. A real deployment needs
logged review decisions, estimated propensities, and overlap diagnostics before
the claim can be called operational. G4 does not establish that the current
16.55% is an operational estimate.

### G. What Survives

**Table 12. What survives the audit.**

| Claim | Result | Status |
|---|---|---|
| Fair-baseline advantage, unconstrained | 22.29% [19.71%, 24.95%] | Measured; post-hoc; reused window |
| G1a advantage at 2% capacity | 16.55% [14.09%, 19.10%] | Exploratory; tail-driven (99.0%) |
| G1a label-permutation null | Observed 16.55% vs null mean 4.35%; p = 0.002 | Post-hoc; not a selective-label correction |
| G1b advantage at 2% capacity, 2-month delay | 17.67% [15.10%, 20.14%] | Exploratory; different split; tail-driven (97.2%) |
| G1a interval under within-month dependence | Row CI adequate; widest block CI [14.13%, 19.03%] | Within-month only; between-month not identified |
| G3 fixed policy vs baseline | 100% win rate; worst capacity-matched regret 22.51% | Conditional; fixed deployment cost-sensitive |
| G3 re-optimized rule class vs baseline | 100% win rate | Rule class robust |
| G4 selective-label scoping | Naive 18.5–23.1%; IPW/AIPW 16.55–16.74% | Correctable under known propensities; real-queue validity not established |

The claims are deliberately narrow. The paper reports what the design
identifies, not what a more favorable framing would suggest. Table 6 restates
the unconstrained result; Tables 7–10 report the capacity, delay, dependence,
and cost audits; Table 11 reports the selective-label scoping; Table 12
summarizes what survives.

---

## 7. Discussion

### A. Robustness Is Not Reliability

The original V1 result passed its operational checks. It had a calibrated
classifier, a chronological split, a cost-sensitive policy, a sensitivity
sweep, and a bootstrap interval. It still overstated the result by more than
half because the comparator was weak. The correction from 57.91% to 22.29% is
the central lesson: a result can survive stress tests and fail an evidence
audit. Reliability is not robustness. Robustness asks whether the result changes
under stress; reliability asks whether the result should have been believed in
the first place.

### B. The Tail, Not the Average

Both G1 results are tail-driven. The top 1% of applications account for 99.0%
and 97.2% of the positive cost difference. The top rows are disproportionately
fraudulent but not higher-amount than average. This is a claim about a
concentrated net-cost reduction, not a broad-based average-case improvement. A
team that cares about average cost per application should not read the result as
a uniform gain. A team that cares about high-cost applications should read it as
a targeted benefit. The distinction matters for deployment, monitoring, and
communication.

### C. Fixed Deployment Versus Rule Class

G3 separates two questions that are often conflated. The **fixed** policy,
using the assumed costs, beats the fixed baseline in every cost cell but can be
far from the capacity-matched oracle when the true costs differ. The
**re-optimized** policy is the capacity-matched oracle by construction and beats
the re-tuned baseline in every cell. The rule class is robust; the frozen
deployment is cost-sensitive. The practical implication is not "the policy is
optimal everywhere." It is "the policy is a good rule class, but the cost matrix
must be estimated and monitored, because a fixed deployment can leave material
value on the table."

### D. Capacity and Delay

The unconstrained advantage is 22.29%. At 2% capacity it is 16.55%; on the
2-month split it is 17.67%. Capacity reduces the advantage, as expected: the
policy cannot review every application that the unconstrained argmin would
send to review. The two-month result is a re-development check, not a
like-for-like delay comparison, because the split and classifier differ. The
fact that both results meet the 5% survival rule is encouraging, but it is not
independent confirmation. The test windows were already used.

### E. Dependence

The G2 result is a qualified pass. Within month, the row interval stands: the
permutation null does not reject random order, the block intervals are close to
the row interval, and autocorrelation is near zero. Between month, the data do
not identify the dependence structure: two months are two clusters, and the
month-cluster range is diagnostic only. The honest statement is "the row
interval is adequate within month; between-month dependence remains unverified."
A paper that reported a nominal dependence-corrected interval from two months
would be overclaiming.

### F. Implications for Fintech Practice

The audit has four practical implications.

1. **Compare against the best fair baseline, not the weakest threshold.** At a
   low base rate, a 0.5 cut-off is almost approve-all. A policy that beats it
   may still be worse than a simple cost-optimal rule.
2. **Represent capacity explicitly.** Review is finite, and the allocation rule
   changes the comparison. A policy that assumes unlimited review is not a
   production policy.
3. **Report the tail.** Average cost can hide a concentrated benefit or a
   concentrated loss. The top-1% concentration and the positive/negative
   decomposition are part of the result, not an appendix.
4. **Stress the cost matrix jointly.** One-at-a-time sweeps can miss
   interactions. A fixed deployment can beat the baseline everywhere and still
   be far from the capacity-matched oracle in a plausible cost region.

### G. What Would Change the Conclusion

The conclusions would change if a fresh, unused test window showed a fair
advantage below 5% or an interval that includes zero; if a selective-label
estimate showed that the observed labels reverse the ranking; if a second
dataset showed no advantage; if a probability distribution over costs placed
most mass in the fragile region; or if a richer baseline family beat the
policy. These are stated as falsifiers, not as future work.

---

## 8. Threats to Validity

### A. Construct Validity

The paper studies **account-opening** fraud on BAF. The original course record
described transactions; that wording is corrected here. The amount proxy is
`proposed_credit_limit`, not a transaction amount. The cost matrix is an
assumption, not a measured operational cost. The review action is modeled as a
fixed cost plus a residual fraud loss; it does not model analyst time,
queueing, or customer friction in full.

### B. Internal Validity

The split is chronological, preprocessing is fit within the training window, and
the test window is not used for tuning. The fair baselines are tuned on
validation. The capacity-aware baseline is tuned under the same capacity
fraction. The G1a/G1b pre-run checks reproduce the frozen point estimates
exactly. The main internal threat is **test-window reuse**: G1a, G1b, G2, and
G3 analyze windows that V1/V2/V2.1 already used. They are exploratory
re-analyses, not independent confirmations. The comparator amendments A1 and A2
are disclosed; both were construct-validity corrections made before the final
runs, and the discarded design checks are preserved.

### C. External Validity

BAF is a public synthetic benchmark. It is not production data, not a
Philippine bank, and not GCash. The cost matrix is one assumption. The results
should not be generalized to another institution, product, or time period
without replication. The paper makes no external-validity claim.

### D. Statistical Conclusion Validity

The primary intervals are paired row bootstraps. G2 finds the row interval
adequate within month, but the row bootstrap is global and the block bootstrap
is stratified; the design effect comparison requires that caveat. The
month-stratified CI is a diagnostic. The G3 grid is an uncertainty set, not a
probability distribution; the win rate is not a posterior. The tail
concentration means the point estimate is sensitive to a small share of rows.
A post-hoc label-permutation null for G1a lies above all 500 within-month
shuffles (null mean 4.35%, max 6.84%, p = 0.002); it rules out a simple
label-alignment artifact but does not model selective observation. Multiple
analyses share one test window, and no multiplicity correction is claimed
across G1–G4.

### E. Label Validity

The delay is simulated at the month level. Censored labels are counted and
excluded, never treated as negatives. G4 scopes selective observation with a
simulation: the naive observed-only estimate is optimistic by 1.96–6.58pp,
while IPW and AIPW recover the full-label truth when propensities are known.
A real review queue requires estimated propensities and overlap diagnostics,
which this paper does not have. Selective-label validity is therefore **not
established in a real queue**; it is modeled and bounded in simulation, not
solved.

### F. Dependence and Cost Uncertainty

Between-month dependence is not identified from two months. The block length is
measured in rows, not calendar time. The cost frontier uses a coarse grid; a
finer grid or a probability distribution over costs could change the estimated
win rate and regret. The capacity-matched oracle is a modeling choice; the
unconstrained oracle was discarded because it conflated capacity with cost
misspecification.

---

## 9. Conclusion and Future Work

This paper asked when a financial ML decision claim should be believed. The
answer is not a single metric. It is a sequence of gates: the decision unit must
match the data; labels must be represented honestly; time must run forward;
probabilities must be calibrated; costs and capacity must be explicit; the
advantage must survive operational stress; and the comparison must be fair and
reproducible.

The project's own correction is the clearest evidence for the framework. A
57.91% headline against a 0.5 cut-off became a 22.29% advantage against the best
fair baseline. At 2% capacity the advantage is 16.55%; on a 2-month split it is
17.67%. Both are exploratory and tail-driven. The row interval is adequate
within month; between-month dependence is not identified. The fixed policy
beats the baseline in every cost cell but is cost-sensitive; the re-optimized
rule class is robust. G4 shows that ignoring selective observation overstates
the advantage by 1.96–6.58pp; known-propensity correction recovers the
full-label truth, but a real review queue remains unvalidated. These are
narrower claims than the original headline, and they are more defensible.

Future work follows the remaining gates. **G5** will test external validity on a
second financial decision, only if the current line is complete. **G6** will
turn the R1 construct table into a reusable checklist for account opening,
credit, AML, and collections. The flagship project remains a research and
measurement study, not a production fraud system.

---

## References

[1] C. Elkan, "The foundations of cost-sensitive learning," in *Proc. 17th Int. Joint Conf. Artificial Intelligence*, 2001, pp. 973–978.

[2] O. Chapelle, "Modeling delayed feedback in display advertising," in *Proc. 20th ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining*, 2014, pp. 1097–1105.

[3] S. Jesus, J. Pombal, D. Alves, A. Cruz, P. Saleiro, R. Ribeiro, J. Gama, and P. Bizarro, "Turning the tables: Biased, imbalanced, dynamic tabular datasets for ML evaluation," in *Proc. NeurIPS Datasets and Benchmarks Track*, 2022.

[4] A. Dal Pozzolo, O. Caelen, R. A. Johnson, and G. Bontempi, "Calibrating probability with an unbalanced class: An application to fraud detection," in *Proc. IEEE Symp. Computational Intelligence and Data Mining*, 2015, pp. 1–7.

[5] H. Lakkaraju, J. Kleinberg, J. Leskovec, J. Ludwig, and S. Mullainathan, "The selective labels problem: Evaluating algorithmic predictions in the presence of unobservable outcomes," in *Proc. 23rd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining*, 2017, pp. 221–230.

[6] A. Swaminathan and T. Joachims, "The self-normalized estimator for counterfactual learning," in *Advances in Neural Information Processing Systems*, vol. 28, 2015, pp. 3231–3239.

[7] M. Dudík, J. Langford, and L. Li, "Doubly robust policy evaluation and learning," in *Proc. 28th Int. Conf. Machine Learning*, 2011, pp. 1097–1104.

[8] D. N. Politis and J. P. Romano, "The stationary bootstrap," *Journal of the American Statistical Association*, vol. 89, no. 428, pp. 1303–1313, 1994.

[9] S. Kaufman, S. Rosset, C. Perlich, and O. Stitelman, "Leakage in data mining: Formulation, detection, and avoidance," *ACM Transactions on Knowledge Discovery from Data*, vol. 6, no. 4, pp. 1–21, 2012.

[10] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, "On calibration of modern neural networks," in *Proc. 34th Int. Conf. Machine Learning*, 2017, pp. 1321–1330.

[11] A. J. Vickers and E. B. Elkin, "Decision curve analysis: A novel method for evaluating prediction models," *Medical Decision Making*, vol. 26, no. 6, pp. 565–574, 2006.

[12] D. Sculley, G. Holt, D. Golovin, E. Davydov, T. Phillips, D. Ebner, V. Chaudhary, M. Young, J.-F. Crespo, and D. Dennison, "Hidden technical debt in machine learning systems," in *Advances in Neural Information Processing Systems*, vol. 28, 2015, pp. 2503–2511.

[13] Bangko Sentral ng Pilipinas, *Circular No. 1170: Guidelines on the Adoption of eKYC in the Philippine Financial System*, Manila, Philippines, 2023.

[14] Bangko Sentral ng Pilipinas, *Circular No. 1213: Amendments to Regulations on Information Technology Risk Management to Implement Section 6 of the Anti-Financial Account Scamming Act (AFASA)*, Manila, Philippines, 2025.

[15] Republic of the Philippines, *Republic Act No. 12010: Anti-Financial Account Scamming Act*, Manila, Philippines, 2024.

[16] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[17] G. Ke et al., "LightGBM: A highly efficient gradient boosting decision tree," in *Advances in Neural Information Processing Systems*, vol. 30, 2017, pp. 3146–3154.

[18] B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap*. New York, NY, USA: Chapman & Hall, 1993.

---

## Appendix A — Claim Ledger

**Table 13. Claim ledger with evidence labels and reversal conditions.**

| Claim | Label | Evidence | What would change it |
|---|---|---|---|
| Unconstrained fair advantage 22.29% | Observed | `reports/ablation.json`; CI [19.71%, 24.95%] | Different validation window, cost matrix, or fair-baseline family |
| 57.91% vs 0.5 cut-off | Observed, inflated | `reports/decision_backtest.md` | Do not lead with it; it measures threshold placement |
| G1a 16.55% at 2% capacity | Observed, exploratory | `reports/v3/intermediate/g1a_capacity.json`; CI [14.09%, 19.10%] | Fresh test window; different capacity rule |
| G1a label-permutation null | Observed, post-hoc | `reports/v3/intermediate/g1a_null.json`; null mean 4.35%, 95% [3.32%, 5.50%], max 6.84%; p = 0.002 | G1b not tested; selective labels not modeled |
| G1b 17.67% at 2% capacity, 2-month delay | Observed, exploratory | `reports/v3/intermediate/g1b_delay.json`; CI [15.10%, 20.14%] | Like-for-like delay split; fresh window |
| G2 row adequate within month | Inferred | `reports/v3/intermediate/g2_temporal.json`; p_min 0.19 | Day-level or multi-month dependence test |
| G2 between-month dependence | Not identified | Two months; month-cluster diagnostic | More time clusters |
| G3 fixed policy wins 100% of cost cells | Observed | `reports/v3/intermediate/g3_cost_frontier.json` | Different cost grid or baseline family |
| G3 worst capacity-matched regret 22.51% | Observed | Same | Different grid or oracle definition |
| G3 rule class robust | Inferred | Part B 100% win rate; policy is the oracle | Different baseline family |
| G4 selective-label bias | Observed/Inferred | Naive 18.5–23.1%; IPW/AIPW 16.55–16.74%; truth 16.55% | Real queue requires estimated propensities |
| Fixed deployment is cost-robust | Not claimed | Worst regret 22.51% | A cost-robust redesign |
| Production readiness | Not claimed | No deployment or monitoring record | A production study |
| External validity | Not claimed | One synthetic benchmark | A second dataset and site |

---

## Appendix B — Reproducibility

**Code and data.** Python 3.11; fixed seed 42; BAF `Base.csv` under
`data/original/`; frozen cost matrix `configs/costs.yaml`; chronological splits
in `src/data/`. The BAF dataset is not redistributed.

**Commands.**

```bash
python -m src.pipeline
python -m src.v3.g1_capacity --run
python -m src.v3.g1a_null              # post-hoc label-permutation null
python -m src.v3.g1b_delay --run
python -m src.v3.g2_temporal --run
python -m src.v3.g3_cost_frontier --run
python -m src.v3.g4_selective_labels
pytest -q
python scripts/check_paper_claims.py
python scripts/make_paper_figures.py
```

**Artifacts.**

- G1a: `reports/v3/intermediate/g1a_capacity.json`
- G1b: `reports/v3/intermediate/g1b_delay.json`
- G2: `reports/v3/intermediate/g2_temporal.json`
- G3: `reports/v3/intermediate/g3_cost_frontier.json`
- G4: `reports/v3/intermediate/g4_selective_labels.json`
- Pre-registrations: `docs/specialization/`
- Research ledger: `docs/research_ledger.md`

**Not reproducible from this repository alone.** The exact commercial cost
matrix of a real institution; proprietary application data; a production
review queue; a like-for-like delay split for G1b.

---

## Appendix C — R1–R7 Checklist

**Table 14. R1–R7 checklist for the G1 evidence.**

| Gate | Check | G1a evidence | G1b evidence |
|---|---|---|---|
| R1 Construct | Decision unit is an application, not a transaction | Yes | Yes |
| R2 Labels | Delay and censoring counted; selection scoped by G4 | 9.68% censored | 20.50% censored |
| R3 Time | Chronological split; preprocessing within train | Yes | Yes |
| R4 Probability | ECE gate passed | 0.0033 | 0.0035 |
| R5 Decision | Actions, costs, capacity explicit | Yes | Yes |
| R6 Stress | Capacity, delay, dependence, cost, selection | G1a, G2, G3, G4 | G1b, G4 |
| R7 Evidence | Fair baseline, interval, claim ledger, reproduction | Yes | Yes |

The checklist is not a score. A single failed gate blocks the claim. The
project's history shows why: V1 passed several gates and still failed R7.
