# Research Ledger

> **Protocol:** `research-protocol`. One row per study or experiment.  
> **Rule:** no claim without a design, a baseline, a split, and a stated limit.  
> **Labels:** **Observed** (ran/read), **Derived** (follows from stated
> assumptions), **Inferred** (best explanation, not identified), **Assumed**
> (convention or unverified input).

This ledger is the project's audit trail. Reports contain the full tables;
this file records what each study was designed to identify, what it found, and
what decision it supports.

> **Correction (2026-12-07).** An independent red-team audit found material
> interpretation defects in G1a, G1b, G3, and G4. The correction is recorded in
> [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md) and
> [`red_team_audit.md`](red_team_audit.md). The frozen arithmetic is unchanged;
> the **interpretation** is corrected. The 22.29% claim is **not reliable under
> the conjunctive R1–R7 rule**. The summary rows below reflect the correction.

---

## 1. Ledger summary

| ID | Question | Design / split | Baseline | Primary result | Decision | Status | Main limit |
|---|---|---|---|---|---|---|---|
| V2 H1 | Does the policy advantage survive 2% review capacity? | Frozen V1 test; capacity cap; no retrain | LGBM + 0.5 | 44.25% at K = 4,550 | Superseded | **Superseded comparator** | Compared to a naive rule, not the fair baseline |
| V2 H2 | Does it survive 2-month delay? | Separate 2-month split; retrained LR | LGBM + 0.5 | 58.08% [56.35%, 59.72%] | Superseded | **Superseded comparator** | Different split; naive comparator |
| V2 H3 | Does LR stay selected under rolling retraining? | Two rolling steps | LGBM | LR selected both; gap 4.25% / 4.17% | Non-finding | **Fragile** | Gap near the 5% flip threshold |
| V2 H4 | Is feature drift measurable? | Month-pair PSI | None | Max PSI 3.94; 9/28 features | Diagnostic | **Survived** | Drift concentrated in low-importance features |
| V2 H5 | Is block-rate disparity >5pp? | Protected-group strata | None | Max 2.26pp | Non-finding | **Killed** | Block rate only; review-rate disparity larger |
| V2 H6 | Is direct cost materially confounded? | Action-stratum calibration | None | Block-stratum ECE 0.0600; bias ~2.1% | Bounded | **Killed** | Bias below 5% materiality |
| V2.1 | Does the policy beat the best simple rule? | Frozen V1 test; validation-tuned fair baselines | Fair two-threshold | 22.29% [19.71%, 24.95%] net mean; absolute top 1% = 103% of net | Net mean only; **not reliable under R1–R7** | **Post-hoc; tail effect** | Fair baseline added after V1; rest of population net worse by 0.000064/row |
| G1a | Does the fair-baseline advantage survive 2% capacity? | Frozen V1 test; A1 comparator adopted after a null design check; capacity-aware baseline | Capacity-aware two-threshold | **16.55% [14.09%, 19.10%]** under A1; **0.00%** original comparator; **11.27%** capacity-filling diagnostic | **ADOPT within regime, exploratory** | **Post-design-check exploratory** | Used test window; comparator amended after null; absolute top 1% = 107% of net; rest net worse by 0.000141/row |
| G1a-null | Is the G1a advantage a label-alignment artifact? | 500 within-month label permutations; fixed actions | G1a comparator A | 16.55% vs null mean 4.35%, max 6.84%; p = 0.002 | Not a label artifact | **Post-hoc diagnostic** | Not selective labels; G1b not tested |
| G1b | Does it survive an earlier split? | H2 split; capacity-aware baseline | Capacity-aware two-threshold | **17.67% [15.10%, 20.14%]** | **ADOPT as split sensitivity** | **Earlier-split sensitivity; delay not identified** | Same rows/labels under 1- and 2-month delays; absolute top 1% = 128% of net |
| G2 | Does the G1a interval understate temporal dependence? | Within-month block bootstrap; permutation null | G1a comparator A | Row CI stands within month; widest block CI [14.13%, 19.03%]; p_min 0.19 | **Row adequate (within month)** | **Exploratory** | Between-month dependence not identified; two months |
| G3 | Does the policy survive joint cost misspecification? | 5x5x5 fixed-rule grid; 3x3x3 re-optimized; capacity-matched oracle post-hoc | G1a comparator A | 100% win rate; worst capacity-matched regret 22.51%; unconstrained-oracle worst 110.56% | **Conditional; rule class robust** | **Exploratory; A2 post-hoc** | Fixed actions; grid not a distribution; Part B policy is the oracle |
| G4 | How biased is the advantage if labels are selectively observed? | 4 pre-registered observation scenarios; 100 replicates; known propensities; naive vs IPW/AIPW | Full-label truth 16.55% | Naive optimistic 1.96–6.58pp; worst corrected relative bias 1.15% | **Known-propensity identity; naive bias quantified** | **Exploratory simulation** | Simulated queue; one incumbent; no unobserved confounding; known-propensity recovery is an identity |
| RT-1 | Does an independent red team overturn the headline? | Adversarial review of reports, code, and paper; findings verified against artifacts | Not applicable (meta-audit) | Tail reversal, post-null A1, non-identified delay, post-hoc A2, G4 identity | **Not reliable under R1–R7** | **Correction audit** | Single dataset; external validity deferred |

