# Decision Reliability for Financial Machine Learning (Financial ML)

**Flagship project — delayed-label fraud decisioning case study**

This is the flagship research project for the **Decision Reliability for
Financial Machine Learning (Financial ML)** specialization. It asks when a
financial ML decision claim should be believed, using a cost-sensitive
**account-opening** fraud policy on the Bank Account Fraud (BAF) dataset as the
case study.

**Signature finding.** Against the best fair cost-optimal baseline, the policy
reduces cost by **22.29%** (95% CI [19.71%, 24.95%]). The original V1 headline
of **57.91%** versus a 0.5 cut-off is disclosed as inflated. At a realistic
**2% review capacity**, the advantage over a capacity-aware fair baseline is
**16.55%** (95% CI [14.09%, 19.10%]); on a **2-month delay** split it is
**17.67%** (95% CI [15.10%, 20.14%]). Both results are **tail-driven** (top 1%
of rows = 99.0% / 97.2% of the positive difference) and both are **exploratory
re-analyses**, because the test windows were already used. **G2** finds the
G1a interval adequate for **within-month** dependence; between-month dependence
is not identified from two months. **G3** finds the fixed policy beats the
baseline in **100%** of the joint cost grid, but it is **cost-sensitive** (worst
capacity-matched regret 22.51%); the re-optimized rule class wins 100% of its
cells. **G4** finds the naive selective-label estimate optimistic by
**1.96–6.58pp**; IPW and AIPW recover the full-label truth when propensities are
known, but a real review queue is not established. They are concentrated
net-cost reductions, not broad-based improvements.

**Current status (2026-12-05).**
- The R1–R7 audit protocol and the research ledger are adopted.
- **G1a and G1b executed:** both survived at 2% capacity, both tail-driven,
  both exploratory re-analyses.
- **G2 completed:** row adequate within month; between-month not identified.
- **G3 completed:** conditional; 100% win rate, 22.51% worst capacity-matched
  regret; re-optimized rule class robust.
- **G4 completed:** selection-correctable under known propensities; naive
  estimates optimistic by 1.96–6.58pp; real-queue validity not established.
  **G5** (second financial decision) is next.
- The current 22.29% claim is **partially reliable**: R3–R5 pass with caveats;
  R1 is corrected in `ARCHIVE.md`; R2, R6, and R7 are partial.

**Flagship paper:** [`paper/paper_imrad.md`](paper/paper_imrad.md) — the full
research paper. A ready-to-read PDF is at [`paper/paper.pdf`](paper/paper.pdf);
the standalone HTML is at [`paper/paper.html`](paper/paper.html). Build
instructions are in [`paper/README.md`](paper/README.md).

**Architecture:** [`docs/flagship_architecture.md`](docs/flagship_architecture.md)
— data flow, module contracts, audit lifecycle, and verification.

**Start here**
1. [`docs/decision_reliability_charter.md`](docs/decision_reliability_charter.md) — definition, R1–R7, evidence map, agenda.
2. [`docs/research_ledger.md`](docs/research_ledger.md) — protocol audit trail for every study.
3. [`docs/specialization/G1_fair_baseline_preregistration.md`](docs/specialization/G1_fair_baseline_preregistration.md) — the frozen G1 design and Amendment A1.
4. [`docs/specialization/G2_temporal_dependence_preregistration.md`](docs/specialization/G2_temporal_dependence_preregistration.md) — the frozen G2 dependence audit.
5. [`docs/specialization/G3_cost_frontier_preregistration.md`](docs/specialization/G3_cost_frontier_preregistration.md) — the frozen G3 cost frontier.
6. [`docs/specialization/G4_selective_labels_preregistration.md`](docs/specialization/G4_selective_labels_preregistration.md) — the frozen G4 selective-label scoping.
7. [`reports/v3/g1_fair_baseline_stress.md`](reports/v3/g1_fair_baseline_stress.md) — G1a: 16.55% at 2% capacity, tail-driven.
8. [`reports/v3/g1b_delay.md`](reports/v3/g1b_delay.md) — G1b: 17.67% at 2-month delay, tail-driven.
9. [`reports/v3/g2_temporal_dependence.md`](reports/v3/g2_temporal_dependence.md) — G2: row adequate within month.
10. [`reports/v3/g3_cost_frontier.md`](reports/v3/g3_cost_frontier.md) — G3: conditional; rule class robust.
11. [`reports/v3/g4_selective_labels.md`](reports/v3/g4_selective_labels.md) — G4: selective-label scoping; correctable under known propensities.
12. [`reports/ablation.md`](reports/ablation.md) — the fair-baseline correction.
13. [`reports/v2_falsification.md`](reports/v2_falsification.md) — the stress-test audit trail.
14. [`ARCHIVE.md`](ARCHIVE.md) — the account-opening construct correction.
15. [`COURSE_RECORD.md`](COURSE_RECORD.md) — the submitted course record, preserved.

