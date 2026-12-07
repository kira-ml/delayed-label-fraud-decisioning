# When Robustness Is Not Reliability: A Correction Audit of Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress

**Ken Ira Lacson Talingting**  
College of Computing and Information Technologies  
National University Philippines  
Manila, Philippines

Version 3.2.0 - 2026-12-07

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
original gap was threshold placement, not modeling. Five stress audits follow.
At **2% review capacity**, the policy beats a capacity-aware fair baseline by
**16.55%** [14.09%, 19.10%] under the A1 comparator. A **2-month delay** claim
is **not identified**: the H2 split uses the same rows and labels under one- and
two-month delays, so **17.67%** [15.10%, 20.14%] is an earlier-split
sensitivity. A temporal-dependence audit finds the row interval adequate
**within month** (permutation p = 0.19; widest block CI [14.13%, 19.03%]), but
between-month dependence is **not identified** from two months. A 125-cell
cost-misspecification grid finds the fixed policy beats the baseline in every
cell, but its worst **capacity-matched** regret is **22.51%**; the A2 oracle is
post-hoc, and the re-optimized Part B policy is the oracle by construction. A
selective-label scoping simulation finds the naive observed-only estimate
optimistic by **1.96–6.58 percentage points**; IPW and AIPW recover the
full-label truth under **known** propensities, which is an identity, not a
real-queue validation.

An independent red-team audit then finds that the surviving headline is a
**concentrated tail effect**. Under the pre-registered **absolute** top-1%
definition, the top 1% of applications accounts for **103%** of the net benefit;
the other 99% are approximately flat to slightly worse (net **-0.000064** per
application). The original report used a **signed** top-1% denominator and
described the tail as 11.1% fraud and lower-amount; the absolute tail is
**37.1% fraud and higher-amount**. The original pre-registered G1a comparator
gave **0.00%** at 1%, 2%, and 5%; A1 was adopted after that null design check,
and a capacity-filling diagnostic gives **11.27%**. G3's A2 oracle is post-hoc.
G4's known-propensity correction is an identity. The paper's verdict is that the
22.29% claim is **not reliable under the conjunctive R1–R7 rule**. It is a
documented boundary result, not a production, general, or external-validity
claim.

The contribution is not a new classifier and not a production fraud system. It
is a reusable reliability audit, an honest claim ledger, a reproducible case
study, and a demonstrated willingness to let an independent audit overturn the
project's own headline. **Robustness is not reliability.**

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

This paper makes seven contributions.

1. **A seven-gate reliability audit.** R1–R7 formalize construct, label, time,
   probability, decision, stress, and evidence validity as a conjunctive
   checklist with explicit failure modes.
2. **A fair-baseline correction.** The unconstrained policy advantage is
   restated from the inflated 57.91% to 22.29% against the strongest fair
   baseline, with a sequential decomposition of the gain.
3. **Capacity and earlier-split stress audits.** G1a and G1b compare the policy
   against a capacity-aware fair baseline at 2% review capacity. G1a meets the
   survival rule under the A1 comparator, but A1 was adopted after the original
   comparator gave 0.00%; G1b is an earlier-split sensitivity, not a delay test.
4. **A temporal-dependence audit.** G2 uses a circular block bootstrap and a
   within-month permutation null. The row interval is adequate within month;
   between-month dependence is not identified from two months.
5. **A cost-misspecification frontier.** G3 evaluates 125 fixed-rule cost cells
   and 27 re-optimized cells against a capacity-matched oracle. The fixed
   policy beats the baseline everywhere but is cost-sensitive; the A2 oracle is
   post-hoc and the re-optimized Part B policy is the oracle by construction.
6. **A selective-label scoping study.** G4 simulates an incumbent review queue
   with known action- and risk-dependent propensities. The naive observed-only
   estimate is optimistic by 1.96–6.58pp; IPW and AIPW recover the full-label
   truth under known propensities, which is an identity, while real-queue
   validity remains unestablished.
7. **An independent correction audit.** A red-team review overturns the
   headline interpretation: the net gain is a concentrated tail effect, the
   A1 comparator was adopted after a null design check, and the "2-month delay"
   is not identified. The paper reports the correction rather than the
   original framing.

### B. Findings in brief

