# G1 — Fair-Baseline Stress Test: Pre-Registration

> **Repository:** `delayed-label-fraud-decisioning`  
> **Document:** G1 pre-registration  
> **Status:** **Frozen before execution** — 2026-12-04  
> **Owner:** Ken Ira Lacson Talingting  
> **Parent:** [`docs/decision_reliability_charter.md`](../decision_reliability_charter.md) §7, G1  
> **Authority:** Charter R1–R7; `docs/evaluation_protocol.md`; `docs/v2/falsification_plan.md`  
> **Rule:** This document is committed before the G1 analysis runs. Any change is
> an amendment dated **before** execution. After test results are seen, no
> hypothesis, threshold, grid, or verdict rule may change.

---

## 0. Summary

**Question.** Does the V2.1 fair-baseline advantage — **22.29%** lower cost per
application than the best cost-optimal threshold — survive finite review
capacity and a longer label delay when the comparator is also capacity-aware and
tuned under the same constraint?

**Why now.** V2's capacity and delay tests (H1, H2) compared the policy against
**LGBM + 0.5**, a naive operating point. V2.1 then showed that the fair
comparator costs **0.009640**, not **0.017798**. The stress verdicts therefore
answer "policy vs a naive rule," not "policy vs the best simple rule." G1 closes
that gap.

**Primary endpoint.** H-G1a: at **K = 2%** of the frozen V1 test window
(4,550 reviews), the policy's relative cost advantage over the **capacity-aware
two-threshold baseline** is at least **5%**, with a 95% CI excluding zero.

**Secondary endpoint (historical label).** H-G1b: on the earlier H2 split
(nominal **2-month delay**, not identified) and **K = 2%** of the H2 test
window, the same comparison. Conditional on H-G1a surviving.

**Important status.** G1 is a **pre-registered re-analysis** of test windows
that V1, V2, and V2.1 already used. It is not an independent out-of-sample
confirmation. The result is reported as a robustness re-analysis, not as a new
primary result.

---

## 1. Background

| Fact | Value | Source |
|---|---:|---|
| V1 policy cost per application, unconstrained | 0.007491 | `reports/decision_backtest.md` |
| V2.1 fair two-threshold cost per application | 0.009640 | `reports/ablation.md` |
| V2.1 advantage over the fair baseline | 22.29% [19.71%, 24.95%] | `reports/ablation.json` |
| V2.1 advantage over LGBM + 0.5 | 57.91% [53.95%, 62.13%] | `reports/bootstrap.md` |
| V1 review band | 21,371 (9.39% of test) | `reports/decision_backtest.md` |
| H1 advantage at 2% capacity | 44.25% vs LGBM + 0.5 | `reports/v2/intermediate/h1_capacity.json` |
| H2 advantage on the earlier split (historical label: 2-month delay) | 58.08% vs LGBM + 0.5 | `reports/v2/intermediate/h2_delay_2m.json` |

The fair baseline thresholds are frozen in `reports/ablation.json`:

```text
t_lo = 0.023925018032375067
t_hi = 0.2757056296036475
```

The policy is the argmin of expected cost:

```text
E[cost(approve)] = p * fraud_loss(amount)
E[cost(review)]  = review_cost + p * residual_fraud_loss
E[cost(block)]   = (1 - p) * false_positive_cost
action = argmin over {approve, review, block}
```

No classifier is retrained and no cost parameter changes in G1a. G1b retrains
under the H2 split. The 2-month delay is **not identified**: the H2 rows and
labels are identical to a one-month delay with the same split, so this is a
split sensitivity. The H2 training window is smaller; that retraining is part
of the existing H2 design, not a new model search.

---

## 2. Hypotheses

### H-G1a — Capacity (confirmatory before A1; final result post-design-check exploratory)

**Null.** At K = 2% of the frozen V1 test window, the policy's relative cost
advantage over the capacity-aware fair two-threshold baseline is **< 5%**, or
the 95% CI on the advantage includes zero.

