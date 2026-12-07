# Decision Reliability for Financial Machine Learning (Financial ML) — Flagship Project Charter

> **Repository:** `delayed-label-fraud-decisioning`  
> **Document:** Flagship project charter  
> **Status:** Adopted v1.0 — correction audit. R1–R7 approved. G1a is
> post-design-check exploratory (16.55% under A1; 0.00% under the original
> comparator; 11.27% capacity-filling diagnostic); G1b is an earlier-split
> sensitivity and the two-month delay is **not identified**; G2 row adequate
> within month; G3 conditional with a post-hoc A2 oracle; G4 quantifies naive
> bias but its known-propensity correction is an identity. The 22.29% claim is
> **not reliable under the conjunctive R1–R7 rule**. G5 deferred. Not a
> validated standard.  
> **Date:** 2026-12-04  
> **Owner:** Ken Ira Lacson Talingting  
> **Scope:** Flagship research project. The applied product is a separate
> repository (`onboarding-audit`).

> **At a glance (corrected).** This repository is the **flagship project** of a
> specialization on decision reliability in financial ML. It defines seven audit
> gates (R1–R7) and executes G1–G4:
>
> - **Unconstrained:** **22.29%** [19.71%, 24.95%] net advantage. Under the
>   pre-registered absolute top 1%, the tail is **37.1% fraud and higher-amount**
>   and accounts for **103%** of the net difference; the other 99% are net worse
>   by 0.000064/application.
> - **G1a (capacity):** **16.55%** [14.09%, 19.10%] under A1; **0.00%** under
>   the original pre-registered comparator; **11.27%** against a capacity-filling
>   diagnostic. Post-design-check exploratory.
> - **G1b:** **17.67%** [15.10%, 20.14%] on an earlier split; the two-month
>   delay is **not identified**.
> - **G2:** row interval adequate for **within-month** dependence;
>   between-month dependence is not identified.
> - **G3:** fixed policy wins **100%** of the cost grid; worst capacity-matched
>   regret **22.51%**, unconstrained-oracle worst **110.56%**; A2 is post-hoc.
> - **G4:** naive selective-label estimate optimistic by **1.96–6.58pp**;
>   known-propensity IPW/AIPW recovery is an **identity**, not a real queue.
>
> **The 22.29% claim is not reliable under the conjunctive R1–R7 rule.**

> **CORRECTION 2026-12-07 (v1.0).** An independent red-team audit found five
> material interpretation defects, all verified against the artifacts:
>
> 1. The 99.0% G1a tail used the **signed** top 1%, not the pre-registered
>    **absolute** top 1%. Under the absolute definition the top 1% is 24.1%
>    fraud/higher-amount (not 11.1%/lower-amount) and accounts for 107.2% of the
>    net difference; the other 99% are net worse by 0.000141/application. The
>    unconstrained and G1b absolute tails show the same reversal.
> 2. The original pre-registered G1a comparator gave **0.00%** at 1%, 2%, and
>    5% and a `killed` verdict. A1 was adopted after that null design check; the
>    final 16.55% is **post-design-check exploratory**, not confirmatory. A
>    capacity-filling diagnostic gives 11.27%.
> 3. The "2-month delay" is **not identified**: the H2 split uses the same rows
>    and labels under one- and two-month delays. The 17.67% is an earlier-split
>    sensitivity.
> 4. G3's A2 oracle was committed with the final result; it is **post-hoc**.
>    The unconstrained-oracle worst regret is 110.56%.
> 5. G4's known-propensity IPW/AIPW recovery is an **identity**, not a
>    real-queue validation.
>
> **Updated verdict:** the 22.29% claim is **not reliable under the
> conjunctive R1–R7 rule**. It is a documented boundary result. The correction
> report is
> [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md); the
> disposition is [`red_team_audit.md`](red_team_audit.md).

---

## 0. Decision record

**Decision.** Reposition this repository from a completed course project into
the **flagship project** of a specialization: **Decision Reliability for
Financial ML**. The submitted course artifact is preserved. New claims must pass
the audit protocol in §4 before they are reported.

**Why.** The course project answered a narrow question: does a cost-sensitive
policy beat a naive baseline? The stronger question is: *when should anyone
believe that comparison?* This repository already contains the evidence for the
stronger question. Its own headline fell from **57.91%** to **22.29%** when the
baseline was made fair, and its decision unit was misdescribed as a transaction
for two versions. Those are reliability failures, not modeling failures. They
are the most interesting thing the project produced.

**Options considered.**

| Option | What it means | Why not |
|---|---|---|
| A. Leave as archive | Keep v2.1.0 as the final state | Abandons the strongest material: the correction itself |
| B. Rewrite as a product | Turn this into an app like `onboarding-audit` | Duplicates the product and loses the research identity |
| C. Add a research layer | Preserve the course record; add definitions, an audit protocol, and a bounded research agenda | **Chosen** |

**What changes.** Framing, claims, roadmap, and the public reading order.

**What does not change.** The submitted paper, the frozen split, the cost
matrix, and the V1/V2/V2.1 results. They are evidence, not drafts to be
rewritten. Corrections are added as labels and notes, not by silently editing
history.

**Reversal.** If the fair-baseline stress test in §7 collapses the advantage
below the pre-registered threshold, the thesis narrows from "the policy is
reliable" to "here is where it stops being reliable." That is still a result,
but the positioning changes.

### 0.1 Research protocol

The project follows the **research-protocol** standard:

- Pre-register the hypothesis, endpoint, baseline, and kill criterion before
  the confirmatory run.
- No test-set reuse without labeling the result **exploratory**.
- Record every study in [`research_ledger.md`](research_ledger.md) with its
  design, estimand, baseline, validity argument, result, decision, and limits.
- Label every material claim **Observed**, **Derived**, **Inferred**, or
  **Assumed**.
- Report negative results and non-findings.
- State what would change the decision.

G1a and G1b are **pre-registered exploratory re-analyses**: the hypotheses and
kills were frozen before execution, but the test windows had already been used
by V1/V2/V2.1. They are not independent out-of-sample confirmations.

---

## 1. The question

Financial ML systems are usually evaluated as predictors. They are deployed as
**decision rules**. The gap between the two is where reliability is lost.

A model can have good discrimination, pass calibration, and still support a bad
decision because:

- the label arrives after the decision;
- the label is observed only for cases the incumbent policy chose to
  investigate;
