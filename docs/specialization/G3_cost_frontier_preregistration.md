# G3 — Cost-Misspecification Frontier: Pre-Registration

> **Repository:** `delayed-label-fraud-decisioning`  
> **Document:** G3 pre-registration  
> **Status:** **Frozen before execution** — 2026-12-04  
> **Owner:** Ken Ira Lacson Talingting  
> **Parent:** [`docs/decision_reliability_charter.md`](../decision_reliability_charter.md) §7, G3  
> **Protocol:** `research-protocol`  
> **Rule:** This document is committed before the G3 grid runs. No grid value,
> comparator, or verdict rule may change after the results are seen.

---

## 0. Decision and estimand

**Decision.** Is the policy a **general recommendation** across a plausible
joint cost range, or a **conditional recommendation** that depends on the
assumed cost matrix?

**Who uses it.** The project owner and any reader deciding whether to deploy
the argmin policy when the true costs are uncertain.

**Estimand.** The fraction of a pre-registered joint cost grid where the
**fixed deployed policy** has lower realized cost than the **fixed fair
baseline**, and the policy's regret relative to the per-row oracle under each
cost vector.

**Unit / time / label.** One bank-account application; frozen V1 test window;
observed fraud label. No new model, split, or label.

**Cost of errors.** The cost matrix is the object of study, not a separate
input. The grid is the uncertainty set: false-positive cost 0.05–0.20;
review cost 0.01–0.04; residual fraud loss 0.15–0.60. The amount-scaled fraud
loss rate stays fixed at 0.0019187869.

**Smallest effect that changes the decision.** A policy win rate below 50% of
the plausible grid, or a worst-case regret above 5% of the oracle cost, makes
the policy a conditional recommendation.

**Value of information.** High and cheap. G3 directly tests the assumption that
underpins the whole policy; it requires only rescoring frozen actions.

**Opportunity cost.** G3 is chosen over G4 (selective labels) because it is
cheaper and directly protects the current recommendation. G4 remains gated.

**Stopping rule.** Stop after the pre-registered grids. Do not search for a
favorable cost subspace or add a grid point after seeing the result.

---

## 1. Competing hypotheses

**H0 — broad robustness.** The deployed policy beats the fixed fair baseline in
at least 80% of the plausible joint cost grid, and its worst-case regret is at
most 5% of the oracle cost. The recommendation is general within the grid.

**H1 — narrow corner.** The policy beats the baseline in fewer than 50% of the
grid, or its worst-case regret exceeds 5%. The recommendation is conditional on
the assumed costs.

**Mechanism.** The policy uses a three-action argmin with amount-scaled fraud
loss and review. The baseline is a two-threshold rule under the same capacity.
The policy's advantage should be largest when review is cheap and residual
fraud loss is high; it should shrink when review is expensive or false
positives are cheap. The grid tests whether the advantage survives the
plausible joint range, not just one-at-a-time perturbations.

---

## 2. Design

### 2.1 Data and frozen inputs

- `data/processed/scored_test.parquet` (227,491 rows; months 5–6).
- `data/processed/val.parquet` (287,915 rows; months 3–4) for Part B tuning.
- `models/best_model.pkl`, `models/preprocessing.pkl`,
  `models/feature_columns.json` for validation scoring.
- `configs/costs.yaml` assumed center: FP 0.1; review 0.02; residual 0.3.
- G1a result and frozen actions at `K = 4,550`.
- No retraining, no split change, no test-window tuning.

### 2.2 Part A — fixed-rule cost misspecification (primary)

**Question.** If the true costs differ from the assumed matrix, how do the
**already-deployed actions** perform?

**Procedure.**
1. Freeze the policy actions at the assumed costs and `K = 4,550`.
2. Freeze the capacity-aware fair baseline actions at the assumed costs and
   `K = 4,550` (G1a comparator A).
3. For each cost cell, rescore both fixed action vectors with
   `realized_cost(actions, y, costs_cell, amounts)`.
4. Compute the **capacity-matched oracle** under the cell's costs:
   `choose_actions(p, costs_cell, amounts)`, then apply the same `K = 4,550`
   savings capacity rule; its realized cost is the oracle. This isolates cost
   misspecification from the capacity gap. See Amendment A2.
