# Decision Reliability for Financial Machine Learning (Financial ML)

**Flagship project — delayed-label fraud decisioning case study**

This is the flagship research project for the **Decision Reliability for
Financial Machine Learning (Financial ML)** specialization. It asks when a
financial ML decision claim should be believed, using a cost-sensitive
**account-opening** fraud policy on the Bank Account Fraud (BAF) dataset as the
case study.

**Signature finding (corrected 2026-12-07).** The measured net advantage over
the best fair cost-optimal baseline is **22.29%** (95% CI [19.71%, 24.95%]) on
the frozen V1 test window. An independent red-team audit found that this is a
**concentrated tail effect, not a broad improvement**. Under the
pre-registered **absolute** top-1% definition, the top 1% of applications
accounts for **103%** of the net benefit; the other 99% are approximately flat
to slightly worse (net **-0.000064** per application). The unconstrained
absolute tail is **37.1% fraud and higher-amount**. The original G1a report's
**99.0%** figure used a **signed** top-1% denominator and described the tail as
11.1% fraud and lower-amount; the pre-registered absolute G1a tail is **24.1%
fraud and higher-amount**. At **2% review capacity**, the A1 comparator gives
**16.55%** [14.09%, 19.10%], but the **original pre-registered comparator gave
0.00%** and A1 was adopted after that null design check; a capacity-filling
diagnostic gives **11.27%**. The **"2-month delay" is not identified**: the H2
split uses the same rows and labels under one- and two-month delays, so
**17.67%** is an **earlier-split sensitivity**, not a delay result. **G2** finds
the G1a interval adequate for **within-month** dependence; between-month
dependence is not identified from two months. **G3** finds the fixed policy
beats the baseline in **100%** of the joint cost grid, but its A2
capacity-matched oracle is **post-hoc** (the original unconstrained oracle's
worst relative regret was **110.56%**; the capacity-matched figure is
**22.51%**), and the re-optimized Part B policy is the oracle by construction.
**G4** finds the naive selective-label estimate optimistic by
**1.96–6.58pp**; the known-propensity IPW/AIPW recovery is an **identity**, not
a real-queue validation. **Verdict: the 22.29% claim is not reliable under the
conjunctive R1–R7 rule.** The project is a documented boundary result, not a
production, general, or external-validity claim.

**Current status (2026-12-07).**
- The R1–R7 audit protocol and the research ledger are adopted.
- **Red-team audit completed.** The tail reversal, the post-null A1 comparator,
  and the non-identified "delay" are disclosed in
  [`docs/red_team_audit.md`](docs/red_team_audit.md) and
  [`reports/v3/correction_audit.md`](reports/v3/correction_audit.md).
- **G1a:** 16.55% under A1; 0.00% under the original comparator; 11.27% against
  a capacity-filling test-tuned diagnostic; **post-design-check exploratory**.
- **G1b:** 17.67% as an earlier-split sensitivity; **delay not identified**.
- **G2:** row adequate within month; between-month not identified.
- **G3:** conditional; A2 oracle post-hoc; fixed deployment cost-sensitive.
- **G4:** naive bias quantified; known-propensity correction is an identity;
  real-queue validity not established.
- **G5** (second financial decision) is **deferred** until the boundary result
  is consolidated, per the charter's kill rule.
- R3–R5 pass with caveats; R1 is corrected in `ARCHIVE.md`; R2, R6, and R7 are
  partial. Under the conjunctive rule, the claim is **not reliable**.

**Flagship paper:** [`paper/paper_imrad.md`](paper/paper_imrad.md) — the full
research paper. A ready-to-read PDF is at [`paper/paper.pdf`](paper/paper.pdf);
the standalone HTML is at [`paper/paper.html`](paper/paper.html). Build
instructions are in [`paper/README.md`](paper/README.md).

**Architecture:** [`docs/flagship_architecture.md`](docs/flagship_architecture.md)
— data flow, module contracts, audit lifecycle, and verification.

**Start here**

**One-page boundary result:** [`docs/boundary_result.md`](docs/boundary_result.md)
— the corrected claim, the five corrections, the R1–R7 profile, and the
reversal conditions.