---

## 2. G1a — Capacity fair-baseline stress test

**Question.** Does the V2.1 fair-baseline advantage survive a realistic 2%
review capacity when the comparator is also re-tuned under that capacity?

**Estimand.** The relative reduction in realized cost per application of the
deployed argmin policy versus the capacity-aware two-threshold baseline, on the
frozen V1 test window at `K = 2%`.

**Decision.** Whether the 22.29% fair-baseline claim can be extended from the
unconstrained setting to a capacity-constrained operating point.

**Smallest effect that changes the decision.** 5% relative advantage with a 95%
CI excluding zero; below that, the claim is narrowed to a boundary condition.

**Competing hypothesis.** The 22.29% fair-baseline advantage is an artifact of
unconstrained review; at 2% capacity the capacity-aware baseline erases it
(<5% or CI includes zero).

**Cost of errors (Assumed).** False positive 0.1; missed fraud =
`amount × 0.0019187869`; review 0.02 + 0.3 × p residual. The cost matrix is an
assumption, not a measured operational cost.

**Identification.** Not a causal estimand. Identification is by a frozen
temporal split and no test-window tuning. The final A1 comparator was adopted
after the original pre-registered comparator gave a null design check; the
result is post-design-check exploratory, not confirmatory. It is not
randomization.

**Design.**
- Frozen V1 test window: 227,491 applications, months 5–6.
- Frozen LR classifier; no retraining; no test-score recomputation.
- Capacity `K = ceil(0.02 × 227,491) = 4,550`.
- Policy: argmin expected cost; capacity by savings ranking.
- Comparator A: two-threshold baseline tuned on validation under the same 2%
  capacity; highest-`p` review slots; overflow approved.
- Comparator B: frozen V2.1 fair thresholds with the same capacity rule.
- Comparator C: LGBM + 0.5, continuity only.

**Identification and validity.**
- *Construct:* account-opening applications, not transactions. R1 corrected.
- *Internal:* frozen split and scores; no test-window tuning; A1 comparator
  post-design-check, so exploratory.
- *External:* one synthetic benchmark, one cost matrix; not production.
- *Statistical conclusion:* paired bootstrap over rows and month-stratified;
  the row interval may understate temporal dependence.

**Data version.** BAF `Base.csv`; `data/processed/scored_test.parquet`;
`data/processed/val.parquet`; costs `configs/costs.yaml`.

**Baseline.** Capacity-aware fair two-threshold. The naive 0.5 comparator is
reproduced only to validate the code, not to support the claim.

**Metrics.** Realized cost per application; relative advantage; 95% paired
bootstrap CI; month-stratified CI; top-1% concentration. Counter-metrics:
action distribution, review utilization, net/positive/negative cost difference.

**Tests.** Pre-run checks exact (V1 0.007491; V2.1 0.009640 / 22.29%; H1
44.25%); 200-point grid sensitivity; unit tests; brute-force tuner cross-check.
**Not tested in G1a:** target-shuffle null, adversarial validation,
selective-label bias, second dataset.

**Reproduction.** `python -m src.v3.g1_capacity --run`; seed 42; Python 3.11;
`g1a_capacity.json` records the code commit and pre-registration commit.