The unconstrained fair-baseline mean advantage is 22.29%. It is a concentrated
tail effect: the pre-registered absolute top 1% accounts for 103% of the net
benefit, and the other 99% are approximately flat to slightly worse. At 2%
capacity the A1 comparator gives 16.55%, but the original pre-registered
comparator gave 0.00% and a capacity-filling diagnostic gives 11.27%; the
capacity result is post-design-check exploratory. The 17.67% "2-month delay"
result is an earlier-split sensitivity; delay is not identified. G2 finds no
material within-month dependence, but cannot identify between-month dependence.
G3 reports a 100% win rate and a 22.51% worst capacity-matched regret; the A2
oracle is post-hoc and Part B's zero regret is definitional. G4 finds the naive
selective-label estimate optimistic by 1.96–6.58pp; the known-propensity
recovery is an identity, not a real-queue result. The overall verdict is **not
reliable under R1–R7**.

### C. Scope

The paper is a research and measurement study. It is not a production fraud
system, not a claim about any bank or proprietary dataset, and not an
independent out-of-sample confirmation. All stress results are exploratory
re-analyses on used test windows. The cost matrix is an assumption. The paper
does not claim causal effects, external validity, or regulatory certification.
The 2026-12-07 correction audit is part of the contribution, not an appendix:
it shows that the project's own headline failed the evidence audit and records
the corrected boundary result.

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
as negatives. The nominal two-month delay regime uses `label_time = month + 2`
and censors months 6–7. Its split is train 0–1 (260,060 rows), validation 2–3
(287,915), test 4–5 (247,014), censored 6–7 (205,011, 20.50%). **The delay is
not identified:** the split uses months 0–5, which are observed under both
one- and two-month delays; the censored months 6–7 are never used. The H2
result is an earlier-split re-development check, not a delay manipulation.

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

**Design-check disclosure.** The original pre-registered capacity rule applied
the policy's savings rule to both rules. It selected a review band covering
272,998 of 278,627 validation rows, produced a validation cost equal to
`K × review_cost`, and its test cost equalled the policy's at 1%, 2%, and 5%
capacity (0.00% advantage; verdict `killed`). Amendment A1 replaced it with the
structure-preserving highest-`p` rule above. A1 was adopted **after** the null
design check, so the final G1a comparison is a post-design-check exploratory
analysis, not a clean confirmatory test. The original result is preserved in
`reports/v3/intermediate/discarded_g1a_capacity_design_check_1.json` and is
reported alongside A1. A capacity-filling diagnostic that re-tunes the same
baseline family on the test window under `K` (using test labels, so not
deployable) gives an 11.27% policy advantage; it is an upper bound for the
baseline family, not a claim.

The audit reports a paired row bootstrap (2,000 iterations, seed 42), a
month-stratified bootstrap as a dependence diagnostic, action distributions,
review utilization, and a top-1% concentration diagnostic. A 200-point grid
sensitivity checks whether the result is a coarse-grid artifact.

### C. G1b: Earlier-Split Re-Development Check

G1b repeats the capacity audit on the H2 split. The H2 pipeline selected
LogisticRegression with a top gap of 2.97% relative to LightGBM, below the 5%
noise band. The selected config is reused, not re-opened. The test capacity is
`K = ceil(0.02 × 247,014) = 4,941`; the validation capacity for tuning is
`K_val = ceil(0.02 × 287,915) = 5,759`.

Comparator A is the capacity-aware two-threshold baseline tuned on validation
under the same capacity fraction. Comparator B is the H2 unconstrained fair
two-threshold baseline, capacity-capped at test. The H2 reproduction is checked
before the fair comparison: policy cost 0.007289, strongest baseline 0.017386,
advantage 58.08%, ECE 0.003476, Brier 0.008426, and all split counts must match.

**Identification correction.** The H2 split (train 0–1, validation 2–3, test
4–5) uses rows that are observed under both a one-month and a two-month delay.
The censored months 6–7 are never used. A row-set check confirms identical IDs
and labels under both delays. The two-month delay is therefore **not
identified**; G1b is an earlier-split re-development check, not a delay
manipulation. The 17.67% result is retained as a split sensitivity.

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
the uncorrected baseline, not a kill trigger by itself. With known propensities
and positivity, IPW is design-unbiased and AIPW is consistent under a correct
outcome model; recovery is therefore an **identity**, not an empirical test of
a real correction. The simulation's empirical contribution is the magnitude and
direction of the **naive** bias under the stated mechanisms. The worst corrected
estimator is also within the 5% threshold, but "selection-correctable" is not a
real-queue claim.