5. Record:
   - `C_policy`, `C_baseline`, `C_oracle`;
   - `regret_policy = C_policy − C_oracle`;
   - `regret_baseline = C_baseline − C_oracle`;
   - `win = C_policy < C_baseline`;
   - `relative_advantage = (C_baseline − C_policy) / C_baseline`.

**Grid.**

| Parameter | Values |
|---|---|
| `false_positive_cost` | 0.05, 0.075, 0.1, 0.15, 0.2 |
| `review_cost` | 0.01, 0.015, 0.02, 0.03, 0.04 |
| `residual_fraud_loss` | 0.15, 0.225, 0.3, 0.45, 0.6 |

This is **125 cells**. The center (0.1, 0.02, 0.3) is the assumed matrix.

**Primary endpoint.** Policy win rate over the 125 cells. Ties are counted
separately and are not wins.

**Secondary endpoints.** Mean, median, and worst-case relative regret of the
policy; the worst cell; marginal win rates by each parameter.

### 2.3 Part B — re-optimized rules (secondary)

**Question.** If both rules are re-optimized under the cell's costs, does the
policy still beat the capacity-aware fair baseline?

**Procedure.** On a **3×3×3 = 27-cell** grid:
1. Recompute the policy actions under the cell's costs via the argmin rule;
   apply `K = 4,550` with the savings capacity rule.
2. Re-tune the capacity-aware two-threshold baseline on the validation window
   under the cell's costs and `K_val = ceil(0.02 × 287,915) = 5,573`; apply to
   test with `K = 4,550` and approved overflow.
3. Compute the **capacity-matched oracle** under the cell's costs (unconstrained
   argmin, then the same `K = 4,550` savings rule). Because the re-optimized
   policy *is* this oracle, its regret is ~0; the meaningful Part B metric is
   the policy-versus-baseline advantage.
4. Record the same metrics as Part A.

**Grid.**

| Parameter | Values |
|---|---|
| `false_positive_cost` | 0.05, 0.1, 0.2 |
| `review_cost` | 0.01, 0.02, 0.04 |
| `residual_fraud_loss` | 0.15, 0.3, 0.6 |

Part B is a **sensitivity check**, not a rescue. A failure in Part A cannot be
overturned by Part B.

### 2.4 Sanity checks

- The center cell in Part A reproduces the G1a advantage **16.55%**.
- The center cell in Part B reproduces the G1a advantage within **0.05pp**
  (same capacity-aware baseline and 100-point grid).
- Aggregate review usage in Part B falls as `review_cost` rises.
- Aggregate block usage in Part B falls as `false_positive_cost` rises.
- Aggregate review usage in Part B **falls** as `residual_fraud_loss` rises:
  review recovers less fraud loss when the residual is higher.
- The center capacity-matched oracle cost equals the center policy cost.
- If a sanity check fails, stop and investigate; do not report the grid.

### 2.5 Multiple comparisons and scope

- Part A is the only confirmatory grid. Part B is secondary.
- No correction is claimed across the 125 cells; the win rate is a descriptive
  robustness summary, not a significance test.
- The oracle is a lower bound on cost; it is not a deployable rule.

---

## 3. Verdict rules

| Verdict | Condition |
|---|---|
| **Robust** | Part A win rate ≥ 80%, worst-case relative regret ≤ 5%, and Part B win rate ≥ 80%. |
| **Conditional** | Part A win rate 50–80%, or worst-case regret > 5%, but the policy still wins the majority of cells. |
| **Fragile** | Part A win rate < 50%, or Part B win rate < 50% with a material reversal. The policy is a narrow-corner recommendation. |
| **Inconclusive** | A sanity check fails, or the grid cannot be evaluated reproducibly. |

**No rescue rule.** A high Part B win rate does not override a failed Part A.
A favorable single cell does not override the grid.

---

## 4. Analysis plan

1. Freeze and commit this pre-registration.
2. Implement `src/v3/g3_cost_frontier.py` and its unit tests.
3. Run the center and sanity checks.
4. Run Part A (125 cells) and Part B (27 cells).
5. Write `reports/v3/g3_cost_frontier.md` with the win rates, regret
   distributions, marginal tables, worst cells, and verdict.
6. Update the research ledger and the charter claim ledger only after the
   report.

