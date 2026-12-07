# Flagship Architecture

> **Status:** As-built architecture for the flagship Decision Reliability for
> Financial ML project.
> **Date:** 2026-12-05
> **Scope:** The research and measurement layer. The Streamlit app is a demo;
> the product is a separate repository (`onboarding-audit`).

---

## 1. Design principle

The project has one decision pipeline, one reliability protocol, one claim
ledger, and one paper. The classifier is an input; the policy is the object of
study; the audit is the evidence. Every experiment must trace to a
pre-registration, a result artifact, a report, a ledger row, and a paper claim.

The architecture is deliberately small. It is not an MLOps platform. It exists
to make a decision claim auditable and reproducible.

---

## 2. Data flow

```text
data/original/Base.csv
        |
        v
src/data/load.py -> src/data/simulate_delay.py -> src/data/split.py
        |
        +--> train / validation / test / censored
        |
        v
src/models/preprocess.py -> src/models/train_compare.py
        |
        +--> selected classifier + preprocessing
        |
        v
src/models/score.py -> data/processed/scored_test.parquet
        |
        v
src/policy/decide.py  (argmin expected cost)
src/policy/decide_capacity.py  (K-review override)
        |
        +--> policy actions
        |
        v
src/evaluation/backtest.py  (realized cost)
src/evaluation/baselines.py (fair thresholds)
        |
        v
src/v3/g1_capacity.py   -> reports/v3/intermediate/g1a_capacity.json
src/v3/g1a_null.py     -> reports/v3/intermediate/g1a_null.json
src/v3/g1b_delay.py    -> reports/v3/intermediate/g1b_delay.json
src/v3/g2_temporal.py  -> reports/v3/intermediate/g2_temporal.json
src/v3/g3_cost_frontier.py -> reports/v3/intermediate/g3_cost_frontier.json
src/v3/g4_selective_labels.py -> reports/v3/intermediate/g4_selective_labels.json
src/v3/correction_audit.py -> reports/v3/intermediate/correction_audit.json
        |
        v
reports/v3/*.md  ->  docs/research_ledger.md  ->  paper/paper_imrad.md
                                                    |
                                                    v
                                        scripts/check_paper_claims.py
```

The paper is a claim surface, not a separate source of truth. The JSON and the
reports are the evidence; the paper must match them.

---

## 3. Module map

| Path | Responsibility | Contract |
|---|---|---|
| `src/data/` | Load, simulate delay, chronological split | No shuffling; censored rows counted |
| `src/models/` | Preprocess, tune, select, score | Preprocessing fit on training only; calibration gate |
| `src/policy/decide.py` | Argmin expected cost | Source of truth for actions |
| `src/policy/decide_capacity.py` | Capacity override | Savings ranking; overflow to cheaper non-review action |
| `src/evaluation/backtest.py` | Realized cost | Same cost matrix as policy |
| `src/evaluation/baselines.py` | Fair threshold baselines | Tuned on validation only |
| `src/v3/g1_capacity.py` | G1a capacity audit | Pre-registered; A1 comparator rule |
| `src/v3/g1a_null.py` | Post-hoc label-permutation null | Fixed actions; within-month label shuffle |
| `src/v3/g1b_delay.py` | G1b earlier-split sensitivity | H2 split; delay not identified; reproduction checks before comparison |
| `src/v3/g2_temporal.py` | Temporal-dependence audit | Circular block bootstrap; permutation null |
| `src/v3/g3_cost_frontier.py` | Cost-misspecification frontier | Fixed-rule and re-optimized grids; capacity-matched oracle (post-hoc A2) |
| `src/v3/g4_selective_labels.py` | Selective-label scoping | Known propensities; naive/IPW/AIPW against full-label truth; correction uses worst-of |
| `src/v3/correction_audit.py` | Red-team correction audit | Absolute vs signed tail; original comparator; delay identity; capacity-filling diagnostic |
| `reports/v3/` | Evidence artifacts | JSON is machine-readable; Markdown is interpretable |
| `docs/specialization/` | Frozen pre-registrations | Committed before execution; amendments dated |
| `docs/research_ledger.md` | One row per study | Design, baseline, validity, result, decision, limits |
| `paper/` | Research paper | Markdown source; figures from JSON; claims checker |
| `scripts/check_paper_claims.py` | Paper-vs-JSON guard | Fails on drift |
| `scripts/make_paper_figures.py` | Paper figures | Reads JSON, no hand-typed data |
| `scripts/build_paper.py` | HTML rendering | Standalone, print-friendly |
| `scripts/build_paper_typst.py` | Typeset PDF | Typst template; Times New Roman; A4 |

