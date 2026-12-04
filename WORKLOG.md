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