**Alternative.** The relative advantage is **≥ 5%** and the 95% CI excludes
zero.

**Endpoint.** `(C_baseline − C_policy) / C_baseline` on the V1 test window at
**K = ceil(0.02 × 227,491) = 4,550**.

**Comparator.** The **capacity-aware two-threshold baseline**: thresholds
selected on the validation window under the same 2% capacity fraction, then
frozen and applied to the test window under the 2% test capacity. See §3.5.

### H-G1b — Delay (secondary, conditional)

**Null.** On the earlier H2 split (nominal 2-month delay, not identified) and
K = 2% of the H2 test window, the policy's
relative cost advantage over the capacity-aware fair two-threshold baseline is
**< 5%**, or the 95% CI includes zero.

**Alternative.** The relative advantage is **≥ 5%** and the 95% CI excludes
zero.

**Endpoint.** The same relative advantage on the H2 test window at
**K = ceil(0.02 × 247,014) = 4,941**.

**Condition.** H-G1b is executed only if H-G1a survives. If H-G1a is killed or
conditional, H-G1b is reported as **not run** and the claim is bounded to the
1-month regime. This sequencing prevents a full pipeline re-run from being used
to rescue a failed capacity result.

### H-G1c — Frozen V2.1 baseline under capacity (supporting, not confirmatory)

**Question.** Does the policy beat the **frozen V2.1 fair baseline** when the
same capacity override is applied to both?

**Comparator.** The V2.1 thresholds above, applied unchanged, with the same
capacity allocation rule at test. No re-tuning.

**Role.** Isolates the effect of capacity from the effect of re-tuning the
baseline for capacity. This is reported for every K but is **not** the primary
endpoint and cannot rescue a failed H-G1a.

### H-G1d — Reproduction check (not a hypothesis)

The new capacity code must reproduce H1's **44.25%** advantage at K = 2% against
LGBM + 0.5, within **0.01 percentage points**. If it does not, the analysis
stops and the code is fixed before any fair-baseline result is inspected.

---

## 3. Design

### 3.1 Data and frozen artifacts (G1a)

- **Test window:** `data/processed/scored_test.parquet`, 227,491 rows, months
  5–6, frozen V1 scores.
- **Validation window:** `data/processed/val.parquet`, 278,627 rows, months 3–4.
- **Classifier:** `models/best_model.pkl` (LogisticRegression, `C=10.0`,
  `max_iter=1000`), `models/preprocessing.pkl`, `models/feature_columns.json`.
- **Cost matrix:** `configs/costs.yaml`, frozen.
- **Policy:** `src/policy/decide.py::choose_actions`, unchanged.
- **Capacity:** `src/policy/decide_capacity.py::apply_capacity`, unchanged for
  the policy; extended only for the baseline review band (§3.4).
- **No retraining, no test-score recomputation, no cost changes.**

### 3.2 Decision unit

The unit is a **bank-account application**, not a transaction authorization.
`transaction_id` is the row identifier in the code. The metric is **realized
cost per application**. This follows the construct correction in `ARCHIVE.md`.

### 3.3 Capacity levels

Capacity is a fraction of the evaluation window:

```text
K = ceil(fraction × n_window)
```

| Fraction | V1 test (n = 227,491) | H2 test (n = 247,014) |
|---:|---:|---:|
| 1% | 2,275 | 2,471 |
| **2% (primary)** | **4,550** | **4,941** |
| 5% | 11,375 | 12,351 |
| 10% | 22,750 | 24,702 |

Only **2%** was pre-registered as confirmatory. A1 was adopted after a null
design check, so the final result is post-design-check exploratory. The other
levels are descriptive and are reported
in full. A failure at 2% is not rescued by a pass at 5%.

### 3.4 Capacity allocation rule (structure-preserving)

Capacity `K` is the maximum number of reviews in one window. The policy and
the baseline use different allocation rules because they are different decision
rules. Applying the policy's argmin-savings rule to a threshold baseline
destroys the baseline's threshold structure; see §9 Amendment A1.