### G. Pre-Registration and Amendments

The hypotheses and verdict rules were pre-registered before execution. Two
comparator/oracle amendments were adopted **after** a design check, so the
affected results are exploratory, not confirmatory:

- **A1 (G1a, post-design-check):** the original pre-registered comparator
  applied the policy's savings rule to both rules; it selected a 98% review band
  and gave a 0.00% advantage at 1%, 2%, and 5% (verdict `killed`). A1 replaced
  it with the structure-preserving highest-`p` rule. The original result is
  preserved and reported alongside A1; A1 is not a clean pre-registered
  confirmation.
- **A2 (G3, post-hoc):** the first design check used an unconstrained oracle;
  its worst regret was 110.56%, dominated by the 2% capacity gap. A2 replaced it
  with the capacity-matched oracle and was committed with the final result. The
  capacity-matched figure is 22.51%; both are reported.
- **G4 amendment:** the selective-label verdict uses the **best** corrected
  estimator, not the naive estimate. The amendment was recorded before the G4
  run; the correction is a known-propensity identity regardless.

The amendments are disclosed because the reliability of the evidence includes
the history of the evidence. A result whose comparator changed after a null
design check is not a confirmatory result.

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

**Tail decomposition.** The 22.29% is a net average, not a broad improvement.
Under the pre-registered **absolute** top-1% definition, the top 1% of
applications accounts for **103.0%** of the net difference; the other 99% are
net worse by **0.000064** per application. The absolute tail is **37.1% fraud**
and mean amount **786.82** (overall 1.26% and 483.70). The **signed** top 1% —
the definition used in the original report — accounts for 126.5% of the net
difference and is 15.2% fraud with mean amount 402.07. The signed definition
selects only baseline-worse rows and therefore overstates concentration while
describing the tail as lower-fraud and lower-amount. The pre-registered
absolute definition is the correct diagnostic: the gain is concentrated in a
small high-fraud, high-amount tail, and the rest of the population is
approximately flat to slightly worse.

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

*Fig. 1. Capacity-constrained fair-baseline advantage for G1a (1-month delay, V1 test window, A1 comparator) and G1b (earlier H2 split; the two-month delay is not identified). Points are relative advantages; bars are 95% paired-bootstrap intervals. The dotted line is the pre-registered 5% survival rule. Both panels are exploratory; G1a is post-design-check.*

**The advantage is a tail effect.** Under the pre-registered **absolute**
top-1% definition (2,275 rows), the tail accounts for **107.2%** of the net
difference; the other 99% are net worse by **0.000141** per application. The
absolute tail is **24.1% fraud** (overall 1.26%) and mean amount **743.96**
(overall 483.70). The **signed** top 1% — the figure in the original report —
accounts for 144.6% of net, is 11.1% fraud, and has mean amount 421.81. The
signed figure selects only baseline-worse rows and is not the pre-registered
diagnostic. Positive differences total 654.04, negative differences total
-206.33, and the net difference is 447.71 over 227,491 applications (0.001968
per application). The policy is not uniformly better: the net gain is
concentrated in a small high-fraud, high-amount tail, and the rest of the
population is approximately flat to slightly worse.

**Comparator amendment.** The original pre-registered comparator used the
policy's savings rule for both rules. It selected a 98% validation band and
returned a **0.00%** advantage at 1%, 2%, and 5% (verdict `killed`). A1 replaced
it with the highest-`p` threshold rule after that null design check. The final
G1a result is therefore **post-design-check exploratory**, not confirmatory.
The A1 baseline reviews 3,135 of 4,550 slots; the policy reviews 4,550. A
capacity-filling diagnostic that re-tunes the same baseline family on the test
window under `K` (using test labels; not deployable) gives a stronger-comparator
upper bound of **0.011184** and a policy advantage of **11.27%**. The A1 result
survives the 5% rule, but the honest range is 11.27%–16.55% and the comparator
was not pre-registered.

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

### C. G1b: Earlier-Split Re-Development Check

Table 8 reports the earlier-split curve. At 2% capacity, the policy costs
0.009367 and the capacity-aware fair baseline costs 0.011377. The advantage is
**17.67%** [15.10%, 20.14%]; the month-stratified CI is [15.09%, 20.18%]. The
H2 reproduction checks pass exactly across 19 checks. **The two-month delay is
not identified:** the H2 split uses the same rows and labels under one- and
two-month delays. This is a split sensitivity, not a delay result.