- the cost of an error is asymmetric, unknown, or changes with the amount;
- review capacity is finite;
- the population drifts, and the policy's own decisions change the future data;
- the comparator was weak, so the measured advantage was mostly a threshold
  artifact.

The project has studied delay, asymmetric costs, capacity, and drift. It scopes
selective labels in G4 (a known-propensity simulation) but does not model
feedback. The V2.1 correction exposed the weak
comparator. The specialization starts from the comparator because it is the one
the project can prove with its own record.

**The central claim of this charter:**

> A result can survive every operational stress test and still fail the
> evidence audit. Reliability is not robustness. Robustness asks whether the
> result changes under stress. Reliability asks whether the result should have
> been believed in the first place.

---

## 2. Definition

**Decision reliability** is the property that a decision policy's measured
advantage survives an adversarial audit of:

1. the **decision construct** — the unit, action set, and population match the
   data-generating process;
2. the **labels** — delay, censoring, selection, and noise are represented or
   bounded;
3. the **time order** — features are point-in-time and the split is
   chronological;
4. the **probability** — the score means what the policy assumes it means;
5. the **decision model** — costs, actions, and capacity are explicit and
   stress-tested;
6. the **operating stress** — delay, capacity, drift, retraining, and subgroup
   variation are tested;
7. the **evidence** — the baseline is the strongest fair one, the uncertainty
   is appropriate, and the claim is reproducible.

A claim is **reliable** when it passes all seven gates. A policy is reliable
*relative to a claim*: the same policy can be reliable for "lower cost than
approve-all" and unreliable for "lower cost than the best cost-optimal rule."

Reliability is therefore a **profile**, not a scalar. It is reported as a set
of gate verdicts with evidence, not as a single score.

### 2.1 Three layers

| Layer | Question | Typical failure |
|---|---|---|
| Prediction reliability | Is `p` calibrated and discriminative? | Good AUC, wrong probabilities |
| Decision reliability | Does the policy minimize cost under the operating constraints? | Right probabilities, wrong action set or cost model |
| Evidence reliability | Would the measured advantage survive a fair comparison and a re-run? | Right policy, weak baseline, optimistic interval |

The course project spent most of its effort on the first two. The
specialization makes the third the primary object.

### 2.2 What reliability is not

- It is not accuracy, AUC, F1, or calibration alone.
- It is not "the model generalizes" in the abstract.
- It is not a compliance certification or a production-readiness claim.
- It is not a guarantee that the policy is optimal; it is a judgment that the
  evidence for the policy is adequate for the stated decision.

---

## 3. Why this is a specialization

The same seven questions recur across financial ML:

| Domain | Decision | Delayed / selective label | Asymmetric cost |
|---|---|---|---|
| Account opening | approve / review / reject | fraud discovered after onboarding | false rejection vs fraud loss |
| Credit underwriting | approve / price / decline | default observed after months | lost margin vs default loss |
| Transaction fraud | approve / challenge / block | chargeback after weeks | friction vs fraud loss |
| AML | escalate / close | investigation outcome after review | analyst cost vs regulatory penalty |
| Collections | contact / restructure / write off | recovery after treatment | contact cost vs loss given default |

The transferable skill is not a model class. It is the ability to **audit a
decision claim**: find the construct error, the leak, the weak baseline, the
censored label, the cost assumption, and the interval that ignores dependence.

This is distinct from MLOps (how to serve a model) and from model-risk
compliance (how to document a model for a regulator). It sits between them: the
measurement science that makes either activity meaningful.

---

## 4. The reliability audit protocol (R1–R7)

The gates are sequential in presentation but **conjunctive in verdict**. A
failure at any gate blocks the claim, regardless of the others. R7 can
invalidate a result that passed R1–R6; that is exactly what happened here.

| Gate | Core question | Minimum test | Failure mode |
|---|---|---|---|
| **R1 Construct** | Does the decision unit match the data? | Written construct table: unit, action set, population, time | Evaluating a transaction policy on account-opening data |
| **R2 Labels** | Are labels observed, delayed, censored, or selected? | Observation diagram + censoring count + selection assumption | Treating unobserved fraud as legitimate |
| **R3 Time** | Is every feature available at decision time? | Chronological split + point-in-time feature audit | Random split, target leakage, future aggregate |
| **R4 Probability** | Does `p` mean `P(fraud)` where it is used? | Reliability curve + ECE gate | Uncalibrated score fed into expected cost |
| **R5 Decision** | Are actions, costs, and capacity explicit? | Cost matrix + argmin rule + sensitivity sweep | Hidden threshold, omitted review action, untested cost |
| **R6 Stress** | Does the advantage survive plausible operating shifts? | Pre-registered delay, capacity, drift, retraining, subgroup tests | One-shot result presented as robust |
| **R7 Evidence** | Is the comparator the strongest fair one? | Fair baseline + interval + claim ledger + reproduction | Beating a 0.5 cut-off on a 1% base rate |

### R1 — Construct validity

**Question.** Is the decision unit the one the data actually measures?

**Minimum test.** A one-page construct table: unit of analysis, action set,
population, decision time, label time, and the mapping to the dataset. Every
column must be defensible from the data card, not from the project narrative.

**Failure mode.** A policy that is internally coherent but answers a different
decision than the one claimed. The numbers can be correct and the framing
wrong.

**This project.** **Fail, then corrected.** BAF is one million online
**account-opening** applications, not transaction authorizations. The V1
narrative and the submitted paper describe transactions and use
`proposed_credit_limit` as a transaction-amount proxy. `ARCHIVE.md` records the
correction: the result is valid as an account-opening cost-sensitive policy
study. The submitted artifact is preserved; the correction is the record.

### R2 — Label validity

**Question.** Who gets a label, when, and why?

**Minimum test.** An observation diagram with four states: observed on time,
observed late, censored, never observed. Report the count and rate of each. If
labels are selective, state the selection mechanism and its direction of bias.

**Failure mode.** Treating censored or unreviewed cases as negatives; measuring
on a label set that the incumbent policy selected.

**This project.** **Partial.** The one-month delay is simulated
(`label_month = month + 1`), and the 9.68% censored month is counted and
excluded, not labeled negative. The two-month regime raises censoring to 20.50%
and still reports it. **Selective observation** is now scoped by G4: the naive
observed-only estimate is optimistic by 1.96–6.58pp; IPW and AIPW recover the
full-label truth when propensities are known, but a real queue is not
established. Selection is no longer unmodeled, but it is not solved.