**Policy.** The review band is the set of rows whose unconstrained argmin is
`review`. Rank by:

```text
savings = min(c_approve, c_block) - c_review
```

Keep the top K by savings descending; break ties by `transaction_id`
ascending. Overflow rows are routed by `approve` if
`c_approve <= c_block`, else `block`. Rows outside the band keep their
unconstrained action. This is the H1 rule, unchanged.

**Two-threshold baseline.** The review band is the set of rows with
`t_lo <= p < t_hi`. Rank by `p` descending (highest risk first); break ties
by `transaction_id` ascending. Keep the top K in review. Overflow rows are
**approved**, not routed by the argmin. Rows below `t_lo` are approved; rows
at or above `t_hi` are blocked. This preserves the threshold semantics: a row
below the block threshold is approved when review capacity is unavailable.

**Why not the same rule.** The first design check applied the policy's savings
rule to the baseline. The tuner selected a band covering **272,998 of 278,627**
validation rows and a validation cost equal to `K × review_cost`, because the
overflow rule could block high-risk rows while the review slots went to
low-risk rows. That is not a threshold policy; it is an argmin policy in
disguise. The amendment is a construct-validity correction, not a response to
the policy's test advantage. See §9 Amendment A1.

### 3.5 Comparator A — capacity-aware two-threshold baseline (primary)

The baseline family is:

```text
approve if p < t_lo
review  if t_lo <= p < t_hi
block   if p >= t_hi
```

Thresholds are selected on the **validation window** to minimize realized cost
under the **same capacity fraction** as the test:

```text
K_val = ceil(0.02 × 278,627) = 5,573
```

**Search grid.** Candidate cut points are generated with
`src/evaluation/baselines.py::_candidate_indices(n_val, 100)`: 100
quantile-spaced positions from 0 to `n_val - 1`, plus the endpoint `n_val`
(up to 101 unique cut points). Every pair `(i_lo, i_hi)` with `i_lo < i_hi` is
evaluated. This is approximately 5,050 pairs. The grid is fixed before
execution.

**Cost of a pair.** Apply the baseline rule with `K_val`: approve below
`t_lo`; review the highest-`p` `K_val` rows in `[t_lo, t_hi)`; approve the
remaining rows in the band; block at or above `t_hi`. Compute realized cost on
the validation window and divide by `n_val`. The pair with the lowest
validation cost wins.

**Tie-break.** In order: (1) lower validation cost; (2) smaller review band
`i_hi - i_lo`; (3) lower `i_lo`; (4) lower `i_hi`. Ties are deterministic.

**Freeze.** The selected `(t_lo, t_hi)` are written to the result JSON before
the test evaluation and applied unchanged to the test window under
`K_test = 4,550`.

**Boundary cases.** The grid includes `i_lo = 0` (`t_lo = -inf`, review below
`t_hi`) and `i_hi = n` (`t_hi = +inf`, no block). If the selected pair is a
boundary, that is a valid baseline, not an error. If the selected pair has an
empty review band (`i_lo == i_hi`, impossible by construction) or the baseline
degenerates to all-approve/all-block, report it and continue; the baseline is
still the best rule in the family under the grid.

### 3.6 Comparator B — frozen V2.1 baseline under capacity (supporting)

Use the exact V2.1 thresholds:

```text
t_lo = 0.023925018032375067
t_hi = 0.2757056296036475
```

Apply the baseline actions on the test window, then the **baseline** capacity
rule (highest-`p` K in the review band; overflow approved) with `K_test`. Do
**not** re-tune. This isolates the capacity effect on the published fair
comparison.

### 3.7 Comparator C — LGBM + 0.5 (reproduction only)

The naive comparator has no review action, so capacity does not affect it. Its
cost is **0.017798**. It is used only to reproduce H1's 44.25% at K = 2% and for
continuity with V2. It is **not** a fair comparator and cannot be the basis of a
G1 verdict.