**Table 8. G1b earlier-split curve (H2 split; delay not identified).**

| K | K frac | Policy | A: capacity-aware | A advantage | A 95% CI | B: H2 fair | B advantage |
|---:|---:|---:|---:|---:|---|---:|---:|
| 2,471 | 1% | 0.009842 | 0.011728 | 16.08% | [13.56%, 18.62%] | 0.014132 | 30.35% |
| 4,941 | 2% | 0.009367 | 0.011377 | **17.67%** | **[15.10%, 20.14%]** | 0.012671 | 26.07% |
| 12,351 | 5% | 0.008054 | 0.009858 | 18.30% | [15.55%, 20.85%] | 0.010277 | 21.63% |
| 24,702 | 10% | 0.007256 | 0.009165 | 20.83% | [18.21%, 23.32%] | 0.009043 | 19.76% |

The G1b net advantage is also a tail effect. Under the pre-registered absolute
top-1% definition, the tail accounts for **127.8%** of the net difference; the
other 99% are net worse by **0.000559** per application. The absolute tail is
**25.6% fraud** and mean amount **851.76**. The signed top 1% accounts for
165.1% of net, is 17.4% fraud, and has mean amount 478.61. Positive differences
total 843.72, negative differences total -347.27, and the net difference is
496.46 over 247,014 applications (0.002010 per application). The split and
classifier differ from V1; the result is a split sensitivity, not a delay
comparison and not an independent confirmation.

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
construction: the re-optimized policy **is** the oracle. The non-tautological
Part B result is the win rate against the re-tuned baseline, not the zero
regret. The verdict is **conditional**: the fixed deployment is cost-sensitive,
but the rule class beats the simple baseline family. A high win rate does not
erase the regret; a large regret does not erase the win rate. Both are reported.

**Oracle amendment.** The original pre-registered oracle was unconstrained; its
worst relative regret was **110.56%**, dominated by the 2% capacity gap. A2
replaced it with the capacity-matched oracle and was committed with the final
result. A2 is therefore **post-hoc**, not pre-registered. The capacity-matched
22.51% is the smaller of two defensible regrets; the unconstrained 110.56%
remains a valid description of the fixed deployment's distance from the best
unconstrained action rule.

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
most 0.19pp; the worst corrected relative bias is **1.15%**, also within the 5%
threshold. This recovery is a **known-propensity identity**: with correct
propensities and positivity, IPW is design-unbiased and AIPW is consistent. It
does not establish that a real queue's estimated propensities, missing
covariates, or overlap failures would be correctable. The empirical result is
the direction and magnitude of the **naive** bias: a team that ignores selection
overstates the advantage. A real deployment needs logged review decisions,
estimated propensities, overlap diagnostics, and a sensitivity analysis before
the claim can be called operational. G4 does not establish that the current
16.55% is an operational estimate.

### G. What Survives

**Table 12. What survives the audit.**

| Claim | Result | Status |
|---|---|---|
| Fair-baseline net advantage, unconstrained | 22.29% [19.71%, 24.95%] | Measured; post-hoc; absolute top 1% = 103% of net; rest ≈ flat/slightly worse |
| G1a advantage at 2% capacity | 16.55% [14.09%, 19.10%] under A1; 0.00% original comparator; 11.27% capacity-filling diagnostic | Post-design-check exploratory; absolute top 1% = 107% of net |
| G1a label-permutation null | Observed 16.55% vs null mean 4.35%; p = 0.002 | Post-hoc; not a selective-label correction |
| G1b earlier-split advantage | 17.67% [15.10%, 20.14%] | Earlier-split sensitivity; **delay not identified**; absolute top 1% = 128% of net |
| G1a interval under within-month dependence | Row CI adequate; widest block CI [14.13%, 19.03%] | Within-month only; between-month not identified |
| G3 fixed policy vs baseline | 100% win rate; worst capacity-matched regret 22.51%; unconstrained-oracle worst 110.56% | Conditional; A2 oracle post-hoc; fixed deployment cost-sensitive |
| G3 re-optimized rule class vs baseline | 100% win rate | Policy is the oracle by construction; win rate vs baseline is the finding |
| G4 selective-label scoping | Naive 18.5–23.1%; corrected 16.55–16.74% | Known-propensity identity; real-queue validity not established |

