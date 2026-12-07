# Worklog

> Current state is the last entry. Chat history is compacted; this file
> survives. Update it at the end of a multi-step session.

---

## 2026-12-04 — Specialization charter

**Change.** Created `docs/decision_reliability_charter.md` (draft v0.1). It
defines Decision Reliability for Financial ML, proposes seven audit gates
(R1–R7), maps the existing V1/V2/V2.1 evidence to them, records the claim
ledger, and scopes a 90-day agenda. Added the charter to `docs/README.md` and
recorded decisions D1–D2 in `DECISIONS.md`.

**State.** Documentation only. No code, model, split, cost matrix, or report was
changed. No tests were run because the change is docs-only. The submitted course
paper is preserved. The charter is a draft pending owner approval of R1–R7.

**Key finding.** The current 22.29% claim is **partially reliable**: R3–R5 pass
with caveats; R1 is corrected in the archive but the submitted wording remains;
R2, R6, and R7 are partial. The V2 capacity and delay stress tests used the
naive 0.5 comparator, not the fair two-threshold baseline. That is the missing
link between V2 and V2.1.

**Next.**
1. Owner approval of R1–R7 and the "research layer" positioning.
2. Label the public surface: course record vs. specialization track; correct
   the transaction wording without deleting the submitted record.
3. Pre-register G1: fair-baseline capacity and delay stress test, with a joint
   capacity-allocation rule and a 5% kill criterion.

**Open.**
- R1–R7 adoption.
- G1 as the first experiment.
- Public naming of the specialization.
- Specialization note path and deadline.

---

## 2026-12-04 — G1 pre-registration frozen

**Change.** Created
`docs/specialization/G1_fair_baseline_preregistration.md`. It pre-registers
H-G1a (capacity at K = 2% vs the capacity-aware fair two-threshold baseline),
H-G1b (2-month delay, conditional on H-G1a), H-G1c (frozen V2.1 baseline under
capacity, supporting), and H-G1d (H1 reproduction check). Updated the charter to
v0.2: R1–R7 adopted, G1 pre-registered.

**State.** No G1 analysis has run. No G1 test result has been inspected. The
pre-registration is frozen before execution. Documentation only; no code, model,
split, cost matrix, or report changed.

**Next.**
1. Implement the capacity-aware baseline tuning and its unit tests.
2. Run the pre-run checks: V1 0.007491, V2.1 0.009640 / 22.29%, H1 44.25%.
3. Run G1a at K = 1%, 2%, 5%, 10%; write
   `reports/v3/g1_fair_baseline_stress.md` before changing any headline.

**Open.**
- G1b is conditional on G1a surviving.
- Public-surface labels (course record vs. specialization).
- G2 (temporal dependence) starts after G1.

---

## 2026-12-04 — G1 design amendment A1

**Found.** The first G1 design-check run applied the policy's savings rule to the
threshold baseline. It selected a review band covering 272,998 of 278,627
validation rows and a validation cost equal to `K × review_cost`; on test its
cost equaled the policy's at 1%, 2%, and 5% capacity. The comparator was
mimicking the policy, not acting as a threshold rule. The design-check output is
preserved under `reports/v3/` and is not a result.

**Change.** Amendment A1: the baseline capacity rule is highest-`p` K in the
review band, overflow approved. The policy keeps the H1 savings rule. The
pre-registration records A1 before the final run. `DECISIONS.md` D5 records the
amendment. 17 G1/policy unit tests pass, including a brute-force tuner
cross-check.

**Next.** Re-run the pre-run checks and the final G1a; write the report only
after the amended comparator passes the sanity checks (band not near-all-rows;
validation cost not `K × review_cost`).

---

## 2026-12-04 — G1a final result

**Result.** At `K = 2%` (4,550 reviews), the policy costs **0.009923** per
application versus **0.011891** for the capacity-aware fair baseline. The
relative advantage is **16.55%** (95% CI **[14.09%, 19.10%]**; month-stratified
CI [14.12%, 18.95%]). The pre-registered 5% threshold is met, so G1a
**survived**. Against the frozen V2.1 baseline under capacity the advantage is
23.37% [20.89%, 25.93%], but that comparator is weaker than the capacity-aware
one at 2% and is supporting only.