**What this is not.** Not a production fraud system, not a claim about GCash or
any bank's data, and not a validated benchmark. BAF is a public synthetic
account-opening benchmark; the cost matrix is an assumption.

---

## The reliability protocol (R1–R7)

A decision claim is audited across seven gates. The full definitions, evidence
map, and claim ledger are in the
[charter](docs/decision_reliability_charter.md).

| Gate | Core question |
|---|---|
| **R1 Construct** | Does the decision unit match the data? BAF is account-opening, not transaction authorization. |
| **R2 Labels** | Are labels delayed, censored, selective, or noisy? |
| **R3 Time** | Are features point-in-time and is the split chronological? |
| **R4 Probability** | Is `p` calibrated where the policy uses it? |
| **R5 Decision** | Are actions, costs, and review capacity explicit and stress-tested? |
| **R6 Stress** | Does the advantage survive capacity, delay, drift, retraining, and subgroups? |
| **R7 Evidence** | Is the baseline the strongest fair one, and is the interval appropriate? |

A claim is reliable only if all seven gates pass. The project's own history is
the best example: V1 passed its operational checks and still overstated the
result by more than half because the baseline was weak.

## What the audit found

| Study | Design | Result | Status |
|---|---|---|---|
| V2.1 fair baseline | Frozen V1 test; validation-tuned fair thresholds | **22.29%** [19.71%, 24.95%] vs the best fair baseline | Measured; post-hoc; reused test window |
| G1a capacity | 2% review capacity; capacity-aware fair baseline | **16.55%** [14.09%, 19.10%] | Survived; tail-driven (99.0%); exploratory |
| G1b delay | 2-month split; capacity-aware fair baseline | **17.67%** [15.10%, 20.14%] | Survived; tail-driven (97.2%); different split; exploratory |
| G2 dependence | Within-month circular block bootstrap; permutation null | Row CI stands within month; widest block CI [14.13%, 19.03%] | Row adequate within month; between-month not identified |
| G3 cost frontier | 125-cell fixed-rule grid; 27-cell re-optimized grid | 100% win vs baseline; worst capacity-matched regret **22.51%** | Conditional; rule class robust; fixed deployment cost-sensitive |
| G4 selective labels | 4 observation scenarios × 100 replicates; known propensities; naive vs IPW/AIPW | Naive optimistic **1.96–6.58pp**; best corrected bias **0.98%** | Correctable under known propensities; real-queue validity not established |

All G1–G4 results are **exploratory re-analyses** on used test windows. They are
not independent out-of-sample confirmations.

## What is reliable — and what is not

**Supported by the evidence.**

- The fair-baseline correction is real: the defensible unconstrained result is
  **22.29%**, not 57.91%.
- G1a and G1b survive their stated regimes, but the advantage is concentrated
  in a small share of high-cost applications.