**Result.** **Observed:** policy 0.009923; comparator A 0.011891; advantage
**16.55%** [14.09%, 19.10%]; month-stratified CI [14.12%, 18.95%].
**Derived:** 200-point sensitivity 16.65% [14.18%, 19.22%]; the signed top 1%
accounts for 99.0% of the positive difference; the pre-registered absolute top
1% is 24.1% fraud, higher-amount, and accounts for 107.2% of the net
difference; the other 99% are net worse by 0.000141/application. **Inferred:**
the advantage is a tail effect, not broad-based; the claim is not reliable under
R1–R7.

**Post-hoc label-permutation null.** 500 within-month label shuffles with fixed
policy and baseline actions: observed 16.55%; null mean **4.35%**, 95%
[3.32%, 5.50%], maximum 6.84%; observed above all permutations (p = 0.002).
The null is not centered at zero, so the signal is the excess over the null
(~12.2pp). This is a label-alignment diagnostic, not a selective-label
correction; G1b is not tested.

**Decision.** **ADOPT as a post-design-check exploratory capacity sensitivity**,
because A1 was adopted after a null design check and the V1 test window was
already used. Do not claim independent confirmation,
production readiness, or broad-based improvement.

**Limits.** Used test window; single synthetic dataset; one cost matrix;
threshold-tuning uncertainty is not in the bootstrap; temporal dependence is
only partially checked; comparator A was amended by A1 after a design check
that produced a degenerate baseline.