### 3.8 G1b — Earlier-split design (historical label: 2-month delay)

If H-G1a survives:

- **Data:** `data/interim/transactions.parquet`, 2-month delay
  (`label_time = month + 2`).
- **Split:** train months 0–1, validation 2–3, test 4–5; censored 6–7.
- **Classifier:** the H2 pipeline's selected classifier. H2's noise-band guard
  selected LogisticRegression; the top gap (LGBM vs LR) was 2.97% (< 5%). That
  selection is reused, not re-opened.
- **Policy:** argmin on the H2 test scores, unchanged.
- **Comparator:** capacity-aware two-threshold baseline tuned on validation
  months 2–3 under `K_val = ceil(0.02 × 287,915) = 5,759`, then applied to
  test months 4–5 under `K_test = 4,941`.
- **Grid and tie-break:** same as §3.5.
- **Secondary comparator:** the H2 unconstrained fair two-threshold baseline
  (tuned on validation without capacity) plus the capacity override, for
  continuity.
- **Caveat:** this is a different split and a retrained classifier. It is a
  re-development check, not a like-for-like delay comparison. Report that
  caveat in every table.

**Correction added 2026-12-07.** The two-month delay is **not identified** by
this design. The split uses months 0–5, which are observed under both one- and
two-month delays; the censored months 6–7 are never used. A row-set check
confirms identical IDs and labels under both delays. G1b is therefore an
**earlier-split sensitivity**, not a delay manipulation. The "2-month delay"
language in this section is historical; the corrected interpretation is in
`reports/v3/correction_audit.md`.

### 3.9 Uncertainty

**Primary interval.** Paired bootstrap over test rows:

- 2,000 iterations, seed 42.
- Resample rows with replacement; use the fixed policy and baseline actions.
- For each iteration, compute the policy mean cost, the baseline mean cost, and
  the relative advantage `(C_b − C_p) / C_b`.
- Report the 2.5th and 97.5th percentiles of the relative advantage.
- Report the cost-difference interval as well.

**Temporal diagnostic.** Month-stratified bootstrap: resample rows within each
test month separately, preserving month sizes, then combine; 2,000 iterations,
seed 42. Report as a diagnostic, not the primary interval. The row bootstrap
likely understates temporal dependence; G2 will address this.

**Tuning uncertainty.** The bootstrap conditions on the selected baseline
thresholds; it does not re-tune them. This is a known limitation. A
validation-resampling check is out of scope for G1 and is a candidate for G2.

### 3.10 Multiplicity and hierarchy

- **H-G1a was the only pre-registered confirmatory test.** After A1 it is
  post-design-check exploratory. It is tested at the 5% relative
  effect threshold with a 95% CI.
- The other capacity levels are descriptive. No multiplicity correction is
  applied because they are not used to claim survival.
- **H-G1b is secondary.** It is run only if H-G1a survives. If both are run,
  report both and label H-G1b as a replication on a different split, not an
  independent confirmation.
- **H-G1c is supporting.** It cannot rescue a failed H-G1a.
- **H-G1d is a reproduction check.** It is not a result.

---

## 4. Analysis plan

### 4.1 Pre-run checks (must pass before the fair comparison)

1. Reproduce V1 unconstrained policy cost **0.007491** and action counts
   **205,395 / 21,371 / 725**.
2. Reproduce V2.1 unconstrained fair two-threshold cost **0.009640** and
   advantage **22.29%** using the frozen thresholds.
3. Reproduce H1's **44.25%** advantage at K = 2% against LGBM + 0.5, within
   0.01 percentage points.
4. Unit tests for the capacity-aware baseline:
   - empty review band → capacity has no effect;
   - `K >= band size` → all band rows reviewed;
   - `K = 0` → all band rows approved;
   - highest-`p` K rows are reviewed; overflow rows are approved;
   - ties in `p` broken by `transaction_id` ascending;
   - the optimized tuner matches a brute-force evaluation on synthetic data;
   - threshold selection deterministic across two runs.
