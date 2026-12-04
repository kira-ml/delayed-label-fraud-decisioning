# Research Ledger

> **Protocol:** `research-protocol`. One row per study or experiment.  
> **Rule:** no claim without a design, a baseline, a split, and a stated limit.  
> **Labels:** **Observed** (ran/read), **Derived** (follows from stated
> assumptions), **Inferred** (best explanation, not identified), **Assumed**
> (convention or unverified input).

This ledger is the project's audit trail. Reports contain the full tables;
this file records what each study was designed to identify, what it found, and
what decision it supports.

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
| V2.1 | Does the policy beat the best simple rule? | Frozen V1 test; validation-tuned fair baselines | Fair two-threshold | 22.29% [19.71%, 24.95%] | ADOPT (measured) | **Post-hoc** | Fair baseline added after V1; reused test window |
| G1a | Does the fair-baseline advantage survive 2% capacity? | Frozen V1 test; pre-registered; capacity-aware baseline | Capacity-aware two-threshold | **16.55% [14.09%, 19.10%]** | **ADOPT within regime** | **Exploratory re-analysis** | Used test window; tail-driven; single dataset |
| G1b | Does it survive 2-month delay? | H2 split; pre-registered; capacity-aware baseline | Capacity-aware two-threshold | **17.67% [15.10%, 20.14%]** | **ADOPT secondary** | **Exploratory re-analysis** | Different split; retrained classifier; not like-for-like |
| G2 | Does the G1a interval understate temporal dependence? | Within-month block bootstrap; permutation null | G1a comparator A | Row CI stands within month; widest block CI [14.13%, 19.03%]; p_min 0.19 | **Row adequate (within month)** | **Exploratory** | Between-month dependence not identified; two months |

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
temporal split, a pre-registered comparator, and no test-window tuning; it is
not randomization.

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
- *Internal:* frozen split and scores; no test-window tuning; pre-registered.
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
**Derived:** 200-point sensitivity 16.65% [14.18%, 19.22%]; top 1% of rows by
paired difference account for 99.0% of the positive difference. **Inferred:**
the advantage is tail-driven, not broad-based.

**Decision.** **ADOPT within the tested regime**, labeled exploratory because
the V1 test window was already used. Do not claim independent confirmation,
production readiness, or broad-based improvement.

**Limits.** Used test window; single synthetic dataset; one cost matrix;
threshold-tuning uncertainty is not in the bootstrap; temporal dependence is
only partially checked; comparator A was amended by A1 after a design check
that produced a degenerate baseline.

**Report.** [`../reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md)

---

## 3. G1b — 2-month delay fair-baseline stress test

**Question.** Does the fair-baseline advantage survive a 2-month label delay
when the comparator is capacity-aware?

**Estimand.** The relative reduction in realized cost per application of the
deployed argmin policy versus the capacity-aware two-threshold baseline, on the
H2 test window at `K = 2%`.

**Decision.** Whether the capacity-constrained result is specific to the
1-month regime or persists under a longer delay.

**Smallest effect that changes the decision.** 5% relative advantage with a 95%
CI excluding zero.

**Competing hypothesis.** The capacity-constrained advantage is specific to the
1-month regime; under a 2-month delay it falls below 5%.

**Cost of errors (Assumed).** Same frozen cost matrix as G1a: false positive
0.1; missed fraud = `amount × 0.0019187869`; review 0.02 + 0.3 × p residual.
The matrix is an assumption.

**Identification.** Not a causal estimand. Identification is by the H2
temporal split and a pre-registered comparator; it is not randomization, and
the split/classifier differ from V1.

**Design.**
- H2 split: train 0–1, validation 2–3, test 4–5; censored 6–7.
- H2-selected LR config `C=10.0`, `max_iter=1000`; reused, not re-opened.
- Capacity `K = ceil(0.02 × 247,014) = 4,941`.
- Comparator A: two-threshold baseline tuned on validation under
  `K_val = ceil(0.02 × 287,915) = 5,759`; highest-`p` review; overflow approved.
- Comparator B: H2 unconstrained fair two-threshold baseline, capacity-capped.

**Identification and validity.**
- *Construct:* same account-opening unit; 2-month delay changes the observed
  training window.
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
**Derived:** top 1% of rows by paired difference account for 97.2% of the
positive difference. **Inferred:** the capacity result is not a 1-month-only
artifact, under a re-development check.

**Decision.** **ADOPT secondary**, labeled exploratory because the H2 test
window was already used and the split/classifier differ. Do not claim a
like-for-like delay comparison or independent confirmation.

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
| Top 1% = 99.0% of positive difference (G1a) | **Observed** | `g1a_capacity.json` |
| The advantage is tail-driven (G1a) | **Inferred** | Concentration and composition; not a causal decomposition |
| Policy cost 0.009367 at K = 2% (G1b) | **Observed** | `g1b_delay.json` |
| 17.67% relative advantage (G1b) | **Derived** | `(C_A − C_policy) / C_A` |
| The result generalizes to a like-for-like delay regime | **Not claimed** | Different split and retrained classifier |
| G2 widest block CI [14.13%, 19.03%] | **Observed** | `g2_temporal.json` |
| G2 minimum permutation p = 0.1908 | **Observed** | `g2_temporal.json` |
| No material within-month dependence | **Inferred** | Permutation null, block widths, autocorrelation |
| Between-month dependence | **Not identified** | Two months; month-cluster diagnostic only |
| The cost matrix reflects production costs | **Assumed** | `configs/costs.yaml`; 2× sweep only |

---

## 6. Protocol compliance - G1 and G2

| Protocol requirement | G1a | G1b |
|---|---|---|
| Decision and estimand stated | Yes | Yes |
| Competing hypothesis stated | Yes | Yes |
| Data provenance and split | Frozen V1 test | H2 split; reproduction exact |
| Leakage / construct audit | R1 corrected; temporal split | H2 split; temporal |
| Pre-registration before execution | Yes (with A1 amendment) | Yes (§3.8) |
| Baseline is the strongest fair simple rule | Capacity-aware two-threshold | Capacity-aware two-threshold |
| Primary metric and counter-metrics | Cost, CI, concentration, actions | Cost, CI, concentration, actions |
| Interval reported | Row and month-stratified | Row and month-stratified |
| Negative / non-findings reported | Yes | Yes |
| Reproducibility record | Code commit, seed, command | Code commit, seed, command |
| Test-set reuse labeled | **Exploratory** | **Exploratory** |
| Null / adversarial falsification | **Not run** | **Not run** |
| Selective-label bias | **Not modeled** | **Not modeled** |
| External validity | **Not tested** | **Not tested** |

The missing rows are limitations, not claims. G2 addresses **within-month**
dependence; between-month dependence is not identified from two clusters. A
target-shuffle null and a selective-label study remain candidates.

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

---

## 7. What would change the decisions

| Trigger | Consequence |
|---|---|
| A fresh, unused test window shows <5% or CI includes zero | The G1a/G1b claims are rejected outside the tested regime |
| Selective-label bias exceeds 5% | The current estimate is not identified under realistic review |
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
