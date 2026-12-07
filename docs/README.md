# Documentation Index

This is the documentation index for the flagship **Decision Reliability for
Financial ML** project. Start with the Flagship reading order. The
Reviewer/Instructor and Paper Team orders are the preserved course record.

> Superseded and historical documents are in `docs/archive/`. The submitted
> course record is preserved at [`../COURSE_RECORD.md`](../COURSE_RECORD.md).
>
> **Architecture:** [`flagship_architecture.md`](flagship_architecture.md) —
> data flow, module contracts, audit lifecycle, and verification.

---

## Reading Order — Flagship (start here)

**One-page boundary result:** [`boundary_result.md`](boundary_result.md) — the
corrected claim, the five corrections, the R1–R7 profile, and the reversal
conditions.

1. [`decision_reliability_charter.md`](decision_reliability_charter.md) — definition, R1–R7 audit, evidence map, and the next experiment
2. [`research_ledger.md`](research_ledger.md) — protocol audit trail for every study
3. [`specialization/G1_fair_baseline_preregistration.md`](specialization/G1_fair_baseline_preregistration.md) — the frozen G1 design and Amendment A1
4. [`specialization/G2_temporal_dependence_preregistration.md`](specialization/G2_temporal_dependence_preregistration.md) — the frozen G2 dependence audit
5. [`specialization/G3_cost_frontier_preregistration.md`](specialization/G3_cost_frontier_preregistration.md) — the frozen G3 cost frontier
6. [`specialization/G4_selective_labels_preregistration.md`](specialization/G4_selective_labels_preregistration.md) — the frozen G4 selective-label scoping
7. [`../reports/v3/g1_fair_baseline_stress.md`](../reports/v3/g1_fair_baseline_stress.md) — G1a capacity result
8. [`../reports/v3/g1b_delay.md`](../reports/v3/g1b_delay.md) — G1b earlier-split sensitivity (delay not identified)
9. [`../reports/v3/g2_temporal_dependence.md`](../reports/v3/g2_temporal_dependence.md) — G2 dependence audit
10. [`../reports/v3/g3_cost_frontier.md`](../reports/v3/g3_cost_frontier.md) — G3 cost frontier
11. [`../reports/v3/g4_selective_labels.md`](../reports/v3/g4_selective_labels.md) — G4 selective-label scoping
12. [`red_team_audit.md`](red_team_audit.md) — independent red-team findings and disposition
13. [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md) — tail, comparator, and delay correction
14. [`../ARCHIVE.md`](../ARCHIVE.md) — the account-opening construct correction
15. [`../reports/ablation.md`](../reports/ablation.md) — the fair-baseline correction
16. [`../reports/v2_falsification.md`](../reports/v2_falsification.md) — the stress-test audit trail
17. [`../COURSE_RECORD.md`](../COURSE_RECORD.md) — the submitted course record, preserved
18. [`../paper/paper_imrad.md`](../paper/paper_imrad.md) — the flagship research paper
19. [`../paper/paper.pdf`](../paper/paper.pdf) — the ready-to-read paper PDF

---

## Reading Order — Reviewer / Instructor (course record)

The four docs that define what the course project claims and how it is
measured. Read in this order.

1. [`problem_framing.md`](problem_framing.md) — what problem this solves and why it exists
2. [`evaluation_protocol.md`](evaluation_protocol.md) §1–4 — what claims are allowed
3. [`../reports/decision_backtest.md`](../reports/decision_backtest.md) — the result
4. [`decision_policy.md`](decision_policy.md) §5–6 — how a score becomes an action

Everything else is depth. Stop after those four if you only have 30 minutes.

---

## Reading Order — Paper Team (course record)

Four files in [`paper/`](paper/). Open them in this order.

1. [`paper/paper_blueprint.md`](paper/paper_blueprint.md) — IEEE section map
2. [`paper/reference_sheet.md`](paper/reference_sheet.md) — every number and claim, one page
3. [`paper/introduction_draft.md`](paper/introduction_draft.md) — Section 1 skeleton
4. [`paper/abstract_and_index_terms.md`](paper/abstract_and_index_terms.md) — copy-paste ready

**Rule:** if a sentence in the paper states a number, it must appear in
`reference_sheet.md` §1. If it states a claim, it must appear in §2 or §3.

---

## Reading Order — New Contributor (course record)

Understand the built system before the plan.

1. [`mvp_architecture.md`](mvp_architecture.md) — the as-built pipeline (source of truth)
2. [`data_card.md`](data_card.md) §2–5 — dataset, delay simulation, splits
3. [`decision_policy.md`](decision_policy.md) — the policy in full
4. [`evaluation_protocol.md`](evaluation_protocol.md) §7–9 — the backtest
5. [`evaluation_protocol.md`](evaluation_protocol.md) §17 — stop criteria
   and verdicts