---

## 4. Artifact contracts

**Pre-registration.** Every confirmatory audit names the hypothesis, primary
endpoint, comparator, split, cost matrix, grid, interval, kill criterion, and
verdict rule before execution. Amendments are dated before the affected run and
recorded in the ledger.

**Result JSON.** Every result records the experiment, test rows, split, cost
matrix, seeds, bootstrap count, comparator definitions, per-cell results,
verdict, and code commit. A result without this metadata is not evidence.

**Report.** Every report states the verdict, the pre-run checks, the primary
endpoint, the counter-metrics, the limitations, and the claim-ledger update.
The report does not lead with an inflated comparison.

**Ledger.** Every study has one row with question, estimand, competing
hypothesis, design, identification, data version, split, baseline, metrics,
tests, result, decision, and limits. The ledger labels claims Observed,
Derived, Inferred, or Assumed.

**Paper.** Every number in the paper appears in a result JSON and is checked by
`scripts/check_paper_claims.py`. The paper labels exploratory re-analyses as
exploratory and states what is not identified.

---

## 5. Audit lifecycle

1. **Question and estimand.** Name the decision, unit, time window, label,
   costs, smallest effect, and value of information.
2. **Competing hypotheses.** Write at least two; state what would falsify the
   main one.
3. **Pre-register.** Freeze the design, baseline, metrics, and verdict rule.
4. **Implement.** Reuse frozen artifacts; add only the code the audit needs.
5. **Pre-run checks.** Reproduce the reference result exactly; stop on failure.
6. **Run.** Evaluate the pre-registered grid or test; no test-window tuning.
7. **Report.** Write the verdict, intervals, counter-metrics, and limits.
8. **Ledger.** Add the row; label evidence and update the claim.
9. **Paper.** Update the paper only after the report; run the claims checker.
10. **Commit.** Record the code commit and clean metadata.

---

## 6. Verification

```bash
pytest -q                              # 111 tests
ruff check src/v3 scripts tests
python scripts/check_paper_claims.py   # 33 paper-claim checks
python scripts/make_paper_figures.py
python scripts/build_paper.py
python scripts/build_paper_typst.py
```

The paper-assets tests run the claims checker and verify the HTML and typeset
PDF contain the expected tables, figures, and metadata. A paper that drifts
from the JSON fails the suite.

---

## 7. Failure modes and guards

| Failure mode | Guard |
|---|---|
| Wrong decision unit | R1 construct table; `ARCHIVE.md` correction |
| Treating censored labels as negatives | Censored rows counted and excluded |
| Temporal leakage | Chronological split; preprocessing fit on train |
| Uncalibrated probability | ECE gate on validation |
| Weak baseline | Fair cost-optimal baseline; strongest fair comparator |
| Unlimited review | Capacity-aware policy and baseline |
| Test-window tuning | Frozen test; pre-registration; no test tuning |
| Comparator degeneracy | A1: baseline capacity rule preserves threshold structure |
| Oracle/capacity conflation | A2: capacity-matched oracle |
| Overstated interval | Block bootstrap; permutation null; month diagnostic |
| Label-alignment artifact | G1a label-permutation null |
| Cost-matrix assumption | Joint cost frontier; fixed vs re-optimized rules |
| Paper drift | `check_paper_claims.py`; paper-assets tests |
| Hidden negative result | Ledger rows for killed/non-findings |
| Overclaiming | Claim ledger; exploratory labels; threats to validity |

---

## 8. Extension points

- **G4 — selective labels.** Add a propensity model and an inverse-propensity
  or doubly robust estimator; pre-register the observation mechanism.
- **G5 — external validity.** Replicate the audit on a second financial
  decision; do not reuse the BAF test window.
- **G6 — construct checklist.** Turn the R1 construct table into a reusable
  template for account opening, credit, AML, and collections.
- **New audit template.** Copy the pre-registration structure in
  `docs/specialization/`; add a JSON/report; update the ledger; update the
  paper and claims checker; run the full verification.

---

## 9. What this architecture is not

It is not a production fraud system, a model registry, a feature store, a
streaming service, or a compliance certification. It is a research and
measurement architecture for decision reliability. The app is a demo; the paper
is the argument; the JSON and ledger are the evidence.