5. Confirm no classifier retraining and no test-score recomputation for G1a.
6. Confirm the test window is not used in threshold tuning. Only validation is
   used.

If any check fails, **stop**. Fix the code, re-run the checks, and record any
design change as an amendment before execution. Do not inspect the fair
comparison until the checks pass.

### 4.2 Execution order

1. Freeze and commit this pre-registration.
2. Implement `src/v3/g1_capacity.py` (or equivalent) and its tests.
3. Run the pre-run checks. Record the output.
4. Run G1a: policy vs comparator A and B at K = 1%, 2%, 5%, 10%.
5. Write `reports/v3/g1_fair_baseline_stress.md` with all capacity levels,
   both comparators, action distributions, and CIs.
6. If H-G1a survives, run G1b on the H2 split. Write the G1b section.
7. Update the claim ledger and the charter only after the report is written.

### 4.3 What is reported

For each capacity level and comparator:

- policy cost per application;
- baseline cost per application;
- absolute and relative advantage;
- 95% paired-bootstrap CI;
- month-stratified CI (diagnostic);
- action counts (approve / review / block);
- review utilization (`reviews used / K`);
- the baseline's selected `t_lo`, `t_hi`, validation cost, and review-band size.

Also report:

- the unconstrained reference row for both policy and baseline;
- the price of capacity: `C_policy(K) − C_policy(unconstrained)`;
- the baseline's price of capacity;
- a concentration diagnostic: the share of the total cost difference
  contributed by the top 1% of rows by absolute paired difference. If the
  advantage is concentrated in a handful of rows, say so.

### 4.4 Reproducibility

- All thresholds, grids, seeds, and capacity levels are fixed in this document.
- The result JSON includes the pre-registration commit hash, the code commit
  hash, the cost matrix, the split, the grid size, the selected thresholds, and
  the bootstrap seed.
- One command must reproduce the report. The report states the command.
- No notebook-only steps.

---

## 5. Verdict rules

| Verdict | Condition |
|---|---|
| **Survived** | H-G1a: relative advantage at K = 2% is ≥ 5% **and** the 95% CI lower bound is > 0, against comparator A. H-G1b is reported if run. |
| **Conditional** | H-G1a: advantage ≥ 5% against comparator B (frozen V2.1 baseline) but < 5% or CI includes zero against comparator A. The claim is narrowed to "beats the deployed fair baseline under capacity, but not a baseline re-tuned for capacity." |
| **Killed** | H-G1a: advantage < 5% or the 95% CI includes zero against comparator A. Report the boundary capacity and do not re-tune the policy to recover the result. |
| **Inconclusive** | A pre-run check fails, an artifact is missing, or the baseline tuning is degenerate in a way that makes the comparison uninformative. Do not claim survival. |

**No rescue rule.** A pass at K = 5% or 10% does not rescue a failure at K = 2%.
A pass against comparator B does not rescue a failure against comparator A. A
post-hoc change to the grid, cost matrix, split, or threshold rule invalidates
the test.

---

## 6. What would change the conclusion

| Trigger | Consequence |
|---|---|
| Comparator A selects a no-review boundary (`t_lo` near `t_hi`) | Report it; the comparison becomes policy vs an approve/block rule. The verdict is still valid but the interpretation changes. |
| Comparator A selects a no-block boundary (`t_hi = +inf`) | Report it; the baseline never blocks. Check whether the cost matrix makes blocking dominated. |
| The advantage is concentrated in the top 1% of rows | Report the concentration; downgrade the claim from "broad-based" to "tail-driven." |
| Month-stratified CI includes zero while the row CI does not | Downgrade the claim to "point estimate only" and flag temporal dependence. |
| The 100-point grid selects a threshold at the grid boundary | Report it; a finer grid is a sensitivity check, not a rescue. |
| G1b differs materially from G1a | Report the regime dependence; do not average the two. |
| A new test window or split is proposed | It is a new experiment with its own pre-registration; it does not overwrite G1. |