The claims are deliberately narrow. The paper reports what the design
identifies, not what a more favorable framing would suggest. Table 6 restates
the unconstrained result; Tables 7–10 report the capacity, earlier-split,
dependence, and cost audits; Table 11 reports the selective-label scoping;
Table 12 summarizes what survives. The 2026-12-07 correction audit is reported
in §6.H and [`reports/v3/correction_audit.md`](../reports/v3/correction_audit.md).

### H. The Correction Audit

An independent red-team review was run against the project's own headline. It
found four material defects, all verified against the artifacts.

1. **Tail definition.** The original report's 99.0% figure used the **signed**
   top 1%, not the pre-registered **absolute** top 1%. The absolute tail is
   24.1% fraud and higher-amount; the signed tail is 11.1% fraud and
   lower-amount. Under the absolute definition, the top 1% accounts for 107.2%
   of the net difference and the other 99% are net worse by 0.000141 per
   application.
2. **Comparator amendment.** The original pre-registered G1a comparator gave
   0.00% at 1%, 2%, and 5% and a `killed` verdict. A1 was adopted after that
   null design check. The final 16.55% is post-design-check exploratory, not
   confirmatory. A capacity-filling diagnostic gives 11.27%.
3. **Delay identification.** The H2 split uses the same rows and labels under
   one- and two-month delays. The "2-month delay" is not identified; 17.67% is
   an earlier-split sensitivity.
4. **Known-propensity identity.** IPW/AIPW recovery under known propensities is
   a mathematical identity. G4's empirical contribution is the naive bias
   magnitude, not a real-queue correction.

The correction does not change the frozen arithmetic. It changes what the
numbers mean. Under the conjunctive R1–R7 rule, the 22.29% claim is **not
reliable**. It is a documented boundary result: a concentrated net-cost tail
effect on a frozen synthetic benchmark, under a frozen cost matrix, with a
post-design-check comparator and a non-identified delay claim.

**Table 13. Correction audit summary.**

| Defect | Original claim | Corrected statement |
|---|---|---|
| Tail denominator | Top 1% = 99.0% of positive difference; 11.1% fraud; not higher-amount | Pre-registered absolute top 1% = 107.2% of net; 24.1% fraud; higher-amount; rest net worse by 0.000141/row |
| G1a comparator | 16.55% vs capacity-aware fair baseline; pre-registered | 16.55% under post-null A1; 0.00% under original comparator; 11.27% capacity-filling diagnostic; exploratory |
| G1b delay | 17.67% on a 2-month delay split | 17.67% on an earlier split; two-month delay not identified |
| G3 oracle | 22.51% worst capacity-matched regret | 22.51% post-hoc capacity-matched; 110.56% unconstrained; Part B zero regret definitional |
| G4 correction | Selection-correctable under known propensities | Known-propensity identity; naive bias 1.96–6.58pp; real queue not established |
| Overall verdict | Partially reliable | Not reliable under R1–R7; documented boundary result |

![Figure 3. Cumulative net difference versus the share of rows ranked by absolute paired difference.](figures/fig_tail_decomposition.png)

*Fig. 3. Cumulative net difference (as a share of the total net difference) versus the share of rows ranked by absolute paired difference. The curves rise above 1.0 before the top 1% and then decline toward 1.0: the net gain is created in the tail, and the remaining rows add a small negative amount. The x-axis is truncated at 5% to show the relevant region.*

---

## 7. Discussion

### A. Robustness Is Not Reliability

The original V1 result passed its operational checks. It had a calibrated
classifier, a chronological split, a cost-sensitive policy, a sensitivity
sweep, and a bootstrap interval. It still overstated the result by more than
half because the comparator was weak. The correction from 57.91% to 22.29% is
the first lesson. The red-team audit is the second: even after the fair-baseline
correction, the result was a tail effect, the capacity comparator had been
amended after a null design check, and the "delay" was not identified. A result
can survive stress tests, a fair-baseline correction, and a calibration gate,
and still fail an evidence audit. Reliability is not robustness. Robustness asks
whether the result changes under stress; reliability asks whether the result
should have been believed in the first place.

### B. The Tail, Not the Average

