# Decisions

> Material, hard-to-reverse decisions for this repository. Each entry states the
> options, the decision, the assumptions, and the condition that would reverse
> it. Results belong in reports; decisions belong here.

---

## D1 — Reposition the repository as the research layer of "Decision Reliability for Financial ML"

> **Status note (2026-12-05):** D4 later designated this repository the
> **flagship project**. The "research layer" wording below is historical; the
> current public surface is the flagship README and the research ledger. The
> repository is not archived; `ARCHIVE.md` records the V1/V2 course origin.

**Date:** 2026-12-04  
**Status:** Accepted  
**Owner:** Ken Ira Lacson Talingting

**Context.** The course project was submitted and is preserved. The repository
was archived as `v2.1.0` on 2026-11-19 after the construct correction (BAF is
account-opening, not transaction data). `onboarding-audit` is a separate applied
product. The strongest material in this repository is its own correction: the
headline falls from 57.91% to 22.29% when the baseline is made fair.

**Options.**

| Option | What it means | Why not |
|---|---|---|
| A. Leave as archive | Keep v2.1.0 as the final state | Abandons the correction as a research asset |
| B. Rewrite as a product | Build an app like `onboarding-audit` | Duplicates the product; loses the research identity |
| C. Add a research layer | Preserve the course record; add definitions, an audit protocol, and a bounded agenda | **Chosen** |

**Decision.** Adopt option C. The repository becomes the research and
measurement layer of the specialization. The submitted paper, frozen split,
cost matrix, and V1/V2/V2.1 results are preserved as evidence, not rewritten.

**Consequences.**
- New claims must pass the R1–R7 audit in
  [`docs/decision_reliability_charter.md`](docs/decision_reliability_charter.md).
- The first authorized experiment is G1: re-run the capacity and delay stress
  tests against the fair cost-optimal baseline.
- The public surface must distinguish the course record from the specialization
  track before new analysis is promoted.
- No production, GCash, or external-validity claim is permitted.

**Assumptions.**
- The course artifact is submitted and should not be silently revised.
- `onboarding-audit` remains a separate product.
- The BAF construct correction is accepted.

**Review.** 2026-12-10 (charter and public surface), 2026-12-31 (G1).

**Reversal.** If G1 collapses the fair-baseline advantage below the
pre-registered threshold, the thesis narrows to a boundary result. If the owner's
goals shift to product work, this repository stays a research case study and the
product remains `onboarding-audit`.

---

## D2 — Preserve the submitted course paper; add a specialization note

**Date:** 2026-12-04  
**Status:** Accepted

**Context.** `paper/paper_imrad.md` is the submitted course artifact. It still
uses transaction wording that `ARCHIVE.md` supersedes. Rewriting it would erase
the record of what was submitted and create an inconsistency with the graded
version.

**Decision.** Preserve `paper/paper_imrad.md` as the course record. Any
specialization paper is a new file (working title:
`paper/decision_reliability_note.md`) that cites the course paper as the V1/V2
record and leads with the fair-baseline correction.

**Consequences.**
- The README must label the course paper and the specialization note
  separately.
- The specialization note must not silently reuse the 57.91% headline.
- The course paper's transaction wording is labeled "superseded by
  `ARCHIVE.md`," not edited away.

**Review.** When the specialization note is drafted (target 2027-02-15).

**Reversal.** If the course artifact is not actually submitted or graded, the
owner may choose to correct it in place instead.

---

## D3 — Adopt R1–R7 and freeze G1 as the first specialization experiment

**Date:** 2026-12-04  
**Status:** Accepted

**Context.** The charter defined seven audit gates and a first experiment (G1:
re-run the capacity and delay stress tests against the fair cost-optimal
baseline). The owner approved the recommended path.

**Decision.** Adopt R1–R7 as the audit vocabulary. Freeze
[`docs/specialization/G1_fair_baseline_preregistration.md`](docs/specialization/G1_fair_baseline_preregistration.md)
before execution. G1a (capacity at K = 2%) is confirmatory; G1b (2-month delay)
is conditional on G1a surviving; G1c (frozen V2.1 baseline under capacity) is
supporting; G1d is a reproduction check.

**Consequences.**
- No G1 test result may be inspected before the pre-registration is committed.
- The capacity-aware fair baseline is the primary comparator; the frozen V2.1
  baseline and LGBM + 0.5 are supporting/comparison only.
- A pass at K = 5% or 10% cannot rescue a failure at K = 2%.
- The result is a pre-registered re-analysis of a used test window, not an
  independent confirmation.
- The README headline does not change until the G1 report and claim ledger are
  written.

**Review.** 2026-12-31 (G1a report), 2027-01-20 (G2).

**Reversal.** If the capacity-aware baseline tuning is degenerate or the
pre-run reproduction checks fail, G1 is inconclusive and the code is fixed
before execution. If G1a is killed, the thesis narrows to a capacity boundary;
G1b is not run.

---

## D4 — Designate this repository the flagship project of Decision Reliability for Financial ML

**Date:** 2026-12-04  
**Status:** Accepted  
**Owner:** Ken Ira Lacson Talingting

**Context.** The specialization is Decision Reliability for Financial ML. The
repository already contains the V1/V2/V2.1 case study, the R1–R7 audit, and the
frozen G1 experiment. `onboarding-audit` is a separate applied product for the
portfolio.