**Tail-driven.** The top 1% of rows by paired cost difference account for
**99.0%** of the positive difference. Those rows are 11.1% fraud (overall 1.3%)
but are not higher-amount than average (mean 421.81 vs 483.70). Positive
differences total 654.04, negative differences -206.33, net 447.71. The claim is
a **concentrated net-cost reduction**, not a broad-based improvement.

**Checks.** Pre-run checks exact: V1 0.007491 and action counts; V2.1 0.009640 /
22.29%; H1 44.25% at K=2%. A 200-point grid sensitivity gives 16.65%
[14.18%, 19.22%], so the result is not a coarse-grid artifact. 88 tests pass;
ruff clean. The discarded design check is preserved under `reports/v3/` and
annotated as not a result.

**Files.**
- `reports/v3/g1_fair_baseline_stress.md`
- `reports/v3/intermediate/g1a_capacity.json`
- `docs/specialization/G1_fair_baseline_preregistration.md` (Amendment A1)

**Next.**
1. G1b (2-month delay) is conditional on G1a; it is not run yet.
2. G2: improve the interval for temporal dependence.
3. Public-surface cleanup: remove remaining course-record placeholders and
   keep the flagship summary first.
4. Do not describe the 16.55% as broad-based; use "tail-driven."

---

## 2026-12-04 — G1b final result; research protocol adopted

**Result.** G1b (2-month delay, 2% capacity) **survived**: policy **0.009367**
vs capacity-aware fair baseline **0.011377**; advantage **17.67%**
[15.10%, 20.14%]; month-stratified CI [15.09%, 20.18%]. H2 reproduction is
exact across 19 checks (policy 0.007289, LGBM+0.5 0.017386, advantage 58.08%,
ECE 0.003476, split counts). Tail-driven: top 1% = 97.2% of the positive
difference; top 1% are 17.4% fraud vs 1.2% overall; positive 843.72, negative
-347.27, net 496.46 (0.002010/application).

**Protocol.** G1a and G1b are now labeled **pre-registered exploratory
re-analyses**, because both test windows were already used. Added
`docs/research_ledger.md` with the design, estimand, baseline, validity,
result, decision, and limits for V2, V2.1, G1a, and G1b. Material claims are
labeled Observed / Derived / Inferred / Assumed. The charter is v0.5.

**State.** G1 is complete. 88 tests pass; ruff clean. The clean-code rerun is
committed: analysis `e9e4b69`, metadata `cb0997a`. `docs/research_ledger.md`
now records the competing hypothesis, identification status, error costs,
counter-metrics, reproduction, and the protocol-compliance table for G1a/G1b.

**Next.**
1. G2: block/cluster bootstrap for temporal dependence.
2. Public-surface cleanup: remaining course-record placeholders.
3. Specialization note: consolidate G1a/G1b with the exploratory caveat.

**Do not claim.** A like-for-like delay comparison, independent confirmation,
broad-based improvement, production readiness, or external validity.

---

## 2026-12-04 — G2 temporal dependence audit

**Result.** G1a point estimate and row CI reproduce exactly (16.55%;
[14.09%, 19.10%]). Circular block bootstrap across
`L ∈ {250, 500, 1,000, 2,275, 5,000}`: widest CI [14.13%, 19.03%] at
`L = 5,000`; design effect 0.91–1.01. Permutation null does not reject random
within-month order (minimum p = 0.1908). Autocorrelation near zero at lags
1–1,000. Month advantages: 17.31% (month 5), 15.83% (month 6).
**Verdict: row adequate for within-month dependence.** Between-month
dependence is **not identified** from two months; the month-cluster range is
diagnostic only.

**Checks.** G1a point/CI exact; 7 G2 unit tests; 95 tests pass; ruff clean.