### R3 — Temporal validity

**Question.** Is the past the only thing the model sees?

**Minimum test.** A chronological split with no shuffling; preprocessing fit on
the training window; a feature-availability audit for every column; one
documented use of the test window.

**Failure mode.** A random split on temporal data, a future aggregate, or
preprocessing fit on the full dataset. The result looks better because the
model has seen the future.

**This project.** **Pass with caveat.** Train months 0–2, validation 3–4, test
5–6, censored 7. No shuffling. Preprocessing is fit within each training fold.
The test window was used once for the V1 policy. V2.1 reuses the same test
window to evaluate fair baselines tuned on validation; that is an evaluation,
not tuning, but it is still a second look at the same window and is recorded
as a caveat, not hidden.

### R4 — Probability validity

**Question.** Does `p` mean what the expected-cost rule assumes?

**Minimum test.** A reliability curve and ECE on the window where decisions are
made. If a calibration step is applied, it must be fit before the evaluation
window and documented. Check calibration by relevant stratum, not only in
aggregate.

**Failure mode.** A ranking score used as a probability; good aggregate ECE
that hides a badly calibrated high-risk stratum.

**This project.** **Pass with caveat.** Validation ECE is **0.0033** (gate
< 0.05); no calibration step is applied. The aggregate gate passes. The
stratified check (H6) found a block-stratum ECE of **0.0600**, above the gate,
but bounded the resulting cost bias at roughly **2.1%** — below the 5%
materiality threshold. Aggregate calibration is not stratified calibration;
the caveat stays visible.

### R5 — Decision validity

**Question.** Are the actions, costs, and capacity the real ones?

**Minimum test.** A frozen cost matrix with a source or an explicit assumption
for every entry; the argmin rule as the source of truth; a sensitivity sweep
over every cost parameter; a capacity constraint if review is finite.

**Failure mode.** A threshold chosen to make a metric look good; a review action
omitted because it is inconvenient; a cost matrix treated as ground truth.

**This project.** **Pass with caveat.** Three actions (approve, review, block),
an explicit expected-cost rule, amount-conditioned fraud loss, and a 2×
one-at-a-time sensitivity sweep. Minimum advantage vs the strongest 0.5
baseline is 47.76% at `review_cost=0.04`. Capacity is implemented and tested in
V2 (H1). G3 adds a **125-cell joint grid**: the fixed policy beats the baseline
in all cells, but its worst capacity-matched regret is **22.51%**, so the
deployment is **cost-sensitive**; the re-optimized rule class wins all 27
Part B cells. Caveats: the cost matrix is an assumption, not an estimate; the
amount is a proxy (`proposed_credit_limit`); the joint grid is an uncertainty
set, not a probability distribution.

### R6 — Stress validity

**Question.** Does the advantage survive the conditions the measurement did not
control?

**Minimum test.** Pre-register hypotheses, thresholds, and kill criteria before
the tests run. Report every verdict, including non-findings. Do not add tests
after seeing the result.

**Failure mode.** A single split presented as robust; a stress test run only
against the weak comparator; a non-finding reported as a success.

**This project.** **Partial.** Six hypotheses were pre-registered and reported:

| Test | Verdict | Key result | Comparator |
|---|---|---|---|
| Review capacity | Survived | 44.25% at 2% capacity (K = 4,550) | LGBM + 0.5 |
| Two-month delay | Survived | 58.08% on a separate split | LGBM + 0.5 |
| Rolling retraining | Confirmed, fragile | LR selected both steps; LGBM–LR gap 4.25% / 4.17% | Classifier comparison |
| Feature drift | Survived | Max PSI 3.94; 9/28 features drift | Diagnostic; no baseline |
| Group disparity | Killed | Max block-rate disparity 2.26pp < 5pp | Diagnostic; no baseline |
| Stratified calibration | Killed | Block-stratum ECE 0.0600; bias ~2.1% | Diagnostic; no baseline |

**Historical note (2026-12-07).** These are V2 results against LGBM + 0.5, not
the fair baseline. The H2 "two-month delay" uses the same rows and labels as a
one-month delay with the same split; the delay is not identified. G1b is an
earlier-split check, not a delay test.

The **comparator column is the problem.** The baseline-relative tests — H1
capacity and H2 delay — were run against the naive 0.5 cut-off, not against the
fair cost-optimal baseline that V2.1 later showed to be the real competitor.
Those verdicts are evidence about the *policy vs a naive rule*, not about the
*policy vs the best simple rule*. H3–H6 are classifier, drift, fairness, and
calibration diagnostics; they do not substitute for a fair-baseline comparison.
This was the first open question in §7 (G1). **G1a answered the capacity
half** at **16.55%** [14.09%, 19.10%] on the V1 window under A1, but the original
pre-registered comparator gave 0.00% and A1 was adopted after that null. **G1b
answered an earlier-split question**, not a delay question: **17.67%**
[15.10%, 20.14%] on the H2 split, where the two-month delay is not identified.
Both are exploratory; both absolute tails account for more than 100% of their
net differences.

### R7 — Evidence validity

**Question.** Is the measured advantage an artifact of the comparison?

**Minimum test.** The strongest fair baseline, tuned only on validation,
applied unchanged to test. A paired interval that respects the dependence
structure. A claim ledger with measured, pre-registered, post-hoc,
non-finding, and limitation labels. A reproduction command.

**Failure mode.** Beating a 0.5 cut-off on a 1% base rate; choosing the
baseline after seeing the result; a row bootstrap that understates temporal
dependence; a headline that survives in the README after the analysis
contradicts it.

**This project.** **Partial.** V2.1 added the fair cost-optimal single- and
two-threshold baselines, tuned on validation and applied to test. The result is
**22.29%** lower cost per application than the best fair baseline, 95% CI
**[19.71%, 24.95%]**, above the 5% effect-size threshold. The 57.91% figure
against a 0.5 cut-off is disclosed as inflated. Caveats: the fair baseline was
added **post-hoc**, after the V1 headline; the paired bootstrap resamples rows
and likely understates temporal dependence (the month-stratified CI is a
partial check); multiple analyses share one test window; and there is no
correction for the number of comparisons across V2 and V2.1.