**Report.** [`../reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md)

---

## 3. G1b - Earlier-split fair-baseline sensitivity (historical label: 2-month delay)

**Question.** Does the fair-baseline advantage survive an earlier H2 split
when the comparator is capacity-aware?

**Estimand.** The relative reduction in realized cost per application of the
deployed argmin policy versus the capacity-aware two-threshold baseline, on the
H2 test window at `K = 2%`.

**Decision.** Whether the capacity-constrained result is specific to the V1
split or persists on an earlier split. The two-month delay is not identified.

**Smallest effect that changes the decision.** 5% relative advantage with a 95%
CI excluding zero.

**Competing hypothesis.** The capacity-constrained advantage is specific to
the V1 split; on the earlier H2 split it falls below 5%.

**Cost of errors (Assumed).** Same frozen cost matrix as G1a: false positive
0.1; missed fraud = `amount × 0.0019187869`; review 0.02 + 0.3 × p residual.
The matrix is an assumption.

**Identification.** Not a causal estimand. Identification is by the H2
temporal split and the A1 capacity-aware comparator; it is not randomization,
and the split/classifier differ from V1. The two-month delay is not identified.

**Design.**
- H2 split: train 0–1, validation 2–3, test 4–5; censored 6–7.
- H2-selected LR config `C=10.0`, `max_iter=1000`; reused, not re-opened.
- Capacity `K = ceil(0.02 × 247,014) = 4,941`.
- Comparator A: two-threshold baseline tuned on validation under
  `K_val = ceil(0.02 × 287,915) = 5,759`; highest-`p` review; overflow approved.
- Comparator B: H2 unconstrained fair two-threshold baseline, capacity-capped.

**Identification and validity.**
- *Construct:* same account-opening unit. The H2 split uses months 0?5,
  which are observed under both one- and two-month delays; the censored
  months 6?7 are never used, so the delay is not identified.
- *Internal:* H2 reproduction exact across 19 checks; no test-window tuning.
- *External:* different split and retrained classifier; this is a
  re-development check, not a like-for-like delay comparison.
- *Statistical conclusion:* paired row bootstrap and month-stratified
  diagnostic; dependence remains a caveat.

**Data version.** BAF `Base.csv`; `data/interim/transactions.parquet`; H2
reference `reports/v2/intermediate/h2_delay_2m.json`.

**Baseline.** Capacity-aware fair two-threshold. The H2 unconstrained fair
baseline is supporting only.

**Metrics.** Realized cost per application; relative advantage; 95% paired
bootstrap CI; month-stratified CI; top-1% concentration. Counter-metrics:
action distribution, review utilization, net/positive/negative cost difference.

**Tests.** H2 reproduction exact: policy 0.007289, strongest baseline 0.017386,
advantage 58.08%, ECE 0.003476, split counts all match. Unit tests and the G1a
brute-force tuner cross-check apply to the shared capacity code.
**Not tested in G1b:** target-shuffle null, adversarial validation,
selective-label bias, second dataset, a like-for-like delay split.

**Reproduction.** `python -m src.v3.g1b_delay --run`; seed 42; Python 3.11;
`g1b_delay.json` records the code commit.

**Result.** **Observed:** policy 0.009367; comparator A 0.011377; advantage
**17.67%** [15.10%, 20.14%]; month-stratified CI [15.09%, 20.18%].
**Derived:** the signed top 1% accounts for 97.2% of the positive difference;
the pre-registered absolute top 1% is 25.6% fraud, higher-amount, and accounts
for 127.8% of the net difference; the other 99% are net worse by
0.000559/application. **Inferred:** the capacity result is not specific to the
V1 split under this earlier-split check; it is not a delay result.

**Decision.** **ADOPT as an earlier-split sensitivity**, labeled exploratory
because the H2 test window was already used and the split/classifier differ.
Do not claim a delay comparison or independent confirmation.

**Limits.** Different split; retrained classifier; used test window; single
synthetic dataset and cost matrix; tuning uncertainty; temporal dependence.

**Report.** [`../reports/v3/g1b_delay.md`](../reports/v3/g1b_delay.md)

---

## 3b. G2 — Temporal dependence audit

**Question.** Does the G1a paired row-bootstrap interval understate uncertainty
because the per-row cost differences are dependent within a month?

**Estimand.** The relative advantage at `K = 2%` with a dependence-aware
interval, on the frozen G1a test window.

**Decision.** Whether the G1a interval [14.09%, 19.10%] stands, widens, or is
not identified.

**Smallest effect that changes the decision.** A block interval that includes
zero, or a lower-bound range >5pp across the pre-registered grid.

**Competing hypotheses.**
- **H0:** within-month rows are approximately independent; the row CI is
  adequate.
- **H1:** positive within-month autocorrelation inflates the variance; the row
  CI is too narrow.
- **Not testable:** between-month dependence with only two time blocks.

**Design.** Circular moving block bootstrap within each month, 2,000
iterations, seed 42, block lengths `L ∈ {250, 500, 1,000, 2,275, 5,000}`.
Permutation null: 1,000 within-month permutations of the cost difference,
comparing block-level variance. Month-cluster diagnostic with two clusters.
The widest block interval is a robustness bound, not a nominal 95% CI.

**Identification.** Not causal. The dependence structure is weakly identified
from two months and row-order blocks; the result is a sensitivity audit.

**Data version.** G1a per-row costs recomputed from `scored_test.parquet` and
`g1a_capacity.json`; no new model or split.

**Baseline.** G1a comparator A.

**Metrics.** Relative advantage; row CI; block CI per `L`; interval width;
design effect; permutation p-value; autocorrelation; month-level advantage.

**Tests.** G1a point estimate and row CI reproduce exactly; 7 unit tests;
permutation null. **Not tested:** between-month dependence, day-level blocks,
G1b temporal dependence.

**Result.** **Observed:** row CI [14.09%, 19.10%]; widest block CI
[14.13%, 19.03%] at `L = 5,000`; design effect 0.91–1.01; minimum permutation
p = 0.1908; autocorrelation near zero at lags 1–1,000; month advantages 17.31%
(month 5) and 15.83% (month 6). **Inferred:** no evidence of material
within-month dependence; the row CI stands for within-month uncertainty.

**Decision.** **Row adequate for within-month dependence.** Between-month
dependence is **not identified**; the month-cluster range is diagnostic only.

**Limits.** Two months; no day-level timestamps; block length is a grid, not
an estimate; stationarity assumption; G1b not tested; used test window.

**Report.** [`../reports/v3/g2_temporal_dependence.md`](../reports/v3/g2_temporal_dependence.md)

---

## 3c. G3 — Cost-misspecification frontier

**Question.** Does the policy remain the best action rule across a plausible
joint cost range, or is it a conditional recommendation tied to the assumed
matrix?

**Estimand.** The fraction of a pre-registered joint cost grid where the fixed
deployed policy has lower realized cost than the fixed fair baseline, and its
regret versus a **capacity-matched** oracle under each cost vector.

**Decision.** Whether the policy is a general recommendation or a
cost-sensitive conditional one.

**Smallest effect that changes the decision.** Win rate below 50%, or worst
capacity-matched relative regret above 5%.

**Competing hypotheses.**
- **H0:** the policy beats the fixed baseline in at least 80% of the grid and
  its worst capacity-matched regret is at most 5%; it is broadly robust.
- **H1:** the policy wins a narrow corner, or its fixed actions are far from the
  capacity-matched oracle in material cost regions.

**Design.**
- Part A (primary): 5×5×5 = 125 fixed-rule cells; policy and baseline actions
  frozen at the assumed costs; rescored under each cell's costs; oracle is the
  argmin under the cell's costs with the same `K = 4,550` savings rule.
- Part B (secondary): 3×3×3 = 27 re-optimized cells; policy argmin under the
  cell's costs; baseline re-tuned on validation under the cell's costs.
- Cost ranges: FP 0.05–0.20; review 0.01–0.04; residual 0.15–0.60.

**Identification.** Not causal. A cost-sensitivity analysis over an uncertainty
set; the grid is not a probability distribution.

**Data version.** Frozen G1a test window; validation months 3–4; G1a
thresholds; no new model or split.

**Baseline.** Capacity-aware two-threshold rule, frozen in Part A and
re-tuned in Part B.

**Metrics.** Win rate; mean/median/worst relative regret; absolute regret;
marginal win rates; per-cell costs.

**Tests.** Center reproduction exact (16.55%); Part B sanity checks all pass
(review falls with review cost, blocking falls with FP cost, review falls with
residual fraud loss). **Not tested:** selective-label bias, a finer cost grid,
a probability distribution over costs.

**Result.** **Observed:** Part A win rate **100%** (125/125); mean relative
regret 5.96%; worst 22.51% at FP 0.05, review 0.01, residual 0.60; mean
absolute regret 0.000518; worst 0.001742. Part B win rate **100%** (27/27);
the re-optimized policy is the capacity-matched oracle, so its regret is 0.
**Derived:** the fixed policy beats the baseline everywhere but is not near
the capacity-matched oracle in every cost region. **Inferred:** the rule class
is robust; the frozen deployment is cost-sensitive.

**Decision.** **Conditional.** The policy beats the fixed baseline broadly, but
the worst capacity-matched regret exceeds 5%. The re-optimized rule class wins
all Part B cells; the cost sensitivity is in the frozen actions, not the rule
class.

**Amendment A2.** The first design check used an unconstrained oracle; its
worst relative regret (110.56%) was dominated by the 2% capacity gap (center
policy 0.009923 vs unconstrained oracle 0.007491). A2 replaced it with a
capacity-matched oracle before the final run. The design-check artifact is
preserved and is not a result.

**Limits.** Fixed actions in Part A; grid not a distribution; capacity-matched
oracle; single dataset; used test window; baseline family; post-hoc A2
amendment.

**Report.** [`../reports/v3/g3_cost_frontier.md`](../reports/v3/g3_cost_frontier.md)

---

## 3d. G4 — Selective-label bias scoping

**Question.** If labels are observed only for cases the incumbent policy
investigated, how biased is the measured candidate-versus-baseline advantage,
and can inverse-propensity weighting or AIPW recover the full-label truth?

**Estimand.** The relative cost advantage of the G1a candidate over the
capacity-aware fair baseline, estimated from a selectively observed label set,
compared with the full-label truth (16.55%) on the frozen G1a test window.

**Decision.** Whether the G1a estimate is operational under selective
observation or must be reported as a full-label benchmark estimate.

**Smallest effect that changes the decision.** Absolute relative bias above 5%
in the **best corrected** estimator.

**Competing hypotheses.**
- **H0:** observation is ignorable; the naive observed-only estimate is
  approximately unbiased.
- **H1:** observation depends on incumbent action and risk; the naive estimate
  is biased, and IPW/AIPW reduce but may not eliminate the bias.

**Design.**
- Four pre-registered scenarios: action-mixed, risk-mixed, review-heavy,
  compound. Known Bernoulli propensities in `[0.01, 0.95]`.
- Incumbent: unconstrained V1 argmin policy; candidate: G1a policy at
  `K = 4,550`; baseline: capacity-aware two-threshold rule.
- 100 replicates per scenario; seed 42; outcome model
  `P(fraud | p_fraud, log1p(amount))` fitted on observed rows only.

**Identification.** Simulation with known propensities. Not a causal estimate
of a real review queue; no unobserved confounding.

**Data version.** Frozen G1a test window; validation months 3–4; G1a
thresholds; no retraining or cost change.

**Baseline.** Full-label truth, and the naive observed-only estimate as the
uncorrected comparator.

**Metrics.** Mean estimate, bias, relative bias, RMSE, observed share.

**Tests.** Pre-run checks all pass: policy cost 0.009923; baseline cost
0.011891; truth 16.55%; null observation returns the truth. **Not tested:** a
real queue, estimated propensities, unmeasured confounding.

**Result.** **Observed:** naive estimates are **18.51–23.13%**, optimistic by
**1.96–6.58pp** (relative 12–40%). IPW is **16.58–16.71%**; AIPW is
**16.55–16.74%**. Maximum best-corrected relative bias is **0.98%**; the worst
corrected relative bias is **1.15%**; the naive bias in the review-heavy
scenario falls by **97.4%**. **Derived:** with known propensities and positivity,
IPW is design-unbiased and AIPW is consistent, so recovery is an **identity**,
not an empirical correction. **Inferred:** ignoring selective observation
overstates the advantage; a real queue needs estimated propensities, overlap
diagnostics, and misspecification analysis.

**Decision.** **Known-propensity identity**, not operational validity. G1a
remains a full-label benchmark estimate until a real observation mechanism is
measured.

**Amendment.** A1 (before execution): the verdict uses the best corrected
estimator, not the naive estimate, because the naive estimate is the bias being
corrected.

**Limits.** Simulation, not a real review queue; one incumbent; simple outcome
model; no unobserved confounding; one used test window; no production claim.

**Report.** [`../reports/v3/g4_selective_labels.md`](../reports/v3/g4_selective_labels.md)

---

## 3e. RT-1 — Independent correction audit

**Question.** Does the project's own headline survive an adversarial review of
its tail definition, comparator history, delay identification, cost oracle, and
selective-label claim?

**Estimand.** Not a new effect. The audit re-derives the interpretation of the
frozen G1a, G1b, G3, G4, and V2.1 results from their artifacts.

**Decision.** Whether the 22.29% claim is reliable under the conjunctive R1–R7
rule, or must be reported as a documented boundary result.

**Competing hypotheses.**
- **H0:** the original interpretation is correct; the tail is 99.0% of the
  positive difference, G1b is a 2-month delay test, and G1a is confirmatory.
- **H1:** the signed-tail denominator, the post-null A1 amendment, and the
  shared H2 row set change the interpretation. The claim is not reliable.

**Design.** Independent red-team review of the reports, code, JSON artifacts,
and paper; every finding verified against the repository before acceptance.
The audit is not a new experiment and does not change the frozen arithmetic.

**Result.** **Observed:** under the pre-registered absolute top-1% definition,
the top 1% accounts for **103%** (unconstrained), **107%** (G1a), and **128%**
(G1b) of the net difference; the other 99% are net worse by 0.000064,
0.000141, and 0.000559 per application. The signed top-1% figures are 99.0% of
the positive difference (G1a) and 97.2% (G1b), but they describe a different,
lower-fraud, lower-amount tail. The original pre-registered G1a comparator gave
**0.00%** at 1%, 2%, and 5% and a `killed` verdict; A1 was adopted after that
null. G1b uses identical rows and labels under one- and two-month delays.
**Derived:** the 22.29% claim fails R2, R6, and R7 under the conjunctive rule.
**Inferred:** the strongest defensible statement is a concentrated net-cost
tail effect on a frozen benchmark, not a broad, confirmatory, or delay-robust
result.

**Decision.** **Not reliable under R1–R7.** Report the boundary result. Do not
add G5 until the boundary result is consolidated. The original arithmetic is
preserved; the interpretation is corrected.

**Limits.** The audit is a single independent review, not a formal replication.
It does not estimate an ex-ante targeting rule for the tail. It does not test a
real review queue or a second dataset. The exact top-1% share is sensitive to
tie-handling at the 1% boundary; the qualitative reversal is not.

**Report.** [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md);
disposition: [`red_team_audit.md`](red_team_audit.md).

---

## 4. V2 and V2.1 — what the earlier studies support

- **V2 H1/H2** are about the policy versus **LGBM + 0.5**, not the fair
  baseline. Their verdicts are retained as operational stress evidence, but
  they do not support the fair-comparison claim. **Observed.**
- **V2 H3** is a non-finding by the pre-registered noise band; the gap is close
  to the 5% flip threshold. **Observed; fragile.**
- **V2 H4** reports drift concentrated in low-importance features; it does not
  show a decision-changing drift. **Observed; diagnostic.**
- **V2 H5** is a non-finding on block rate only; review-rate disparity is larger
  and is not the pre-registered metric. **Observed; limitation.**
- **V2 H6** is a non-finding because the bounded bias is below the 5%
  materiality threshold. **Observed; bounded.**
- **V2.1** is the fair-baseline correction. It is **post-hoc** relative to V1
  and reuses the V1 test window. **Observed; post-hoc.**

---

## 5. Reporting labels for the G1 results

| Claim | Label | Basis |
|---|---|---|
| Policy cost 0.009923 at K = 2% (G1a) | **Observed** | `g1a_capacity.json` |
| 16.55% relative advantage (G1a) | **Derived** | `(C_A − C_policy) / C_A` |
| 200-point sensitivity 16.65% (G1a) | **Observed** | `g1a_grid_sensitivity.json` |
| Signed top 1% = 99.0% of positive difference (G1a) | **Observed; not the pre-registered definition** | `g1a_capacity.json` |
| Absolute top 1% = 107.2% of net; 24.1% fraud; rest net worse by 0.000141/row (G1a) | **Observed** | `correction_audit.json` |
| The advantage is a tail effect (G1a) | **Inferred** | Concentration and composition; not a causal decomposition |
| Policy cost 0.009367 at K = 2% (G1b) | **Observed** | `g1b_delay.json` |
| 17.67% relative advantage on the earlier H2 split (G1b) | **Derived** | `(C_A − C_policy) / C_A` |
| Absolute top 1% = 127.8% of net; 25.6% fraud; rest net worse by 0.000559/row (G1b) | **Observed** | `correction_audit.json` |
| Two-month delay is identified | **Not identified** | H2 rows/labels identical under one- and two-month delays |
| G2 widest block CI [14.13%, 19.03%] | **Observed** | `g2_temporal.json` |
| G2 minimum permutation p = 0.1908 | **Observed** | `g2_temporal.json` |
| No material within-month dependence | **Inferred** | Permutation null, block widths, autocorrelation |
| Between-month dependence | **Not identified** | Two months; month-cluster diagnostic only |
| G3 Part A win rate 100% | **Observed** | `g3_cost_frontier.json` |
| G3 worst capacity-matched regret 22.51% | **Observed** | `g3_cost_frontier.json` |
| G3 verdict conditional | **Derived** | Pre-registered win-rate/regret rule |
| The fixed deployment is cost-sensitive | **Inferred** | 100% win rate but 22.51% worst regret; Part B rule class wins 100% |
| The cost grid is a probability distribution | **Not claimed** | Uncertainty set only |
| The cost matrix reflects production costs | **Assumed** | `configs/costs.yaml`; 2× sweep only |
| G4 naive estimates 18.51–23.13% | **Observed** | `g4_selective_labels.json` |
| G4 worst corrected relative bias 1.15% | **Observed** | `g4_selective_labels.json` |
| Known-propensity IPW/AIPW recovery is an identity | **Derived** | Design-unbiased IPW; consistent AIPW under known propensities |
| A real review queue has correctable selection | **Not claimed** | Simulated propensities; no real logs |
| G3 A2 oracle is pre-registered | **Not claimed** | A2 committed with the final result; post-hoc |
| G4 outcome model is correctly specified | **Assumed** | Logistic model on observed rows |
| Unconstrained absolute top 1% = 103% of net | **Observed** | `correction_audit.json` |
| G1a absolute top 1% = 107% of net | **Observed** | `correction_audit.json` |
| G1b absolute top 1% = 128% of net | **Observed** | `correction_audit.json` |
| Rest-of-population net is negative | **Observed** | `correction_audit.json`; out-of-tail per-row values |
| Original G1a comparator gave 0.00% at 1–5% | **Observed** | `discarded_g1a_capacity_design_check_1.json` |
| G1a is confirmatory | **Not claimed** | A1 adopted after the null design check |
| Two-month delay is identified | **Not claimed** | Identical rows/labels under 1- and 2-month delays |
| G4 selection-correctable in a real queue | **Not claimed** | Known-propensity identity; no real queue |
| 22.29% claim is reliable under R1–R7 | **Rejected** | R2, R6, R7 partial; correction audit |

---

## 6. Protocol compliance - G1 and G2

| Protocol requirement | G1a | G1b |
|---|---|---|
| Decision and estimand stated | Yes | Yes |
| Competing hypothesis stated | Yes | Yes |
| Data provenance and split | Frozen V1 test | H2 split; reproduction exact |
| Leakage / construct audit | R1 corrected; temporal split | H2 split; temporal |
| Pre-registration before execution | G1a: A1 adopted **after** a null design check; final result post-design-check exploratory | G1b: earlier-split sensitivity; delay not identified |
| Baseline | Capacity-aware two-threshold; a validation-tuned capacity-filling baseline was not run | Capacity-aware two-threshold |
| Primary metric and counter-metrics | Cost, CI, concentration, actions | Cost, CI, concentration, actions |
| Interval reported | Row and month-stratified | Row and month-stratified |
| Negative / non-findings reported | Yes | Yes |
| Reproducibility record | Code commit, seed, command | Code commit, seed, command |
| Test-set reuse labeled | **Exploratory** | **Exploratory** |
| Null / adversarial falsification | G1a label-permutation null (post-hoc); adversarial not run | Not run |
| Selective-label bias | **Not modeled** in G1a/G1b; scoped by G4 | **Not modeled** in G1b; scoped by G4 |
| External validity | **Not tested** | **Not tested** |

The missing rows are limitations, not claims. G2 addresses **within-month**
dependence; between-month dependence is not identified from two clusters. A
target-shuffle null and a **real-queue** selective-label study remain
candidates; G4 is a known-propensity scoping simulation, not a real queue.

**G2 compliance.**

| Requirement | Status |
|---|---|
| Decision and estimand | Yes |
| Competing hypotheses | H0/H1; between-month not testable |
| Pre-registration before execution | Yes (`acaa140`) |
| Dependence estimator | Circular block bootstrap, fixed grid |
| Falsification | Within-month permutation null |
| Not-identified result allowed | Yes; between-month |
| Test-set reuse labeled | **Exploratory** |
| External validity | **Not tested** |

**G3 compliance.**

| Requirement | Status |
|---|---|
| Decision and estimand | Yes |
| Competing hypotheses | H0/H1 |
| Pre-registration before execution | Yes (`8b3e53e`) |
| Primary grid | 125 fixed-rule cells |
| Secondary grid | 27 re-optimized cells |
| Oracle | Capacity-matched (A2) |
| Center reproduction | 16.55% exact |
| Sanity checks | All pass |
| Post-hoc amendment disclosed | A2, preserved design check |
| Test-set reuse labeled | **Exploratory** |
| External validity | **Not tested** |

**G4 compliance.**

| Requirement | Status |
|---|---|
| Decision and estimand | Yes |
| Competing hypotheses | H0/H1 |
| Pre-registration before execution | Yes (`95a1ea6`, amendment `ca11bdc`) |
| Observation mechanisms | 4 pre-registered scenarios |
| Estimators | Naive, IPW, AIPW |
| Full-label truth reproduced | 16.55% exact |
| Pre-run checks | All pass |
| Verdict rule | Best corrected estimator; 5% threshold |
| Post-hoc amendment disclosed | A1, recorded before execution |
| Test-set reuse labeled | **Exploratory** |
| Real-queue validity | **Not established** |

---

## 7. What would change the decisions

| Trigger | Consequence |
|---|---|
| A fresh, unused test window shows <5% or CI includes zero | The G1a/G1b claims are rejected outside the tested regime |
| A real selective-label study shows corrected bias >5% | The current estimate is not identified under realistic review |
| G4 with estimated propensities fails overlap or shows >5% corrected bias | The simulation result does not transfer; the benchmark caveat stands |
| A different cost matrix reverses the ranking | The policy is a conditional recommendation |
| A block bootstrap interval includes zero | The claim is downgraded to a point estimate |
| A second dataset shows no advantage | External validity is a limitation, not a result |
| The tail concentration exceeds 99% and the top rows are not fraud-related | The claim is narrowed further to a cost-reallocation artifact |

---

## 8. Standing protocol rules

1. Pre-register the hypothesis, endpoint, baseline, and kill criterion before
   running the confirmatory test.
2. No test-set reuse without labeling the result **exploratory**.
3. No causal claim without an identification strategy.
4. No claim without a validity argument: construct, internal, external, and
   statistical conclusion.
5. No result without a baseline, an interval where uncertainty matters, and a
   stated limitation.
6. Report negative and non-findings; do not hide failed tests.
7. Record code commit, data version, seeds, commands, and artifact paths.
8. Label every material claim Observed, Derived, Inferred, or Assumed.
9. State what would change the decision.
10. Stop when the estimand is not identified or the holdout is exhausted.