1. [`docs/decision_reliability_charter.md`](docs/decision_reliability_charter.md) — definition, R1–R7, evidence map, agenda.
2. [`docs/research_ledger.md`](docs/research_ledger.md) — protocol audit trail for every study.
3. [`docs/specialization/G1_fair_baseline_preregistration.md`](docs/specialization/G1_fair_baseline_preregistration.md) — the frozen G1 design and Amendment A1.
4. [`docs/specialization/G2_temporal_dependence_preregistration.md`](docs/specialization/G2_temporal_dependence_preregistration.md) — the frozen G2 dependence audit.
5. [`docs/specialization/G3_cost_frontier_preregistration.md`](docs/specialization/G3_cost_frontier_preregistration.md) — the frozen G3 cost frontier.
6. [`docs/specialization/G4_selective_labels_preregistration.md`](docs/specialization/G4_selective_labels_preregistration.md) — the frozen G4 selective-label scoping.
7. [`reports/v3/g1_fair_baseline_stress.md`](reports/v3/g1_fair_baseline_stress.md) — G1a: 16.55% under A1; post-design-check exploratory.
8. [`reports/v3/g1b_delay.md`](reports/v3/g1b_delay.md) - G1b: 17.67% on an earlier split; delay not identified.
9. [`reports/v3/g2_temporal_dependence.md`](reports/v3/g2_temporal_dependence.md) — G2: row adequate within month.
10. [`reports/v3/g3_cost_frontier.md`](reports/v3/g3_cost_frontier.md) — G3: conditional; rule class robust.
11. [`reports/v3/g4_selective_labels.md`](reports/v3/g4_selective_labels.md) — G4: selective-label scoping; known-propensity identity.
12. [`docs/red_team_audit.md`](docs/red_team_audit.md) — independent red-team findings and disposition.
13. [`reports/v3/correction_audit.md`](reports/v3/correction_audit.md) — tail, comparator, and delay correction.
14. [`reports/ablation.md`](reports/ablation.md) — the fair-baseline correction.
15. [`reports/v2_falsification.md`](reports/v2_falsification.md) — the stress-test audit trail.
16. [`ARCHIVE.md`](ARCHIVE.md) — the account-opening construct correction.
17. [`COURSE_RECORD.md`](COURSE_RECORD.md) — the submitted course record, preserved.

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
| V2.1 fair baseline | Frozen V1 test; validation-tuned fair thresholds | **22.29%** [19.71%, 24.95%] vs the best fair baseline | Measured; post-hoc; absolute top 1% = 103% of net; rest ≈ flat/slightly worse |
| G1a capacity | 2% review capacity; capacity-aware fair baseline | **16.55%** [14.09%, 19.10%] under A1; **0.00%** under the original comparator; **11.27%** vs a capacity-filling diagnostic | Post-design-check exploratory; absolute top 1% = 107% of net; rest net worse by 0.000141/row |
| G1b earlier split | H2 split; capacity-aware fair baseline | **17.67%** [15.10%, 20.14%] | Earlier-split sensitivity; **delay not identified**; absolute top 1% = 128% of net |
| G2 dependence | Within-month circular block bootstrap; permutation null | Row CI stands within month; widest block CI [14.13%, 19.03%] | Row adequate within month; between-month not identified |
| G3 cost frontier | 125-cell fixed-rule grid; 27-cell re-optimized grid | 100% win vs baseline; worst capacity-matched regret **22.51%**; unconstrained-oracle worst **110.56%** | Conditional; A2 oracle post-hoc; fixed deployment cost-sensitive |
| G4 selective labels | 4 observation scenarios × 100 replicates; known propensities; naive vs IPW/AIPW | Naive optimistic **1.96–6.58pp**; corrected bias ≤0.19pp | Known-propensity **identity**; real-queue validity not established |

All G1–G4 results are **exploratory re-analyses** on used test windows. They are
not independent out-of-sample confirmations. The 2026-12-07 red-team audit
established that the net advantage is a **concentrated tail effect**: under the
pre-registered absolute definition, the top 1% accounts for more than 100% of
the net difference, and the other 99% are approximately flat to slightly worse.

## What is reliable — and what is not

**Supported by the evidence.**

- The fair-baseline correction is real: the defensible unconstrained mean is
  **22.29%**, not 57.91%. It is a net average, not a broad improvement.
- The absolute top-1% tail is high-fraud and higher-amount, and it accounts for
  more than 100% of the net gain. The rest of the population is approximately
  flat/slightly worse. This is a concentrated net-cost reduction.
- G1a survives the 5% rule under the A1 comparator and under a capacity-filling
  test-tuned diagnostic (11.27%), but it is **post-design-check exploratory**.
- G3 shows the fixed policy beats the fixed baseline across the joint cost grid;
  the re-optimized rule class is the oracle by construction.
- G4 quantifies the **naive** selective-label bias: ignoring observation
  overstates the advantage by 1.96–6.58pp.

**Not claimed.**

- Reliability under the conjunctive R1–R7 rule. R2, R6, and R7 are partial.
- A broad-based average-case improvement; the result is a tail effect.
- A confirmatory 2% capacity result; the A1 comparator was amended after a null
  design check.
- A two-month delay result; the delay is **not identified** from the H2 split.
- A real-queue selective-label correction; G4 is a known-propensity identity.
- Independent confirmation, production readiness, or external validity.
- A cost-robust fixed deployment; the frozen policy is cost-sensitive, and the
  worst capacity-matched regret is 22.51%.
- Any claim about GCash, a specific bank, or proprietary data.

## Reproduce

```bash
python -m src.pipeline                     # course pipeline
python -m src.v3.g1_capacity --run         # G1a capacity audit
python -m src.v3.g1a_null                 # post-hoc label-permutation null
python -m src.v3.g1b_delay --run           # G1b earlier-split check
python -m src.v3.g2_temporal --run         # G2 dependence audit
python -m src.v3.g3_cost_frontier --run    # G3 cost frontier
python -m src.v3.g4_selective_labels        # G4 selective-label scoping
python -m src.v3.correction_audit          # red-team correction audit
pytest -q                                  # 115 passed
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
src/v3/                     G1a, G1b, G2, G3, G4, correction analyses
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
is the audit protocol, the fair-baseline correction, G1–G4, and the independent
correction audit.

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

## Citation, contributions, and license

- Contributions: [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) — course phase vs
  flagship continuation.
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