G1a re-ran the **2% capacity** endpoint against a capacity-aware fair baseline:
**16.55%** [14.09%, 19.10%] under A1. The original pre-registered comparator
gave **0.00%** at 1%, 2%, and 5% and a `killed` verdict; A1 was adopted after
that null design check, so the final result is **post-design-check exploratory**,
not confirmatory. A capacity-filling diagnostic gives **11.27%**. The
pre-registered absolute top 1% is 24.1% fraud and higher-amount; it accounts for
107.2% of the net difference, and the other 99% are net worse by
0.000141/application. The claim is a concentrated net-cost tail effect, not a
broad or confirmatory improvement. This strengthens R7 for capacity only
conditionally and does not remove the reused-test-window or comparator-history
caveats.

G1b repeated the test on the H2 split: **17.67%** [15.10%, 20.14%]. The
two-month delay is **not identified**: the H2 split uses the same rows and
labels under one- and two-month delays. It is an earlier-split sensitivity, not
a delay comparison.

G2 audits the G1a interval: the row CI stands for **within-month** dependence
(permutation p = 0.19; widest block CI [14.13%, 19.03%]). Between-month
dependence is **not identified** from two months.

---

## 5. Case study: what the audit found here

### 5.1 The sequence

| Version | Question | Headline | What it missed |
|---|---|---|---|
| V1 | Does a cost-sensitive policy beat a static 0.5 cut-off? | 57.91% lower cost | The decision unit and the comparator |
| V2 | Does the advantage survive operational stress? | Six verdicts: 3 survived, 1 fragile, 2 killed | Both baseline-relative stress tests (H1, H2) used the naive comparator |
| V2.1 | Does it beat the best simple rule? | **22.29%** lower cost | The fair baseline was post-hoc; dependence is understated |
| G1a | Does the fair advantage survive 2% capacity? | **16.55%** [14.09%, 19.10%] under A1; 0.00% original comparator; 11.27% capacity-filling | Post-design-check exploratory; absolute top 1% = 107.2% of net |
| G1b | Does it survive an earlier split? | **17.67%** [15.10%, 20.14%] | Earlier-split sensitivity; delay not identified; absolute top 1% = 127.8% of net |
| RT-1 | Does the headline survive an independent red team? | Not reliable under R1–R7 | Correction audit; tail reversal; comparator and delay defects |

### 5.2 The headline correction

| Strategy | Cost / application |
|---|---:|
| Approve-all | 0.018928 |
| LGBM + static 0.5 (V1's strongest 0.5 baseline) | 0.017798 |
| Cost-optimal single threshold (validation-tuned) | 0.012512 |
| Cost-optimal two-threshold (validation-tuned, best fair baseline) | 0.009640 |
| **Deployed policy (amount-conditioned, three actions)** | **0.007491** |

The gain decomposes sequentially, not additively:

| Step | Cost / application | Reduction vs previous step |
|---|---:|---:|
| Approve-all | 0.018928 | — |
| + cost-optimal single threshold | 0.012512 | 33.89% |
| + review action (two thresholds) | 0.009640 | 22.96% |
| + amount-conditioned loss (deployed) | 0.007491 | 22.29% |

The final reduction is the product of the steps, not their sum. Most of the
57.91% headline was threshold placement, not modeling.

### 5.3 The lesson

The project ran operational stress tests, and reported the failures. It still
overstated its result by more than half. The failure was not in the classifier,
the split, or the calibration. It was in the **comparison**.

That is the specialization's founding example: **robustness is not
reliability.** A policy can survive delay, capacity, drift, and retraining
checks against a weak comparator and still fail the evidence audit.

### 5.4 The G1a result (capacity)

G1a re-ran the capacity test against the **capacity-aware fair baseline**. At
`K = 2%` (4,550 reviews), the policy's advantage is **16.55%** (95% CI
**[14.09%, 19.10%]**) under A1. The original pre-registered comparator gave
**0.00%** at 1%, 2%, and 5% and a `killed` verdict; A1 was adopted after that
null design check. A capacity-filling diagnostic gives **11.27%**. The result
is post-design-check exploratory, not confirmatory.

Under the pre-registered **absolute** top 1%, the tail is 24.1% fraud and
higher-amount; it accounts for **107.2%** of the net difference, and the other
99% are net worse by **0.000141** per application. The original report quoted
the **signed** top 1% (11.1% fraud, lower-amount, 99.0% of the positive
difference), which is not the pre-registered diagnostic. The claim is a
concentrated net-cost tail effect, not a broad or uniformly better improvement.
Positive differences total 654.04 and negative differences total -206.33, so
the policy is not uniformly better.