- G3 shows the **rule class** beats the simple baseline across the joint cost
  grid when both are re-optimized.
- G4 shows the **direction and size** of selective-label bias: ignoring
  observation overstates the advantage, and known propensities recover it in
  simulation.

**Not claimed.**

- Independent confirmation, production readiness, or external validity.
- A broad-based average-case improvement; the result is tail-driven.
- Between-month dependence control; only within-month dependence is audited.
- Selective-label validity in a **real** review queue; G4 is a simulation with
  known propensities.
- A cost-robust fixed deployment; the frozen policy is cost-sensitive, and the
  worst capacity-matched regret is 22.51%.
- Any claim about GCash, a specific bank, or proprietary data.

## Reproduce

```bash
python -m src.pipeline                     # course pipeline
python -m src.v3.g1_capacity --run         # G1a capacity audit
python -m src.v3.g1a_null                 # post-hoc label-permutation null
python -m src.v3.g1b_delay --run           # G1b 2-month delay audit
python -m src.v3.g2_temporal --run         # G2 dependence audit
python -m src.v3.g3_cost_frontier --run    # G3 cost frontier
python -m src.v3.g4_selective_labels        # G4 selective-label scoping
pytest -q                                  # 108 passed
python scripts/check_paper_claims.py       # paper-vs-JSON consistency
python scripts/make_paper_figures.py       # paper figures
python scripts/build_paper.py              # standalone HTML
python scripts/build_paper_typst.py        # typeset PDF (Typst, Times New Roman)
```

**Python 3.11 is required.** The pipeline uses a fixed seed (`42`), a frozen
cost matrix (`configs/costs.yaml`), and chronological splits. BAF raw data is
not committed; place `Base.csv` under `data/original/` before running the
pipeline. G1b re-runs the H2 pipeline and can take several minutes.

## Repository map

```text
src/v3/                     G1a, G1b, G2, G3, G4 analyses
reports/v3/                 flagship reports and result JSON
docs/specialization/        frozen pre-registrations
docs/research_ledger.md     protocol audit trail for every study
docs/decision_reliability_charter.md
paper/                      flagship paper, figures, and preserved course paper
app/                        Streamlit decision demo
COURSE_RECORD.md            submitted course record (preserved)
ARCHIVE.md                  V1/V2 origin and construct correction
```

## Demo

The Streamlit app is a **decision demo**, not the research contribution:
https://delayed-label-fraud-decisioning-gefp9s9mbkfdyzhhvescdm.streamlit.app

It loads the saved classifier and preprocessing pipeline and shows `p_fraud` and
the routed action. The app is course-origin tooling; the flagship contribution
is the audit protocol, the fair-baseline correction, and G1–G4.

## Course origin

This flagship grew out of the **Introduction to Machine Learning** final group
project at National University Philippines (instructor: Ken Oliver Caparros).
The submitted course record is preserved at
[`COURSE_RECORD.md`](COURSE_RECORD.md); the submitted paper is preserved at
[`paper/course/paper_imrad.md`](paper/course/paper_imrad.md). The flagship
paper is [`paper/paper_imrad.md`](paper/paper_imrad.md). The course paper's
transaction wording is superseded by [`ARCHIVE.md`](ARCHIVE.md), and its 57.91%
headline is disclosed there as an inflated comparison. The flagship
continuation is this repository; `onboarding-audit` is a separate applied
product.

## Citation and license

- Citation metadata: [`CITATION.cff`](CITATION.cff)
- Code license: [`LICENSE`](LICENSE) (MIT)
- Paper: CC BY 4.0
- BAF dataset: not redistributed here; consult the original dataset license.
  If you use the results, cite the dataset authors (Jesus et al., 2022) as well.

## Non-goals

No production fraud system, no MLOps platform, no new fraud model, no LLM
wrapper, no proprietary data, no causal claim, no general cost-robustness
guarantee, and no external-validity claim. The project is a research and
measurement study.