---

## 7. Reporting and claim-ledger updates

**Report:** `reports/v3/g1_fair_baseline_stress.md`

**Intermediate JSON:**

- `reports/v3/intermediate/g1a_capacity.json`
- `reports/v3/intermediate/g1b_delay.json` (if run)

**Claim ledger updates (after the report):**

| Claim | Status if survived | Status if conditional/killed |
|---|---|---|
| Policy beats the best fair baseline by 22.29% | Net mean; absolute top 1% = 103% of net; rest net worse by 0.000064/row | Not reliable under R1–R7; see correction audit |
| Advantage at 2% capacity vs the fair baseline | Measured under A1; post-design-check exploratory | State the original 0.00% comparator and the 11.27% capacity-filling diagnostic |
| Advantage survives 2-month delay vs the fair baseline | Not identified; G1b is an earlier-split sensitivity | State the limitation; do not claim a delay result |
| The V2 H1/H2 verdicts are about the fair comparator | Corrected: they are about LGBM + 0.5 only | The charter's R6 caveat is confirmed or narrowed |

**Rule.** Do not change the README headline until the report is written and the
claim ledger is updated. The 57.91% figure is not a G1 result and must not be
used to frame it.

---

## 8. Limitations

1. **Used test windows.** G1a re-analyzes the V1 test window; G1b re-analyzes
   the H2 test window. Neither is an independent out-of-sample confirmation.
2. **Single dataset.** BAF is a public synthetic account-opening benchmark, not
   production data.
3. **Single cost matrix.** The cost matrix is an assumption; G1 does not vary
   it. The 2× sweep remains the cost-robustness evidence.
4. **Capacity as a row count.** The window is a number of applications, not
   wall-clock analyst hours. Review cost is per item, not per hour.
5. **Grid resolution.** The capacity-aware baseline uses 100 quantile cut
   points. A finer grid could find a better baseline and shrink the advantage.
   The 100-point grid is fixed for the primary test; a 200-point sensitivity is
   reported only if runtime permits and is labeled secondary.
6. **Tuning uncertainty.** The bootstrap does not re-tune the baseline
   thresholds. The interval is conditional on the selected thresholds.
7. **Temporal dependence.** The paired row bootstrap likely understates
   dependence; the month-stratified bootstrap is a partial check. G2 is the
   dedicated fix.
8. **G1b is not a delay test.** The H2 split is earlier and uses a retrained
   classifier; the two-month delay is **not identified** because the same rows
   and labels are used under one- and two-month delays. It is an earlier-split
   sensitivity.

---

## 9. Amendments

| Date | Amendment | Reason | Results seen? |
|---|---|---|---|
| A1 | 2026-12-04 | Threshold-consistent baseline capacity: baseline ranks by `p` descending and approves overflow; the policy keeps the H1 savings rule | The first design check produced a degenerate baseline: band 272,998 / 278,627 rows; validation cost = `K × review_cost`; test cost equal to the policy at 1%, 2%, and 5% capacity | Design-check output only; no confirmatory result was used |

**Disclosure added 2026-12-07.** The design check was an execution of the
original pre-registered design, and it returned a **0.00% advantage at 1%, 2%,
and 5%** and a `killed` verdict. A1 was adopted **after** that null result. The
final A1 comparison is therefore a **post-design-check amendment**, not a clean
confirmatory test. It is reported as exploratory. The original comparator result
is preserved in
`reports/v3/intermediate/discarded_g1a_capacity_design_check_1.json` and is
reported alongside A1 in `reports/v3/correction_audit.md`. A capacity-filling
test-tuned diagnostic gives 11.27% against the policy; the frozen A1 result is
16.55%. A pass under A1 does not retroactively make the original
pre-registered comparator succeed.