**Decision.** This repository is the **flagship project** of the specialization.
It owns the definition, the audit protocol, the case study, the claim ledger,
and the research line. `onboarding-audit` remains a separate applied product and
does not replace or subsume the flagship.

**Consequences.**
- The public README leads with the flagship identity and the fair-baseline
  result, then labels the submitted course record below it.
- The charter is titled and scoped as the flagship charter.
- New work is prioritized by its contribution to the flagship research line
  (R1–R7 and G1–G6), not by product features.
- The two repositories share method but do not share claims; neither claims the
  other's work.

**Review.** 2026-12-31 (G1a), 2027-02-15 (specialization note).

**Reversal.** If the owner later decides the flagship should be a different
repository, this decision is superseded by a new entry; the research artifacts
remain valid.

---

## D5 — Amend G1's comparator capacity rule (A1) and discard the first design check

**Date:** 2026-12-04  
**Status:** Accepted

**Context.** The first G1 design-check run applied the policy's argmin-savings
rule to the two-threshold baseline. The tuner selected a band covering
**272,998 of 278,627** validation rows and produced a validation cost equal to
`K × review_cost`; on the test window its cost equaled the policy's at 1%, 2%,
and 5% capacity. The baseline was no longer a threshold rule: the overflow rule
could block high-risk rows while review slots went to low-risk rows.

**Decision.** Amend G1 with **A1**: the baseline capacity rule is
**highest-`p` K rows in the review band, overflow approved**. The policy keeps
the H1 savings rule unchanged. Discard the first design-check output; preserve
it under `reports/v3/` for audit, but do not use its numbers as a result.

**Consequences.**
- The pre-registration records A1 before the final confirmatory run.
- The 44.25% H1 reproduction check still applies because the policy rule is
  unchanged.
- The final report must show the amendment and the discarded design check.
- No claim is made from the first run; it was a construct-validity failure, not
  a finding.

**Review.** 2026-12-31 (final G1a report).

**Reversal.** If the amended comparator is still degenerate (e.g., selects a
near-all-row band or a no-review rule), report G1 as inconclusive and redesign
the comparator rather than forcing a verdict.

---

## D6 — Adopt the red-team correction and downgrade the headline to a boundary result

**Date:** 2026-12-07  
**Status:** Accepted  
**Owner:** Ken Ira Lacson Talingting

**Context.** An independent red-team audit found that the project's own
headline used the signed top 1% instead of the pre-registered absolute top 1%,
that the A1 comparator was adopted after the original pre-registered comparator
gave a 0.00% advantage, that the "2-month delay" is not identified, that G3's
A2 oracle is post-hoc, and that G4's known-propensity recovery is an identity.
The frozen arithmetic is correct; the interpretation is not.

**Options.**

| Option | What it means | Why not |
|---|---|---|
| A. Keep the headline and add caveats | Preserve the 22.29% / 16.55% framing | The absolute-tail reversal and the post-null comparator are material; caveats do not fix the claim |
| B. Recompute only the tail | Fix the signed/absolute denominator | Leaves the comparator, delay, A2, and G4 defects unaddressed |
| C. Adopt the full correction | Correct the tail, comparator, delay, oracle, and selective-label interpretation; downgrade the verdict | **Chosen** |

**Decision.** Adopt option C. The frozen arithmetic is preserved. The corrected
claim is a **concentrated net-cost tail effect** on a frozen benchmark; the
22.29% claim is **not reliable under the conjunctive R1–R7 rule**. G1a is
post-design-check exploratory (16.55% A1; 0.00% original; 11.27% capacity-filling
diagnostic). G1b is an earlier-split sensitivity; delay is not identified. G3
reports both oracles. G4 reports the worst corrected estimator and labels the
known-propensity result an identity.

**Consequences.**
- README, charter, research ledger, paper, and claim checker change.
- G5 is deferred until the boundary result is consolidated.
- No new claim may use "broad-based," "confirmatory," "delay-robust," or
  "reliable" without the correction.

**Review.** 2027-01-31 (boundary-result consolidation), 2027-02-28 (G5 decision).

**Reversal.** If a fresh, pre-registered experiment with a capacity-matched
comparator, a real delay manipulation, and a positive out-of-tail net produces
a reliable result, the claim can be reopened as a new study. It does not
retroactively repair the current one.

---

## D7 — Defer G5 until the boundary result is consolidated

**Date:** 2026-12-07  
**Status:** Accepted

**Context.** The charter identifies G5 (a second financial decision) as the next
external-validity experiment. The correction audit establishes that the current
result is a boundary result, and the charter's kill rule says to consolidate a
boundary result before adding scope. A second dataset was assessed (PaySim) but
its late-period activity collapse creates a different construct problem.

**Decision.** Defer G5. Consolidate the corrected G1–G4 result, the reliability
profile, and the paper first. If G5 is started later, it is a new experiment with
its own pre-registration, comparator, and delay design.

**Consequences.**
- No external-validity claim in the current paper.
- The PaySim feasibility audit is not a result and is not reported as one.
- The project remains a single-benchmark case study.

**Review.** 2027-02-28.

**Reversal.** If a suitable second dataset with a stable decision population and
a real time index is available, and the boundary result is published, G5 may be
pre-registered as a new study.