Both G1 results are tail effects. Under the pre-registered absolute top-1%
definition, the tail is 24.1% fraud and higher-amount in G1a, and 25.6% fraud
and higher-amount in G1b. The top 1% accounts for 107.2% and 127.8% of the net
difference; the other 99% are net worse by 0.000141 and 0.000559 per
application. The original report used the signed top 1%, which is 11.1% and
17.4% fraud and lower-amount, and described the result as "tail-driven" without
stating the out-of-tail reversal. The correct claim is narrower: a concentrated
net-cost reduction in a small high-cost tail, with approximately flat to
slightly negative performance elsewhere. A team that cares about average cost
should not read it as a uniform gain; a team that cares about the tail should
ask whether the tail is identifiable ex ante, because the decomposition selects
on realized labels. The correction is part of the result.

### C. Fixed Deployment Versus Rule Class

G3 separates two questions that are often conflated. The **fixed** policy,
using the assumed costs, beats the fixed baseline in every cost cell. Its
distance from the capacity-matched oracle is 22.51% at worst, but its distance
from the unconstrained oracle is 110.56% at worst; the two numbers answer
different questions, and both are reported. The **re-optimized** policy is the
capacity-matched oracle by construction, so its zero regret is a definition.
The non-tautological Part B result is that the rule class beats the re-tuned
baseline in every cell. The practical implication is not "the policy is optimal
everywhere." It is "the policy is a competitive rule class, the fixed
deployment is cost-sensitive, and the cost matrix must be estimated and
monitored."

### D. Capacity and Delay

The unconstrained net advantage is 22.29%. At 2% capacity the A1 comparator
gives 16.55%, but the original pre-registered comparator gives 0.00% and a
capacity-filling diagnostic gives 11.27%. Capacity reduces the advantage, as
expected; the honest range is 11.27%–16.55%, and the comparator was amended
after a null design check. The 17.67% result is an earlier-split sensitivity,
not a delay comparison: the H2 split uses the same rows and labels under one-
and two-month delays. None of these is independent confirmation. The test
windows were already used.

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
   production policy. Check whether the baseline actually uses the capacity it
   is given.
3. **Report the tail and the out-of-tail sign.** Average cost can hide a
   concentrated benefit or a concentrated loss. The pre-registered tail
   definition matters: signed and absolute tails can select different rows and
   support different stories. Report both, and state whether the rest of the
   population is helped or hurt.
4. **Stress the cost matrix jointly.** One-at-a-time sweeps can miss
   interactions. A fixed deployment can beat the baseline everywhere and still
   be far from the capacity-matched oracle in a plausible cost region.
5. **Audit the comparator's history.** A comparator amended after a null
   design check is not a confirmatory comparator, even if the amendment is
   defensible. Report the original result, the amendment, and a
   capacity-filling or stronger-comparator diagnostic.

### G. What Would Change the Conclusion

The conclusions would change if a fresh, unused test window showed a fair
advantage below 5% or an interval that includes zero; if the original
pre-registered comparator, rather than A1, produced a positive advantage; if a
like-for-like delay test identified a delay effect; if the out-of-tail net were
positive rather than negative; if a selective-label study with **estimated**
propensities and misspecification showed the naive bias is correctable in a
real queue; if a second dataset showed no advantage; if a probability
distribution over costs placed most mass in the fragile region; or if a richer
baseline family beat the policy. These are stated as falsifiers, not as future
work.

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
exactly. The main internal threats are **test-window reuse** and **comparator
history**: G1a, G1b, G2, and G3 analyze windows that V1/V2/V2.1 already used,
and A1 was adopted after the original pre-registered comparator produced a
0.00% advantage. A2 was committed with the final G3 result. The final G1a and
G3 comparisons are therefore exploratory, not confirmatory. The original
comparator and both G3 oracles are reported; the discarded design checks are
preserved. The G1a baseline also reviews 3,135 of 4,550 slots, so the primary
comparison is not fully capacity-matched; the capacity-filling diagnostic gives
11.27%.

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
probability distribution; the win rate is not a posterior. The point estimate
is sensitive to a small share of rows: under the pre-registered absolute top-1%
definition, the top 1% accounts for 103% (unconstrained), 107% (G1a), and 128%
(G1b) of the net difference, and the other 99% are net worse. The signed
definition used in the original reports selects only baseline-worse rows and
gives a different, more optimistic tail description. A post-hoc
label-permutation null for G1a lies above all 500 within-month shuffles (null
mean 4.35%, max 6.84%, p = 0.002); it rules out a simple label-alignment
artifact but does not model selective observation. Multiple analyses share one
test window, and no multiplicity correction is claimed across G1–G4. The exact
top-1% share is also sensitive to tie-handling at the 1% boundary; the
qualitative reversal is not.