The test window is reused, so this is not an independent confirmation. Full
report:
[`reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md);
correction: [`reports/v3/correction_audit.md`](../reports/v3/correction_audit.md).

**G1b (earlier split).** On the H2 split (train 0–1, validation 2–3, test 4–5),
the policy beats the capacity-aware fair baseline by **17.67%**
[15.10%, 20.14%] at 2% capacity. The two-month delay is **not identified**: the
same rows and labels are used under one- and two-month delays. The absolute top
1% is 25.6% fraud and higher-amount; it accounts for 127.8% of the net
difference, and the other 99% are net worse by 0.000559/application. This is an
earlier-split sensitivity, not a delay comparison. The H2 reproduction checks
pass exactly. Full report:
[`reports/v3/g1b_delay.md`](../reports/v3/g1b_delay.md).

**G2 (temporal dependence).** The G1a row interval stands for **within-month**
dependence: the permutation null does not reject random order (minimum
p = 0.19), the widest block interval is [14.13%, 19.03%], and the design effect
is 0.91–1.01. Autocorrelation is near zero at lags 1–1,000. **Between-month**
dependence is **not identified** from two months; the month-cluster range is
diagnostic only. Full report:
[`reports/v3/g2_temporal_dependence.md`](../reports/v3/g2_temporal_dependence.md).

**G3 (cost misspecification).** On the 125-cell joint grid, the fixed policy
beats the baseline in **100%** of cells (mean advantage 16.25%), but its worst
capacity-matched regret is **22.51%** (FP 0.05, review 0.01, residual 0.60).
The re-optimized rule class wins **100%** of the 27-cell grid. Verdict:
**conditional**; the rule class is robust, the frozen deployment is
cost-sensitive. Amendment A2 replaced an unconstrained oracle that conflated
the 2% capacity gap with cost misspecification; the design check is discarded.
Full report:
[`reports/v3/g3_cost_frontier.md`](../reports/v3/g3_cost_frontier.md).

**G4 (selective labels).** In a pre-registered simulation, the naive
observed-only estimate is optimistic by **1.96–6.58pp**. IPW and AIPW recover
the full-label truth when propensities are known (worst corrected relative bias
**1.15%**), but this is a **known-propensity identity**, not an empirical
real-queue result. A real queue requires logged review decisions, estimated
propensities, overlap diagnostics, and misspecification analysis. Full report:
[`reports/v3/g4_selective_labels.md`](../reports/v3/g4_selective_labels.md).

---

## 6. Evidence map and claim ledger

Status vocabulary: **Measured**, **Pre-registered**, **Post-hoc**,
**Non-finding**, **Limitation**, **Superseded**.

| Claim | Status | Evidence | What would change it |
|---|---|---|---|
| Policy beats the best fair cost-optimal threshold by 22.29% | Measured; fair baseline added post-hoc | `reports/ablation.md`; CI [19.71%, 24.95%] | A different validation window, cost matrix, or fair-baseline definition |
| Policy beats a 0.5 cut-off by 57.91% | Measured, inflated comparison | `reports/decision_backtest.md`; CI [53.95%, 62.13%] | Do not lead with it; it mostly measures threshold placement |
| Classifier choice is a non-finding | Pre-registered noise band | `reports/model_comparison.md`; top gap 1.07% < 5% | A gap above 5% that survives the same folds |
| Advantage vs LGBM + 0.5 survives 2% review capacity | Pre-registered | `h1_capacity.json`; 44.25% vs LGBM + 0.5 | Re-run against the fair baseline; capacity below 2% |
| Advantage at 2% capacity vs the capacity-aware fair baseline | **Post-design-check exploratory; A1 comparator** | `reports/v3/g1_fair_baseline_stress.md`; 16.55% [14.09%, 19.10%]; original comparator 0.00%; capacity-filling diagnostic 11.27%; absolute top 1% = 107.2% of net; rest net worse by 0.000141/row | The original comparator result; a fresh test window; a capacity-filling baseline |
| Advantage at 2% capacity vs the frozen V2.1 baseline | Supporting only | 23.37% [20.89%, 25.93%] | Weaker than the capacity-aware comparator at 2%; do not lead with it |
| Advantage on the H2 earlier split | **Earlier-split sensitivity; delay not identified** | `reports/v3/g1b_delay.md`; 17.67% [15.10%, 20.14%]; absolute top 1% = 127.8% of net; rest net worse by 0.000559/row | A like-for-like delay manipulation or a fresh window |
| G1a interval under within-month dependence | **Row adequate; between-month not identified** | `reports/v3/g2_temporal_dependence.md`; p_min 0.19; widest block CI [14.13%, 19.03%] | A day-level or multi-month dependence test |
| Policy beats the fixed fair baseline across the joint cost grid | **Conditional; 100% win rate, worst capacity-matched regret 22.51%; unconstrained-oracle worst 110.56%** | `reports/v3/g3_cost_frontier.md` | A different cost grid or a probability distribution over costs |
| Re-optimized rule class vs the re-tuned baseline | **100% win rate; policy is the capacity-matched oracle by construction** | G3 Part B | A different baseline family |
| Naive selective-label estimate | **Optimistic by 1.96–6.58pp** | `reports/v3/g4_selective_labels.md` | A real queue with estimated propensities |
| Selection-correctable under known propensities | **Known-propensity identity; not empirical** | G4; worst corrected relative bias 1.15% | Estimated propensities, misspecification, overlap failure |
| Selective-label validity in a real review queue | **Not established** | G4 is simulated | Logged real review decisions |
| Advantage vs LGBM + 0.5 on the H2 earlier split | Historical; **delay not identified** | `h2_delay_2m.json`; 58.08% vs LGBM + 0.5 | A like-for-like delay test; fair-baseline comparison |
| Drift exists but is concentrated in low-importance features | Pre-registered | `h4_drift.json`; max PSI 3.94, 9/28 features | Drift in a top-importance feature that changes decisions |
| Block-rate disparity is a non-finding; review-rate disparity is larger | Pre-registered + post-hoc note | `h5_fairness.json`; 2.26pp | A different fairness metric, threshold, or decision rule |
| Block-stratum calibration fails, but the bias is bounded | Pre-registered | `h6_stratified_calibration.json`; ~2.1% | A materiality check above 5% |
| BAF is transaction authorization data | **Superseded** | `ARCHIVE.md` | Corrected to account-opening |
| The system is production-ready | **Not claimed** | — | A deployment, monitoring, and incident record that does not exist |

**Rule.** No new claim enters this table without a source file, an interval
where applicable, and a stated reversal condition.

**Current verdict (v1.0, 2026-12-07).** The 22.29% claim is **not reliable
under the conjunctive R1–R7 rule**. The net mean is positive, but under the
pre-registered absolute top-1% definition it is a **concentrated tail effect**:
the top 1% accounts for 103% (unconstrained), 107% (G1a), and 128% (G1b) of the
net difference; the other 99% are net worse by 0.000064, 0.000141, and 0.000559
per application. The original signed-tail figures (99.0% / 97.2% of the positive
difference, 11.1% / 17.4% fraud, lower-amount) are a different, more optimistic
description and are not the pre-registered diagnostic. G1a's original comparator
gave 0.00% at 1%, 2%, and 5%; A1 was adopted after that null design check, so
16.55% is post-design-check exploratory; a capacity-filling diagnostic gives
11.27%. G1b is an earlier-split sensitivity; the two-month delay is not
identified. G3's A2 oracle is post-hoc (unconstrained worst 110.56%;
capacity-matched 22.51%) and Part B's zero regret is definitional. G4's
known-propensity recovery is an identity; the naive bias is 1.96–6.58pp and a
real queue is not established. G2 remains the one clean diagnostic: the row
interval is adequate within month; between-month dependence is not identified.
R3–R5 pass with caveats; R1 is corrected; R2, R6, and R7 are partial. Under the
conjunctive rule, the claim **fails**. It is a documented boundary result, not a
general, production, or external-validity claim.

---

## 7. Gaps and the V3 agenda

The agenda is ordered by **credibility gained per unit of work**, not by
novelty. G1–G4 are complete but corrected; G5 is **deferred** until the
boundary result is consolidated. The others are scoped but gated.

### G1 — Does the fair-baseline advantage survive the stress tests? (Priority 1)

**Status:** G1a and G1b executed 2026-12-04; corrected 2026-12-07. G1a is
**16.55%** [14.09%, 19.10%] under A1, but the original pre-registered comparator
gave **0.00%** at 1%, 2%, and 5% and A1 was adopted after that null design
check; a capacity-filling diagnostic gives **11.27%**. G1a is post-design-check
exploratory. G1b is **17.67%** [15.10%, 20.14%] on an earlier split; the
two-month delay is **not identified** because the H2 split uses the same rows
and labels under both delays. Both net advantages are concentrated in the
absolute top 1% (107.2% and 127.8% of net); the other 99% are net worse.
Pre-registration: [`specialization/G1_fair_baseline_preregistration.md`](specialization/G1_fair_baseline_preregistration.md).
Reports: [`../reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md),
[`../reports/v3/g1b_delay.md`](../reports/v3/g1b_delay.md), and
[`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md).

**Question.** Re-run the baseline-relative V2 stress tests (H1 capacity and H2
delay) with the fair cost-optimal two-threshold baseline as the comparator, not
the 0.5 cut-off. H3–H6 are diagnostics; H3 can be repeated as a secondary check.

**Why it matters.** This is the missing link between V2 and V2.1. If the
22.29% advantage collapses under capacity or delay, the current claim is a
boundary result, not a robust one. If it survives, the specialization has a
much stronger empirical base.

**Design sketch.**
- Freeze the existing split, cost matrix, and classifier.
- Define a capacity-allocation rule that preserves each rule's structure:
  savings-based for the policy; highest-`p` with approved overflow for the
  threshold baseline.
- Evaluate at K = 1%, 2%, 5%, 10% of the test window.
- Repeat the delay test on a like-for-like split if the data permit; otherwise
  report the existing different-split result as a limitation.
- Pre-register the hypotheses and kill criteria before running.

**Kill criterion.** If the fair-baseline advantage at 2% capacity is below 5%
relative or the 95% CI includes zero, report a boundary condition. Do not
re-tune the policy to recover the result.

**Effort.** Moderate. The policy, baseline, and capacity code exist; the new
work is the joint allocation rule and the re-run.

### G2 — Is the uncertainty honest under temporal dependence? (Priority 1)

**Status:** Executed 2026-12-04: **row adequate for within-month dependence**;
between-month dependence **not identified**. See
[`specialization/G2_temporal_dependence_preregistration.md`](specialization/G2_temporal_dependence_preregistration.md)
and [`../reports/v3/g2_temporal_dependence.md`](../reports/v3/g2_temporal_dependence.md).

**Question.** Does the paired row bootstrap understate the uncertainty of the
advantage?

**Why it matters.** The current CI treats rows as independent. Fraud and drift
are clustered in time. An interval that is too narrow is a reliability defect
even if the point estimate is right.

**Design sketch.** Compare the row bootstrap with a month-block bootstrap, a
cluster bootstrap by month, and (if feasible) a wild bootstrap. Report the
widest defensible interval, not the narrowest.

**Kill criterion.** If the block interval includes zero, the claim is
downgraded. Report the method that was pre-registered, not the one that looks
best.

**Effort.** Low to moderate. The resampling code exists; the design choice is
the block length.

### G3 — Where is the cost-misspecification frontier? (Priority 2)

**Status:** Executed 2026-12-05: **conditional**. The fixed policy beats the
baseline in **100%** of the 125-cell joint grid, but its worst capacity-matched
regret is **22.51%**; the re-optimized rule class wins **100%** of the 27-cell
Part B grid. See
[`specialization/G3_cost_frontier_preregistration.md`](specialization/G3_cost_frontier_preregistration.md)
and [`../reports/v3/g3_cost_frontier.md`](../reports/v3/g3_cost_frontier.md).

**Question.** For which cost vectors does the deployed policy remain the best
action rule?

**Why it matters.** The 2× one-at-a-time sweep tests robustness to one
parameter. Real cost uncertainty is joint. A policy that is optimal only in a
narrow corner of cost space is not reliable for a team that does not know its
costs.

**Design sketch.** Build a joint grid or a cost-uncertainty set over
`false_positive_cost`, `review_cost`, and `residual_fraud_loss`; compute the
regret of the deployed policy relative to the oracle for each cell; report the
region where it wins and the region where a simple rule wins.

**Kill criterion.** If the winning region is smaller than the plausible cost
range, the policy is a conditional recommendation, not a general one.

**Effort.** Moderate. Mostly computation and a regret map.

### G4 — How much does selective labeling bias the estimate? (Priority 2, scoping)

**Status:** Executed 2026-12-05; corrected 2026-12-07. The naive observed-only
estimates are optimistic by **1.96–6.58pp**. IPW and AIPW recover the full-label
truth under **known** propensities, but this is a mathematical identity, not a
real-queue validation; the worst corrected relative bias is **1.15%**. A real
queue is not established. See
[`specialization/G4_selective_labels_preregistration.md`](specialization/G4_selective_labels_preregistration.md),
[`../reports/v3/g4_selective_labels.md`](../reports/v3/g4_selective_labels.md),
and [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md).

**Question.** If labels are observed only for reviewed or investigated cases,
how biased is the measured policy advantage?

**Why it matters.** The current delay simulation observes labels by time, not
by action. Real review queues are selective. This is the largest gap between
the project and a real fraud operation.

**Design sketch.** A simulation study: vary the observation propensity by
action and risk stratum; compare the naive estimate with an inverse-propensity
or doubly robust estimate; report the bias direction and magnitude. Do not
implement a new production policy.

**Kill criterion.** If the best corrected estimator exceeds the 5% materiality
threshold, the current estimate is labeled "not identified under selective
labels" and the project does not claim operational validity.

**Effort.** High. This is a research extension, not a re-run. Keep it scoped.

### G5 — Does the result transfer to a second financial decision? (Priority 3, gated)

**Question.** Does the same audit protocol produce a useful result on a second
dataset or decision (e.g., credit default, loan approval)?

**Why it matters.** External validity. One synthetic benchmark and one cost
matrix cannot establish a general method.

**Gate.** Start only if G1–G4 are complete and the owner has capacity. A
second dataset is a new project, not a quick addition.

**Kill criterion.** If the second case requires a different audit protocol, the
protocol is not yet a method; report that as the finding.

### G6 — What is the construct-validity check for other financial decisions? (Priority 3)

**Question.** Can R1 be operationalized as a reusable checklist for account
opening, credit, AML, and collections?

**Why it matters.** R1 was the project's first failure and the easiest to fix
retrospectively. A reusable construct table would make the audit transferable.

**Design sketch.** A one-page template per domain, with unit, action set,
population, decision time, label time, and cost source. Test it on two public
dataset descriptions.

**Kill criterion.** If the template cannot distinguish a valid from an invalid
framing without domain expertise, it is a prompt, not a method.

**Effort.** Low. A writing artifact, not an experiment.

---

## 8. 90-day plan

| Window | Workstream | Deliverable | Gate |
|---|---|---|---|
| **Dec 4–10** | Charter, G1 pre-registration, public-surface alignment | This charter; G1 pre-registration; README/ARCHIVE labels that distinguish the course record from the specialization track | Owner approval of R1–R7 and G1 |
| **Dec 11-31** | G1: fair-baseline stress test | G1a + G1b reports: both survived, **16.55% / 17.67%**, tail-driven, exploratory | Both kill criteria not triggered; G1 complete |
| **Jan 1-20** | G2: uncertainty under dependence | G2 report: **row adequate within month**; widest block CI [14.13%, 19.03%]; between-month not identified | Row CI stands within month; between-month not identified |
| **Jan 21-31** | G3 and G4 completed | G3: **conditional**, rule class robust; G4: **selection-correctable** under known propensities, naive optimistic 1.96–6.58pp | G3/G4 done |
| **Feb 1–15** | Consolidation | Flagship paper 3.1.0 with PDF; one external reader | The reader can state the thesis, the correction, and the main limitation |
| **Feb 16–28** | Optional G5 | Second-case design or a written decision to defer | Only if G1–G4 are complete |

**Kill criteria for the plan.**
- If G1 produces a boundary condition, do not add G4 or G5; consolidate the
  boundary result first.
- If the public-surface labels are still contradictory on 2026-12-10, stop new
  analysis and fix the labels.
- If the specialization note cannot be read in 10 minutes by 2026-02-15, ship a
  4-page note instead of expanding scope.

> **Status update (2026-12-07).** The plan table above is historical. The
> correction audit supersedes its G1/G3/G4 rows: G1a is post-design-check
> exploratory, G1b is an earlier-split sensitivity, G3's A2 oracle is post-hoc,
> and G4's known-propensity correction is an identity. The boundary condition
> has been triggered, so G5 is **deferred** under the first kill criterion.

---

## 9. What would change the thesis

| Trigger | Consequence |
|---|---|
| Fair-baseline advantage at 2% capacity < 5% or CI includes zero | The thesis becomes "the policy is reliable only without capacity constraints"; the 22.29% claim is narrowed |
| G1a survives but the top 1% drives >90% of the difference | Claim narrowed to a concentrated net-cost reduction; do not call it broad-based |
| The out-of-tail net is negative under the pre-registered absolute definition | Claim is a tail effect, not a broad improvement; report the reversal |
| The original pre-registered comparator gives 0.00% | The final comparator is post-design-check exploratory; report both |
| The H2 rows are identical under one- and two-month delays | The two-month delay is not identified; relabel G1b as a split sensitivity |
| The A2 oracle is committed with the final result | Label A2 post-hoc; report both oracles |
| Known-propensity IPW/AIPW recovery is exact | Label the correction an identity; do not claim real-queue validity |
| Block bootstrap interval includes zero | The 22.29% claim is downgraded to "point estimate only" |
| Cost-frontier winning region is narrow | The policy is a conditional recommendation, not a general one |
| Selective-label bias exceeds 5% | The current estimate is "not identified" under realistic review; the project stops claiming operational validity |
| Second dataset shows no advantage | External validity is a limitation, not a result |
| A new cost matrix or split is proposed | It is a new experiment with its own pre-registration; the old result is not overwritten |

**Review dates:** 2027-01-31 (boundary-result consolidation), 2027-02-28 (G5
decision), 2027-02-15 (paper note).

---

## 10. Boundaries and non-claims

**What this project is.**
- The **flagship project** of the Decision Reliability for Financial Machine
  Learning (Financial ML) specialization.
- A research and measurement study of decision reliability in financial ML.
- A case study on a public, synthetic account-opening fraud benchmark.
- A reusable audit protocol, claim ledger, and reproducibility package.

**What it is not.**
- Not a production fraud system.
- Not a claim about GCash, any Philippine bank, or any proprietary data.
- Not a validated benchmark or a regulatory certification.
- Not evidence that the classifier is superior; the classifier comparison is a
  non-finding.
- Not a causal claim about the effect of a deployed policy.
- Not a claim that 22.29% will replicate on another dataset, cost matrix, or
  time window.
- Not a delay claim; the two-month delay is not identified, and G1b is an
  earlier-split sensitivity.
- Not a reliable claim under the conjunctive R1–R7 rule; R2, R6, and R7 are
  partial.
- Not a confirmatory capacity claim; A1 was adopted after a null design check.
- Not a real-queue selective-label correction; G4's known-propensity recovery is
  an identity.
- Not a between-month dependence claim; G2 identifies only within-month
  dependence from two months.
- Not a probability distribution over costs; the G3 grid is an uncertainty set.
- Not a general cost-robust guarantee; the fixed deployment is cost-sensitive.

**The cost matrix is an assumption.** Every cost number is a modeling choice,
not a measured operational cost. The sensitivity sweep bounds the dependence; it
does not remove it.

**BAF is a public synthetic benchmark.** It is useful for method development
and reproducibility. It is not a production sample.

---

## 11. Relationship to `onboarding-audit`

`onboarding-audit` is a separate applied product. This repository is the
**flagship research project**. The division is deliberate:

| This flagship repository | `onboarding-audit` |
|---|---|
| Definitions, audit protocol, falsification | Run ledger, audit trail, memo generation |
| Case study and claim ledger | Durable application and demo |
| "Is the claim reliable?" | "Can a team run the audit and keep the record?" |
| Research note and reports | Product UI and API |

Shared method, different artifacts. Neither repository should claim the other's
work. Cross-link only after both public surfaces are consistent.

---

## 12. Reading order

For a reviewer with ten minutes:

1. This charter (§0–§5).
2. [`research_ledger.md`](research_ledger.md) — the protocol audit trail.
3. [`specialization/G1_fair_baseline_preregistration.md`](specialization/G1_fair_baseline_preregistration.md) — the frozen G1 design and Amendment A1.
4. [`../reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md) — G1a capacity result.
5. [`../reports/v3/g1b_delay.md`](../reports/v3/g1b_delay.md) — G1b earlier-split sensitivity; delay not identified.
6. [`../ARCHIVE.md`](../ARCHIVE.md) — the construct correction.
7. [`../reports/ablation.md`](../reports/ablation.md) — the fair-baseline correction.
8. [`../reports/v2_falsification.md`](../reports/v2_falsification.md) — the stress-test audit trail.
9. [`evaluation_protocol.md`](evaluation_protocol.md) — the pre-registered protocol.
10. [`../README.md`](../README.md) — the flagship summary and course record.

