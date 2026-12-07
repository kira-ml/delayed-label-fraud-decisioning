# Changelog

## [3.2.0] — 2026-12-07

### Added
- Independent red-team audit and disposition
  (`docs/red_team_audit.md`).
- Correction audit (`src/v3/correction_audit.py`;
  `reports/v3/correction_audit.md`;
  `reports/v3/intermediate/correction_audit.json`).
- Tail-decomposition figure (`paper/figures/fig_tail_decomposition.png`) and
  unit tests (`tests/test_correction_audit.py`).

### Corrected
- The headline tail diagnostic used the **signed** top 1%, not the
  pre-registered **absolute** top 1%. The absolute tail is 24.1% fraud and
  higher-amount (G1a), accounts for 107.2% of the net difference, and the rest
  of the population is net worse by 0.000141/application.
- G1a's original pre-registered comparator gave **0.00%** at 1%, 2%, and 5%;
  A1 was adopted after that null design check. G1a is post-design-check
  exploratory, not confirmatory. A capacity-filling diagnostic gives 11.27%.
- G1b is an **earlier-split sensitivity**, not a two-month delay test; the same
  rows and labels are used under both delays.
- G3's A2 oracle is **post-hoc**; the unconstrained oracle's worst regret is
  110.56% and the capacity-matched figure is 22.51%.
- G4's known-propensity IPW/AIPW recovery is an **identity**; the worst
  corrected relative bias is 1.15%, and real-queue validity is not established.
- The 22.29% claim is **not reliable under the conjunctive R1–R7 rule**; it is
  a documented boundary result.

### Changed
- README, charter, research ledger, paper, claim checker, and paper assets
  updated to the corrected interpretation. G5 is deferred until the boundary
  result is consolidated.

## [3.1.0] — 2026-12-05

### Added
- G4 selective-label bias scoping (`src/v3/g4_selective_labels.py`;
  `reports/v3/g4_selective_labels.md`): naive observed-only estimates are
  optimistic by 1.96–6.58pp; IPW/AIPW recover the full-label truth under known
  propensities; maximum best-corrected relative bias 0.98%.
- PDF build (`paper/paper.pdf`) and Typst source (`paper/paper.typ`,
  `scripts/build_paper_typst.py`).

### Changed
- Paper and citation updated to version 3.1.0 with the G4 result and
  selective-label caveat.
- Paper retitled and rebuilt as a typeset Typst PDF: Times New Roman, A4,
  two-level section hierarchy, booktabs tables, numbered equations, figures,
  and a structured reference list. The Markdown and HTML remain available.

## [3.0.0] — 2026-12-05

### Added
- Flagship charter and R1–R7 audit protocol
  (`docs/decision_reliability_charter.md`).
- Research ledger with design, baseline, validity, result, decision, and limits
  for every study (`docs/research_ledger.md`).
- G1a capacity fair-baseline audit (`src/v3/g1_capacity.py`;
  `reports/v3/g1_fair_baseline_stress.md`).
- G1a post-hoc label-permutation null (`src/v3/g1a_null.py`;
  `reports/v3/g1a_null_test.md`).
- Flagship architecture (`docs/flagship_architecture.md`).
- G1b 2-month delay fair-baseline audit (`src/v3/g1b_delay.py`;
  `reports/v3/g1b_delay.md`).
- G2 temporal-dependence audit (`src/v3/g2_temporal.py`;
  `reports/v3/g2_temporal_dependence.md`).
- G3 cost-misspecification frontier (`src/v3/g3_cost_frontier.py`;
  `reports/v3/g3_cost_frontier.md`).
- Frozen pre-registrations for G1, G2, and G3
  (`docs/specialization/`).
- MIT `LICENSE` and `CITATION.cff`.
- `COURSE_RECORD.md`, preserving the submitted course record.
- Flagship research paper (`paper/paper_imrad.md`), standalone HTML
  (`paper/paper.html`), and figures (`paper/figures/`).
- Paper reproducibility tooling: `scripts/make_paper_figures.py`,
  `scripts/build_paper.py`, and `scripts/check_paper_claims.py`.
- `paper/course/`, preserving the submitted course paper and drafts.

### Changed
- `README.md` is now the flagship Decision Reliability for Financial ML
  surface, not a course-first README.
- `ARCHIVE.md` reframed: the V1/V2 artifact is preserved, but the repository is
  not archived and is not replaced by `onboarding-audit`.
- `PRODUCT.md` and `STRATEGIC_TODO.md` labeled as course-origin/personal notes.
- Test suite expanded to **105 passing tests**.

## [2.1.0] — 2026-11-02

### Added
- Fair baselines: cost-optimal single-threshold and two-threshold policies
  tuned on the validation window (`src/evaluation/baselines.py`).
- Baseline audit and ablation report (`reports/ablation.md`,
  `reports/ablation.json`) with a waterfall figure.
- Unit tests for the threshold baselines (`tests/test_baselines.py`).
- V2.1 communication kit (`docs/communication/one_pager_v2_1.html`,
  `carousel_v2_1.html`, `caption_v2_1.md`).

### Changed
- The headline now reports both comparisons: **57.91%** vs a 0.5 cut-off
  and **22.29%** vs the best cost-optimal threshold.
- README now leads with the fair comparison and includes the V2 falsification
  summary.
- The Streamlit results tab reads the fair baseline from
  `reports/ablation.json` and labels the 0.5 baseline as naive.
- `reports/decision_backtest.md` is deterministic (the dynamic timestamp was
  removed) and labels the six canonical baselines as such.

### Unchanged
- The model, cost matrix, chronological split, and policy.
- The six V2 verdicts: 3 survived, 1 fragile, 2 killed.
- The limitations: synthetic data, one regime, amount proxy.