### E. Label Validity

The one-month delay is simulated at the month level. Censored labels are
counted and excluded, never treated as negatives. The **two-month delay is not
identified**: the H2 split uses the same rows and labels under both regimes, so
G1b is an earlier-split check. G4 scopes selective observation with a
simulation: the naive observed-only estimate is optimistic by 1.96–6.58pp,
while IPW and AIPW recover the full-label truth under **known** propensities.
That recovery is an identity; a real review queue requires estimated
propensities, overlap diagnostics, and a misspecification analysis, which this
paper does not have. Selective-label validity is therefore **not established in
a real queue**; it is modeled and bounded in simulation, not solved.

### F. Dependence and Cost Uncertainty

Between-month dependence is not identified from two months. The block length is
measured in rows, not calendar time. The cost frontier uses a coarse grid; a
finer grid or a probability distribution over costs could change the estimated
win rate and regret. The capacity-matched oracle is a post-hoc modeling choice;
the unconstrained oracle gives a 110.56% worst regret and was replaced because
it conflated capacity with cost misspecification. Both are reported. The
"delay" result is not a delay manipulation. The tail decomposition selects on
realized labels, so it describes the ex-post distribution of the net gain, not
an ex-ante targeting rule; whether the tail is identifiable at decision time is
not established.

---

## 9. Conclusion and Future Work

This paper asked when a financial ML decision claim should be believed. The
answer is not a single metric. It is a sequence of gates: the decision unit must
match the data; labels must be represented honestly; time must run forward;
probabilities must be calibrated; costs and capacity must be explicit; the
advantage must survive operational stress; and the comparison must be fair and
reproducible.

The project's own correction is the clearest evidence for the framework. A
57.91% headline against a 0.5 cut-off became a 22.29% net advantage against the
best fair baseline. An independent audit then showed that the 22.29% is a
concentrated tail effect: the absolute top 1% accounts for 103% of the net
benefit, and the other 99% are approximately flat to slightly worse. At 2%
capacity the A1 comparator gives 16.55%, but the original comparator gave 0.00%
and a capacity-filling diagnostic gives 11.27%; the result is
post-design-check exploratory. The "2-month delay" is not identified; the
17.67% is an earlier-split sensitivity. The row interval is adequate within
month; between-month dependence is not identified. The fixed policy beats the
baseline in every cost cell but is cost-sensitive; the A2 oracle is post-hoc
and the re-optimized rule class is the oracle by construction. G4 shows that
ignoring selective observation overstates the advantage by 1.96–6.58pp; the
known-propensity correction is an identity, and a real review queue remains
unvalidated. These are narrower claims than the original headline, and they are
more defensible.

The paper's verdict is that the 22.29% claim is **not reliable under the
conjunctive R1–R7 rule**. It is a documented boundary result: a concentrated
net-cost tail effect on a frozen synthetic benchmark, under a frozen cost
matrix, with a post-design-check comparator, a non-identified delay claim, and
a known-propensity selective-label identity. The most important lesson is not
that the policy is good or bad. It is that a result can survive five stress
audits and still fail the evidence audit when the tail, the comparator history,
and the identification of the stress are examined adversarially.

Future work follows the remaining gates. **G5** will test external validity on a
second financial decision, but only after the boundary result is consolidated;
the charter's kill rule takes precedence over adding scope. **G6** will turn the
R1 construct table into a reusable checklist for account opening, credit, AML,
and collections. The flagship project remains a research and measurement study,
not a production fraud system.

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

**Table 14. Claim ledger with evidence labels and reversal conditions.**