For a reviewer who wants the code:

1. `src/policy/decide.py` — the argmin rule.
2. `src/evaluation/baselines.py` — the fair baselines.
3. `src/evaluation/backtest.py` — the realized-cost evaluation.
4. `tests/` — the reproducibility and policy tests.

---

## 13. Open decisions for the owner

1. **R1–R7 — adopted 2026-12-04.** The gate names and verdict vocabulary are
   the canonical language for the specialization.
2. **G1–G4 — complete; corrected 2026-12-07.** G1a is post-design-check
   exploratory (16.55% A1; 0.00% original; 11.27% capacity-filling); G1b is an
   earlier-split sensitivity and the delay is not identified; G2 is the one
   clean diagnostic; G3's A2 oracle is post-hoc; G4's known-propensity
   correction is an identity. The 22.29% claim is not reliable under R1–R7. G5
   is deferred until the boundary result is consolidated.
3. **Public naming.** "Decision Reliability for Financial Machine Learning
   (Financial ML)" is the working name; "Financial ML" is the shorthand.
   Alternatives: "Decision Reliability Lab," "Reliable Financial Decisions."
   The name should not imply a product or a certification.
4. **Second dataset.** **Deferred** until the boundary result is consolidated
   (D7). State it as a limitation in the paper; a later G5 is a new,
   pre-registered experiment, not a rescue.