**Files.**
- `reports/v3/g2_temporal_dependence.md`
- `reports/v3/intermediate/g2_temporal.json`
- `docs/specialization/G2_temporal_dependence_preregistration.md`
- `docs/research_ledger.md` (G2 row and compliance table)

**Next.**
1. G3: cost-misspecification frontier.
2. G1b temporal dependence remains unverified (per-row artifacts not saved).
3. Public-surface cleanup.

**Do not claim.** Between-month dependence control, a nominal 95% dependence
interval, or external validity.

---

## 2026-12-05 — G3 cost-misspecification frontier

**Result.** Part A (125 fixed-rule cells): **100% win rate** vs the fixed fair
baseline; mean relative regret vs the capacity-matched oracle 5.96%; worst
22.51% at FP 0.05, review 0.01, residual 0.60; mean absolute regret 0.000518;
worst 0.001742. Part B (27 re-optimized cells): **100% win rate**; the
re-optimized policy is the capacity-matched oracle, so its regret is 0.
**Verdict: conditional.** The rule class is robust; the frozen deployment is
cost-sensitive.

**Design check.** The first grid used an unconstrained oracle; worst relative
regret 110.56% was dominated by the 2% capacity gap (center policy 0.009923 vs
oracle 0.007491). Amendment A2 replaced it with a capacity-matched oracle;
the first run is preserved as a discarded design check and is not a result.
Center reproduction 16.55% in both parts; all Part B sanity checks pass.

**Checks.** 6 G3 unit tests; full suite 101 tests; ruff clean.

**Files.**
- `reports/v3/g3_cost_frontier.md`
- `reports/v3/intermediate/g3_cost_frontier.json`
- `docs/specialization/G3_cost_frontier_preregistration.md` (A1/A2)
- `docs/research_ledger.md` (G3 row and compliance table)

**Next.**
1. G4: selective-label bias scoping.
2. G1b temporal dependence remains unverified.
3. Public-surface cleanup.

**Do not claim.** That the cost grid is a probability distribution, that the
fixed deployment is cost-robust, or that the policy is near-optimal in every
cost region.

---

## 2026-12-05 — Flagship public-surface consolidation

**Change.** Rewrote `README.md` as the flagship Decision Reliability for
Financial ML surface. Moved the submitted course content to `COURSE_RECORD.md`.
Reframed `ARCHIVE.md` so the repository is not described as archived or
replaced by `onboarding-audit`; the V1/V2 artifact is preserved, and the
flagship continues here. Added MIT `LICENSE` and `CITATION.cff`. Updated the
documentation index, `docs/v3/README.md` historical banner, `PRODUCT.md` demo
banner, `STRATEGIC_TODO.md` personal-notes banner, `DECISIONS.md` D1 status
note, and `CHANGELOG.md` 3.0.0.

**State.** No research claim changed. The G1–G3 results and caveats are
unchanged. The submitted course record and paper are preserved. Tests remain
**101 passed**; the change is documentation and packaging only.

**Next.** G4 — selective-label bias scoping.

---

## 2026-12-05 — Flagship research paper

**Change.** Wrote the flagship paper
[`paper/paper_imrad.md`](paper/paper_imrad.md) (~7,200 words, 18 references,
5 tables, 2 figures). It is built around the corrected account-opening framing,
the 22.29% fair-baseline result, G1a/G1b, G2, and G3, with the exploratory and
tail-driven caveats. Preserved the submitted course paper and drafts under
`paper/course/`. Added a standalone HTML (`paper/paper.html`), paper figures,
a paper README, and three scripts: `make_paper_figures.py`,
`build_paper.py`, and `check_paper_claims.py`.

**Verification.** 28 paper-claim checks pass against the result JSONs; 105 tests
pass; ruff clean; README/paper/docs links resolve. The paper cites all 18
references and none is uncited.

**Next.** G4 — selective-label bias scoping.

---

## 2026-12-05 — Rigor audit: null test, architecture, paper assets