**A1 — construct-validity correction.** The original §3.4 applied the policy's
argmin-savings rule to both rules. For a threshold baseline, that let the
baseline use a near-all-row review band, send high-risk overflow rows to
`block`, and fill review slots with low-risk rows. The result was not a
threshold policy. The amendment preserves the baseline's threshold structure:
review the highest-risk rows in the band, approve the rest, block above
`t_hi`. The policy's H1 rule is unchanged, so the 44.25% reproduction check
still applies.

The design-check run is preserved at
`reports/v3/intermediate/discarded_g1a_capacity_design_check_1.json` and
`reports/v3/discarded_g1_fair_baseline_stress_design_check_1.md`. Its numbers
are **not** a G1 result. The amendment was made before the final run and does
not change the hypothesis, endpoint, grid, or verdict threshold. Because it was
adopted after the null design check, the final result is post-design-check
exploratory, not confirmatory.

Any amendment must be dated, justified, and committed **before** the affected
analysis runs. If test results were seen before an amendment, the affected
result is downgraded to exploratory and labeled as such.

---

## Appendix A — Formulas

```text
c_approve(i) = p_i * amount_i * fraud_loss_rate
c_review(i)  = review_cost + p_i * residual_fraud_loss
c_block(i)   = (1 - p_i) * false_positive_cost

savings(i)   = min(c_approve(i), c_block(i)) - c_review(i)

policy review band  = { i : argmin(c_approve, c_review, c_block) = review }
baseline review band = { i : t_lo <= p_i < t_hi }

policy capacity action(i) =
    review  if i is in the top K of the policy review band by savings
    approve if i overflows and c_approve(i) <= c_block(i)
    block   if i overflows and c_approve(i) > c_block(i)
    unchanged if i is outside the policy band

baseline capacity action(i) =
    approve if p_i < t_lo
    review  if t_lo <= p_i < t_hi and i is in the highest-p K of that band
    approve if t_lo <= p_i < t_hi and i overflows the band
    block   if p_i >= t_hi

realized cost(i) =
    amount_i * fraud_loss_rate   if y_i = 1 and action = approve
    review_cost + residual_fraud_loss if y_i = 1 and action = review
    0                            if y_i = 1 and action = block
    false_positive_cost          if y_i = 0 and action = block
    review_cost                  if y_i = 0 and action = review
    0                            if y_i = 0 and action = approve

relative advantage = (C_baseline - C_policy) / C_baseline
```

---

## Appendix B — Pre-run checklist

- [ ] This pre-registration is committed before any G1 fair-comparison run.
- [ ] The code is reviewed against §3.4–§3.6.
- [ ] V1 unconstrained policy cost 0.007491 reproduced.
- [ ] V2.1 unconstrained fair baseline 0.009640 and 22.29% reproduced.
- [ ] H1 44.25% at K = 2% vs LGBM + 0.5 reproduced within 0.01pp.
- [ ] Capacity-aware baseline unit tests pass (highest-`p` review, overflow
      approved).
- [ ] The optimized tuner matches the brute-force evaluation on synthetic data.
- [ ] No test-window tuning; thresholds selected on validation only.
- [ ] The result JSON records the pre-registration commit and code commit.
- [ ] The report is written before the README or charter is updated.

---

## Appendix C — File map

| Path | Role |
|---|---|
| `docs/specialization/G1_fair_baseline_preregistration.md` | This document |
| `docs/decision_reliability_charter.md` | Parent charter, R1–R7 and G1 |
| `reports/ablation.json` | Frozen V2.1 fair thresholds and costs |
| `reports/v2/intermediate/h1_capacity.json` | H1 reference (naive comparator) |
| `reports/v2/intermediate/h2_delay_2m.json` | H2 reference (naive comparator) |
| `data/processed/scored_test.parquet` | Frozen V1 test scores |
| `data/processed/val.parquet` | V1 validation window |
| `configs/costs.yaml` | Frozen cost matrix |
| `src/policy/decide.py` | Policy argmin |
| `src/policy/decide_capacity.py` | Capacity allocation |
| `src/evaluation/baselines.py` | Fair baseline family |
| `reports/v3/g1_fair_baseline_stress.md` | To be written after execution |