5. **Paper strategy — D2 accepted.** Preserve the submitted course paper. Write
   a new specialization note rather than rewriting history. The note can cite the
   course paper as the V1/V2 record.

---

## Appendix A — One-page audit checklist

Use this before reporting any financial ML decision result.

**Construct**
- [ ] Unit of analysis stated (application, transaction, account, borrower).
- [ ] Action set stated (approve / review / reject; approve / challenge / block).
- [ ] Population and time window stated.
- [ ] Decision time and label time stated.
- [ ] Dataset construct matches the claim.

**Labels**
- [ ] Observed, delayed, censored, and never-observed counts reported.
- [ ] Censored cases are not treated as negatives.
- [ ] Selection mechanism stated; direction of bias stated.
- [ ] Label noise or adjudication process described.

**Time**
- [ ] Chronological split; no shuffling.
- [ ] Preprocessing fit on the training window only.
- [ ] Every feature is available at decision time.
- [ ] Test window used once for the primary claim.

**Probability**
- [ ] Calibration curve and ECE on the decision window.
- [ ] Calibration checked by relevant stratum.
- [ ] Any calibration step fit before the evaluation window.

**Decision**
- [ ] Cost matrix explicit; every entry has a source or an assumption.
- [ ] Argmin rule is the source of truth; thresholds are diagnostic.
- [ ] Review action and capacity represented.
- [ ] Sensitivity sweep over every cost parameter.