| Claim | Label | Evidence | What would change it |
|---|---|---|---|
| Unconstrained fair net advantage 22.29% | Observed; absolute top 1% = 103% of net; rest net worse by 0.000064/row | `reports/ablation.json`; `reports/v3/correction_audit.md`; CI [19.71%, 24.95%] | A fresh window; a different cost matrix; a positive out-of-tail net |
| 57.91% vs 0.5 cut-off | Observed, inflated | `reports/decision_backtest.md` | Do not lead with it; it measures threshold placement |
| G1a 16.55% at 2% capacity | Observed, **post-design-check exploratory** | `reports/v3/intermediate/g1a_capacity.json`; CI [14.09%, 19.10%] | Original comparator result 0.00%; capacity-filling diagnostic 11.27% |
| G1a original comparator | Observed, killed | `reports/v3/intermediate/discarded_g1a_capacity_design_check_1.json` | 0.00% at 1/2/5%; -0.15% at 10% |
| G1a absolute tail | Observed; 107.2% of net; 24.1% fraud; higher-amount; rest net worse by 0.000141/row | `reports/v3/correction_audit.md` | A positive out-of-tail net; a different tail definition |
| G1a label-permutation null | Observed, post-hoc | `reports/v3/intermediate/g1a_null.json`; null mean 4.35%, 95% [3.32%, 5.50%], max 6.84%; p = 0.002 | G1b not tested; selective labels not modeled |
| G1b 17.67% at 2% capacity | Observed, **earlier-split sensitivity** | `reports/v3/intermediate/g1b_delay.json`; CI [15.10%, 20.14%] | A like-for-like delay test; fresh window |
| Two-month delay | **Not identified** | H2 rows/labels identical under one- and two-month delays | A real delay manipulation |
| G1b absolute tail | Observed; 127.8% of net; 25.6% fraud; higher-amount; rest net worse by 0.000559/row | `reports/v3/correction_audit.md` | A positive out-of-tail net |
| G2 row adequate within month | Inferred | `reports/v3/intermediate/g2_temporal.json`; p_min 0.19 | Day-level or multi-month dependence test |
| G2 between-month dependence | Not identified | Two months; month-cluster diagnostic | More time clusters |
| G3 fixed policy wins 100% of cost cells | Observed | `reports/v3/intermediate/g3_cost_frontier.json` | Different cost grid or baseline family |
| G3 worst capacity-matched regret 22.51% | Observed, **post-hoc A2** | Same; unconstrained oracle worst 110.56% | Different grid or oracle definition |
| G3 rule class robust | Inferred; Part B policy is the oracle | Part B 100% win rate; zero regret definitional | Different baseline family |
| G4 naive selective-label bias | Observed | Naive 18.5–23.1%; truth 16.55% | A different observation mechanism |
| G4 known-propensity correction | **Identity, not empirical** | IPW/AIPW 16.55–16.74% | Estimated propensities and misspecification |
| Fixed deployment is cost-robust | Not claimed | Worst capacity-matched regret 22.51% | A cost-robust redesign |
| Production readiness | Not claimed | No deployment or monitoring record | A production study |
| External validity | Not claimed | One synthetic benchmark | A second dataset and site |
| Reliability under R1–R7 | **Not reliable** | R2, R6, R7 partial; comparator and delay corrections | A confirmatory comparator, a real delay test, and external replication |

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
python -m src.v3.correction_audit          # red-team correction audit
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
- Correction audit: `reports/v3/intermediate/correction_audit.json`
- Pre-registrations: `docs/specialization/`
- Research ledger: `docs/research_ledger.md`

**Not reproducible from this repository alone.** The exact commercial cost
matrix of a real institution; proprietary application data; a production
review queue; a like-for-like delay manipulation (the H2 split is not one).

---

## Appendix C — R1–R7 Checklist

**Table 14. R1–R7 profile for the corrected claim.**

| Gate | Check | Verdict | Evidence |
|---|---|---|---|
| R1 Construct | Decision unit is an application, not a transaction | Pass with correction | `ARCHIVE.md`; account-opening |
| R2 Labels | Delay, censoring, selection represented or bounded | **Partial** | One-month delay simulated; two-month delay not identified; G4 is a known-propensity identity |
| R3 Time | Chronological split; preprocessing within train | Pass with caveat | Test windows reused; no shuffling |
| R4 Probability | ECE gate passed | Pass with caveat | Validation ECE 0.0033; block-stratum ECE 0.0600 |
| R5 Decision | Actions, costs, capacity explicit | Pass with caveat | Cost matrix assumed; G3 grid an uncertainty set |
| R6 Stress | Capacity, delay, drift, retraining, subgroups | **Partial** | Capacity A1 post-design-check; delay not identified; G3 A2 post-hoc; G4 identity |
| R7 Evidence | Fair baseline, interval, claim ledger, reproduction | **Partial** | Original comparator 0.00%; tail reversal; reused window; no multiplicity correction |

The checklist is not a score. A single failed gate blocks the claim. The
project's own history shows why: V1 passed several gates and still failed R7.
Under the conjunctive rule, the 22.29% claim fails R2, R6, and R7; it is **not
reliable**. It is a documented boundary result, not a production claim.