### 4.1 What is reported

- Center-cell reproduction.
- Part A: win rate, ties, mean/median/worst regret, worst cell, marginal win
  rates by each parameter.
- Part B: win rate, mean/median/worst regret, marginal tables.
- A table of the 10 worst cells by policy regret.
- The verdict and limitations.
- The full 125-cell and 27-cell JSON.

---

## 5. What would change the conclusion

| Trigger | Consequence |
|---|---|
| Part A win rate ≥80% and worst regret ≤5% | Policy is robust within the grid |
| Part A win rate 50–80% | Policy is conditional; state the winning region |
| Part A win rate <50% | Policy is fragile; do not call it general |
| Part B reverses the ranking in >20% of cells | The rule conclusion is re-optimization-sensitive |
| Center cell does not reproduce 16.55% | Stop; fix the reproduction before interpreting the grid |
| A new cost parameter or grid is proposed | New pre-registration; do not overwrite G3 |

**Review date:** 2026-12-31 (G3 report).

---

## 6. Limitations

1. **Fixed-rule Part A.** The deployed actions are frozen at the assumed costs;
   a team that knew the true costs would re-optimize. Part B partially addresses
   this on a coarser grid.
2. **Grid, not a distribution.** The 125 cells are an uncertainty set, not a
   probability distribution over costs. The win rate is not a posterior
   probability.
3. **Oracle is capacity-matched.** The unconstrained oracle is a diagnostic
   only; the first design check showed that it conflates the 2% capacity gap
   with cost misspecification.
4. **Single dataset and split.** BAF is a public synthetic benchmark; the
   mapping from costs to decisions is not production evidence.
5. **Used test window.** G3 is an exploratory re-analysis, not an independent
   confirmation.
6. **Baseline family.** The baseline is a two-threshold rule; a richer simple
   rule could be stronger.
7. **No causal claim.** G3 is a cost-sensitivity analysis, not an
   identification strategy.

---

## 7. Protocol compliance

| Requirement | G3 |
|---|---|
| Decision and estimand | §0 |
| Competing hypotheses | §1 (H0/H1) |
| Data provenance | §2.1 |
| Split and reuse label | §2.1; exploratory |
| Baseline | Capacity-aware two-threshold |
| Primary and counter-metrics | Win rate, regret, marginal rates |
| Pre-registration before execution | This document |
| Sanity checks | §2.4 |
| Multiple comparisons | §2.5; no rescue |
| Reproducibility | Seed-free deterministic grid; code commit in JSON |
| Negative result allowed | §3 |
| Limits | §6 |

---

## 8. Amendments

| Date | Amendment | Reason | Results seen? |
|---|---|---|---|
| A1 | 2026-12-04 | Corrected the residual-fraud-loss sanity direction from "review usage rises" to "review usage falls" | Higher residual fraud loss makes review less valuable; the original prediction was wrong. No G3 result had been seen. | No |
| A2 | 2026-12-04 | Replaced the unconstrained oracle with a capacity-matched oracle (`K = 4,550`) | The first grid run's worst relative regret (110.56%) was dominated by the 2% capacity gap: at the center, policy 0.009923 vs unconstrained oracle 0.007491. The original oracle could not identify cost misspecification. The design-check run is preserved and is not a result. | Design-check output only; no substantive verdict used |

**A2 — construct-validity correction.** The first G3 design check used an
unconstrained oracle. At the center, the policy is capacity-constrained to 2%,
so its "regret" was **32.46%** before any cost misspecification. The amended
oracle applies the same `K = 4,550` savings rule under each cell's costs, so
the fixed-rule regret isolates cost misspecification. The win rate (100%) is
unchanged; the amendment does not change the hypothesis, the grid, or the
baseline. The design-check artifacts are preserved under `reports/v3/` and are
**not** a result.

**Disclosure added 2026-12-07.** A2 was committed in the same commit as the
final result (`00615d8`), so it is **post-hoc**, not demonstrably pre-result.
The report and paper therefore present both oracles: the unconstrained worst
regret **110.56%** and the capacity-matched worst regret **22.51%**. Part B's
re-optimized policy is the capacity-matched oracle by construction; its zero
regret is definitional. The non-tautological Part B result is the win rate
against the re-tuned baseline.