**Stress**
- [ ] Hypotheses and kill criteria pre-registered.
- [ ] Delay, capacity, drift, retraining, and subgroup tests reported.
- [ ] Every verdict reported, including non-findings.
- [ ] Stress tests use the fair comparator, not only the naive one.

**Evidence**
- [ ] Strongest fair baseline, tuned only on validation.
- [ ] Interval respects the dependence structure.
- [ ] Claim ledger with measured / pre-registered / post-hoc / non-finding /
      limitation labels.
- [ ] One-command reproduction.
- [ ] Headline matches the fair comparison.

---

## Appendix B — Glossary

| Term | Meaning in this project |
|---|---|
| **Decision policy** | The mapping from a score and contextual inputs to an action. The object of study. |
| **Selective labels** | Labels observed only for a subset chosen by the incumbent policy or the review process. |
| **Censoring** | A label that has not arrived by the evaluation cutoff; not the same as a negative. |
| **Delayed label** | A label that arrives after the decision time; usable only after `label_time`. |
| **Calibration** | The match between predicted probabilities and observed frequencies. |
| **Fair baseline** | The strongest simple rule a competent team could deploy, tuned only on validation. |
| **Realized cost** | The cost actually incurred by the actions on the evaluation window, under the frozen cost matrix. |
| **Regret** | The difference between the deployed policy's cost and the best action's cost for the same case. |
| **Claim ledger** | A table that labels every claim by evidence status and states what would change it. |
| **Decision reliability** | The property that a decision claim survives the R1–R7 audit. |

---

## Change control

This charter is versioned. A change to the definition, the gates, or the
priority order requires a new entry here and a date. Results do not change the
charter retroactively; they change the claim ledger and, if necessary, the next
version of the charter.

| Version | Date | Change | Reason |
|---|---|---|---|
| 0.1 | 2026-12-04 | Initial draft | Reposition the repo as the research layer of the specialization |
| 0.2 | 2026-12-04 | R1–R7 adopted; G1 pre-registered; status updated | Owner approval of the recommended path |
| 0.3 | 2026-12-04 | Flagship project positioning; title and status updated | Owner designated this repository as the specialization flagship |
| 0.4 | 2026-12-04 | G1a result added; claim ledger updated; tail-driven caveat; A1 amendment | G1a executed: survived 16.55% at 2% capacity, tail-driven |
| 0.5 | 2026-12-04 | G1b result added; exploratory labels; research ledger and protocol reference | G1 complete; both G1 results survived and are tail-driven |
| 0.6 | 2026-12-04 | G2 result added; within-month vs between-month caveat | G2 complete: row adequate within month |
| 0.7 | 2026-12-05 | G3 result added; conditional cost-sensitivity caveat; A2 oracle amendment | G3 complete: 100% win rate, 22.51% worst capacity-matched regret |
| 0.8 | 2026-12-05 | G4 result added; selective-label caveat; PDF paper | G4 complete: naive optimistic 1.96–6.58pp; selection-correctable under known propensities |
| 1.0 | 2026-12-07 | Correction audit: absolute-tail reversal; A1 post-design-check; G1b delay not identified; A2 post-hoc; G4 identity; verdict not reliable under R1–R7 | Independent red-team review verified against artifacts |