---

## All Documents

### Foundation (source of truth)

| Document | Purpose |
|---|---|
| [`problem_framing.md`](problem_framing.md) | First-principles problem decomposition, scope, success criteria |
| [`first_principles_decomposition.md`](first_principles_decomposition.md) | Derivation behind the decision-centric framing; assumptions audit; traceability matrix |
| [`data_card.md`](data_card.md) | Dataset, schema, delay simulation, splits, leakage and bias registers |
| [`decision_policy.md`](decision_policy.md) | Actions, expected cost, threshold derivation, action log schema |
| [`evaluation_protocol.md`](evaluation_protocol.md) | Cost matrix, temporal backtest, baselines, forbidden metrics, stop criteria |

### Build and implementation

| Document | Purpose |
|---|---|
| [`mvp_architecture.md`](mvp_architecture.md) | The as-built single decision pipeline — **read this for what exists** |

### Process and plan

| Document | Purpose |
|---|---|
| [`decision_reliability_charter.md`](decision_reliability_charter.md) | Specialization charter: definition, R1–R7 audit, evidence map, V3 agenda |
| [`flagship_architecture.md`](flagship_architecture.md) | As-built architecture: data flow, module contracts, audit lifecycle, verification |
| [`research_ledger.md`](research_ledger.md) | Research-protocol audit trail: design, baseline, validity, result, decision, limits |
| [`roadmap.md`](roadmap.md) | Gated execution plan for the unified decision pipeline |
| [`TODO.md`](TODO.md) | Open work items for the current phase |

### Course record

| Document | Purpose |
|---|---|
| [`../COURSE_RECORD.md`](../COURSE_RECORD.md) | Submitted Introduction to Machine Learning final project, preserved for audit |

### Flagship paper

| Document | Purpose |
|---|---|
| [`../paper/paper_imrad.md`](../paper/paper_imrad.md) | Full flagship research paper |
| [`../paper/paper.pdf`](../paper/paper.pdf) | Typeset PDF (Typst, Times New Roman) |
| [`../paper/paper.html`](../paper/paper.html) | Standalone HTML rendering |
| [`../paper/README.md`](../paper/README.md) | Build, figures, and paper-claims checks |
| [`../paper/course/paper_imrad.md`](../paper/course/paper_imrad.md) | Submitted course paper, preserved historical version |

### Paper materials (course record)

| Document | Purpose |
|---|---|
| [`paper/paper_blueprint.md`](paper/paper_blueprint.md) | IEEE section map and length budget |
| [`paper/abstract_and_index_terms.md`](paper/abstract_and_index_terms.md) | Abstract (~200 words) and index terms |
| [`paper/introduction_draft.md`](paper/introduction_draft.md) | Section 1 prose with placeholder markers |
| [`paper/reference_sheet.md`](paper/reference_sheet.md) | Every number, claim, and forbidden claim |

---

## Reports (in `/reports`)

| Report | Contents |
|---|---|
| [`decision_backtest.md`](../reports/decision_backtest.md) | Primary deliverable: policy vs. baseline comparison, data integrity, failure analysis, stop verdict |
| [`model_comparison.md`](../reports/model_comparison.md) | Supporting: classifier comparison as policy inputs, selection justification, final test results |
| [`sensitivity.md`](../reports/sensitivity.md) | Full cost sensitivity table across the 2× sweep |
| [`bootstrap.md`](../reports/bootstrap.md) | 95% confidence intervals on cost per transaction |

---

## Document Status Key

- **Source of truth** — describes what currently exists; if it disagrees with code, the code is wrong.
- **Specification** — describes what should exist post-MVP; not yet built.
- **Superseded** — kept for context; a newer document replaces it. Archived under `docs/archive/`.
- **Historical** — session log; preserves the state at a moment in time. Archived under `docs/archive/daily_log/`.

If two documents disagree and neither is marked superseded, the evaluation
protocol wins and the other document is updated. See
[`decision_policy.md`](decision_policy.md) §13.

---

## Repository Root

- [`../README.md`](../README.md) — project overview and reproduce commands
- [`../reports/`](../reports/) — evaluation outputs
- [`../src/`](../src/) — pipeline source
- [`../tests/`](../tests/) — unit tests for the policy and cost matrix

---

## Archive

Superseded and historical documents are in [`archive/`](archive/):

- [`archive/architecture.md`](archive/architecture.md) — Week 1 MVP specification; superseded by `mvp_architecture.md` and the v1.0 foundation documents
- [`archive/mvp_2_weeks.md`](archive/mvp_2_weeks.md) — original 2-week plan; superseded by `mvp_architecture.md`
- [`archive/daily_log/`](archive/daily_log/) — session-by-session build record

None of these are part of the current project definition. They are kept
for audit.