**Added.** G1a post-hoc label-permutation null (`src/v3/g1a_null.py`):
500 within-month label shuffles with fixed actions; observed 16.55%, null mean
4.35%, 95% [3.32%, 5.50%], max 6.84%, p = 0.002. The null is not centered at
zero; the signal is the ~12.2pp excess over the null. This is a label-alignment
diagnostic, not a selective-label correction.

**Added.** `docs/flagship_architecture.md` (data flow, module contracts, audit
lifecycle, verification), paper-assets tests, and 4 additional paper-claim
checks (28 total). Full suite: **105 passed**.

**Changed.** Primary specialization surfaces use **Decision Reliability for
Financial Machine Learning (Financial ML)**. Course-record broken links were
replaced with historical notes.

**Next.** G4 — selective-label bias scoping.

---

## 2026-12-07 — Independent red-team audit and correction

**Found.** A red-team review of the reports, code, JSON artifacts, and paper
identified five material interpretation defects:

1. The G1a/G1b concentration diagnostic used the **signed** top 1%, not the
   pre-registered **absolute** top 1%. The absolute tail is 24.1% fraud and
   higher-amount (G1a), accounts for 107.2% of the net difference, and the rest
   of the population is net worse by 0.000141/application.
2. The original pre-registered G1a comparator gave **0.00%** at 1%, 2%, and 5%
   and a `killed` verdict. A1 was adopted after that null design check; the
   final 16.55% is post-design-check exploratory. A capacity-filling diagnostic
   gives 11.27%.
3. The "2-month delay" is **not identified**: the H2 split uses the same rows
   and labels under one- and two-month delays. The 17.67% is an earlier-split
   sensitivity.
4. G3's A2 oracle is post-hoc; G4's known-propensity correction is an identity.

**Changed.** Added `src/v3/correction_audit.py`,
`reports/v3/correction_audit.md`, `reports/v3/intermediate/correction_audit.json`,
`docs/red_team_audit.md`, `tests/test_correction_audit.py`, and
`paper/figures/fig_tail_decomposition.png`. Rewrote the README headline,
charter status/verdict, research-ledger rows, paper abstract/results/discussion/
threats/conclusion/appendices, claim checker, and paper assets. G5 (second
financial decision) is **deferred** until the boundary result is consolidated.
The original reports carry correction banners; the frozen arithmetic is
unchanged.

**Verification.** `pytest -q` -> **115 passed**; `ruff check` clean;
`scripts/check_paper_claims.py` -> **39 checks passed**; paper rebuilt at
**15 pages**.

**Verdict.** The 22.29% claim is **not reliable under the conjunctive R1–R7
rule**. It is a documented boundary result: a concentrated net-cost tail effect
on a frozen synthetic benchmark, under a frozen cost matrix, with a
post-design-check comparator, a non-identified delay claim, and a
known-propensity selective-label identity.

**Next.**
1. Consolidate the boundary result: publish the correction and the reliability
   profile.
2. If a fresh dataset is added later, pre-register G5 as a new experiment with
   its own comparator and delay design.
3. Do not describe the 22.29% as broad, confirmatory, delay-robust, or reliable.

---

## 2026-12-08 — Boundary-result consolidation

**Added.** [`docs/boundary_result.md`](docs/boundary_result.md): a one-page
statement of the corrected claim, the five corrections, the R1–R7 profile, what
survives, what is not claimed, the reversal conditions, and the reproduction
commands. Wired into the README and the documentation index.

**Updated.** `TODO.md` now records the consolidation as done and names the next
action: one external reader who has not seen the project. `CONTRIBUTIONS.md`
lists the correction audit. The paper remains at version 3.2.0.

**Verification.** `pytest -q` -> **115 passed**; `ruff check` clean;
`scripts/check_paper_claims.py` -> **39 checks passed**; PDF at **15 pages**.

**Next.** External read of the one-page boundary result and the paper. G5 stays
deferred under D7; no new scope until the boundary result is externally legible.
