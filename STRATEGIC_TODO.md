# Strategic TODO — GCash ML Research portfolio

> **Personal positioning notes — not part of the flagship research claim.**
> The current public surface is [`README.md`](README.md),
> [`docs/research_ledger.md`](docs/research_ledger.md), and the G1–G3 reports.
> The GCash internship target is a personal goal; the research project is
> **Decision Reliability for Financial ML**. This file is historical and was
> written before the G1–G3 program; the “do not add hypotheses” rule no longer
> applies to the flagship research line.

**Status:** Active  
**Created:** 2026-11-19  
**Project:** `delayed-label-fraud-decisioning`  
**Target:** GCash ML Research internship, March–April 2027  
**Rule:** This is a **positioning and packaging** TODO, not a new research agenda. Do not add new hypotheses, models, splits, or cost matrices. The V2 research is already deep enough.

---

## 0. What this project already is

Verified on 2026-11-19:

- **76 tests pass** (`pytest -q`).
- V1: cost-sensitive approve/review/block policy on the Bank Account Fraud dataset, with a one-month delayed, censored label regime.
- V2: six pre-registered falsification tests — review capacity, 2-month delay, rolling retraining, feature drift, group disparity, stratified calibration.
- V2.1: fair-baseline ablation. The defensible result is **22.29%** lower cost per transaction than the best cost-optimal threshold, with a 95% CI of **[19.71%, 24.95%]**. The **57.91%** figure is versus a 0.5 cut-off and is explicitly disclosed as inflated.
- The project already covers the GCash interview skills: leakage, feature provenance, temporal validation, calibration, metric interpretation, error analysis, and decision-making.

**The binding constraint is not technical depth. It is public legibility and individual ownership.**

---

## 1. Mental models for this TODO

Use only what changes the work:

- **Model 2 — constraints:** the constraint is a reviewer's 10-minute attention, not model quality.
- **Model 5 — inversion:** how could a reviewer dismiss this project? Placeholders, course-first framing, a buried correction, unclear individual contribution, no research note.
- **Model 9 — expected value:** rank tasks by **credibility gained per hour**. Packaging and the V2 note dominate new modeling.
- **Model 10 — tail risk:** the absorbing failure is publishing a repo with placeholders or a misleading headline. Fix the public surface first.
- **Model 11 — convexity:** the project already has bounded downside and open upside. Increase the upside by making the research legible, not by adding complexity.

---

## 2. Priority stack

### P0 — Public surface (do first, this week)

- [ ] **Rewrite the README first screen.** Lead with the research question, the individual contribution, and the **22.29%** fair-baseline result. Move the course context to a short footnote.
- [ ] **Remove every placeholder.**
  - `README.md`: `[Group member names]`, `[Co-author names]`, `License: TBD`.
  - `paper/paper_imrad.md`: `[Full name of each member]`, `[email addresses]`, `[STATISTIC NEEDED — BSP ...]`.
- [ ] **Add `CONTRIBUTIONS.md`.** State exactly what you did versus the group: problem framing, decision policy, evaluation protocol, V2 falsification, fair-baseline ablation, tests, paper. If co-authors cannot be named, write “course group project; individual V2 extension” without brackets.
- [ ] **Add `LICENSE` and `CITATION.cff`.** Code license, paper license (CC BY 4.0), dataset license (BAF: CC BY 4.0). Do not leave `TBD`.
- [ ] **Add a “Start here” reading path:** README → V2 research note → `reports/ablation.md` → `reports/v2_falsification.md` → tests.
- [ ] **Add “What this is / is not.”** It is a research benchmark and decision study. It is not a production fraud system, not GCash data, and not an alpha claim.
- [ ] **Soften the deployment framing.** The Streamlit app is a demo, not the contribution. The contribution is the evaluation and decision policy.
- [ ] **Add a public-surface audit** (see §3).

**Acceptance:** a reviewer can open the repo and understand the question, your contribution, the corrected result, the six verdicts, and the limitations in under 3 minutes. No brackets, no `TBD`.

---

### P0 — V2 research note (next 2 weeks)

- [ ] **Write `paper/v2_research_note.md`** (6–8 pages). This is the main missing artifact.
- [ ] **Structure:**
  1. Question: does the policy survive operational reality?
  2. Data and decision framing: BAF, delayed/censored labels, cost matrix.
  3. Policy and baselines: approve/review/block, fair cost-optimal threshold.
  4. Six pre-registered hypotheses and verdicts.
  5. The correction: 57.91% vs a 0.5 cut-off; **22.29% vs the best fair baseline**.
  6. Non-findings and what they mean.
  7. Limitations: one synthetic dataset, one cost matrix, one split family.
  8. What would change the conclusion.
- [ ] **Add a claim ledger** (see §4).
- [ ] **Trace every number** to `reports/ablation.md`, `reports/v2_falsification.md`, or `docs/v2/findings.md`. No hand-typed numbers.
- [ ] **Export a PDF** with a clean title page, abstract, tables, and figures. Use the same New Computer Modern / institutional style as your other papers if possible.
- [ ] **Write a one-page research brief** for reviewers. Reuse or update `docs/communication/one_pager*.html`.

**Acceptance:** the note can be read in 10 minutes and defended in 30. It leads with the correction, not the inflated headline.

---

### P1 — Model-risk review artifact (1 week)

This is the closest artifact to the GCash interview.

- [ ] **Write `docs/model_risk_review.md`.** Audit 2 public fraud/credit notebooks using your own evaluation protocol.
- [ ] **Checklist:** question, data provenance, feature availability at decision time, target leakage, train/test contamination, temporal validation, metric choice, calibration, error analysis, decision threshold, reproducibility.
- [ ] **Add `docs/notebook_review_checklist.md`** — a reusable one-pager.
- [ ] **Practice a 10-minute verbal review** of one notebook. Record the structure, not a script.

**Acceptance:** you can review an unfamiliar fintech notebook and produce a one-page diagnosis in 30–45 minutes.

---

### P1 — Interview package (1 week)

- [ ] **10-minute walkthrough:** question → data → naive analysis → what you did instead → correction → result → limitation → decision.
- [ ] **Five hard questions:**
  1. “Why not just optimize AUPRC?”
  2. “How did you handle delayed labels?”
  3. “What would you deploy, and at what threshold?”
  4. “What would change your mind?”
  5. “What is the biggest weakness?”
- [ ] **Whiteboard drills:** leakage checklist, decision curve, calibration plot.
- [ ] **One-page “how this transfers to a real fraud team”** — no claim of GCash data access.

---

### P2 — Optional external validity

- [ ] **Second dataset replication** (IEEE-CIS or PaySim) only if P0 and P1 are done by **2027-01-15**. Otherwise state it as a limitation.
- [ ] **Credit-risk complement** in a separate repo — not in this one. Small validation/calibration/reject-inference study. Link it from the README as “next.”
- [ ] **NLP/text module** only if it serves the fraud decision (text as a feature layer with an ablation). Do not turn it into a separate NLP project.

---

## 3. Public-surface audit

Before any application or LinkedIn update, check:

- [ ] README first screen has: title, question, result (22.29%), contribution, links.
- [ ] No `[brackets]`, `TBD`, or placeholder names anywhere public.
- [ ] `LICENSE`, `CITATION.cff`, and data-license note exist.
- [ ] `CONTRIBUTIONS.md` states individual vs group work.
- [ ] “What this is not” section exists.
- [ ] Tests pass: `pytest -q` → 76 passed.
- [ ] V2 research note PDF is linked.
- [ ] `reports/ablation.md` is linked as the fair-baseline correction.
- [ ] `reports/v2_falsification.md` is linked as the audit trail.
- [ ] The Streamlit app is framed as a demo, not the research contribution.
- [ ] No claim of production deployment, GCash data, or alpha.

---

## 4. Claim ledger to add to the V2 note

Use the vocabulary: **Measured**, **Pre-registered**, **Post-hoc**, **Non-finding**, **Limitation**.

| Claim | Status | Evidence | What would change it |
|---|---|---|---|
| Policy beats the best fair cost-optimal threshold by 22.29% | Measured | `reports/ablation.md`; CI [19.71%, 24.95%] | A different validation window or cost matrix |
| Policy beats a 0.5 cut-off by 57.91% | Measured, inflated comparison | `reports/decision_backtest.md` | Do not lead with it; it mostly measures threshold placement |
| Classifier choice is a non-finding | Pre-registered noise band | `reports/model_comparison.md`; gap 1.07% < 5% | A gap above 5% |
| Advantage survives 2% review capacity | Pre-registered | `h1_capacity.json`; 44.25% | Capacity below 2% |
| Advantage survives 2-month delay | Pre-registered, different split | `h2_delay_2m.json`; 58.08% | A like-for-like delay test with degradation |
| Drift exists but is concentrated in low-importance features | Pre-registered | `h4_drift.json` | Drift in a top-importance feature that changes decisions |
| Block-rate disparity is a non-finding; review-rate disparity is larger | Pre-registered + post-hoc note | `h5_fairness.json` | A different fairness metric or threshold |
| Block-stratum calibration fails, but bias is bounded | Pre-registered | `h6_stratified_calibration.json`; ~2.1% | A materiality check above 5% |

---

## 5. Do not do

- Do not add a new fraud model, hyperparameter search, or new hypothesis.
- Do not rewrite the V1 course paper. Write the V2 note instead.
- Do not add MLOps, Docker, MLflow, Kubernetes, or a “deployment” layer.
- Do not add an LLM wrapper.
- Do not make more LinkedIn carousels before the V2 note and public surface are done.
- Do not start a second project before this repo is public-ready.
- Do not claim “production,” “GCash data,” “alpha,” or “validated.”

---

## 6. Four-week sprint

| Week | Focus | Deliverable |
|---|---|---|
| **Dec 1–7** | README, contributions, license, citation, headline correction | Public-ready repo |
| **Dec 8–14** | V2 note outline, claim ledger, figures/tables | V2 note v1 |
| **Dec 15–21** | Finish V2 note; one model-risk review | V2 note PDF + review |
| **Dec 22–31** | One-pager, 10-minute walkthrough, mock interview | Interview package |
| **Jan 1–31** | Credit-risk complement (separate repo) | Credit note v1 |
| **Feb 1–15** | Polish, optional second dataset, applications | Application package |

---

## 7. Definition of done

- [ ] A reviewer can read the README in 3 minutes and explain the question, your contribution, the 22.29% result, the six verdicts, and the limitations.
- [ ] No placeholders or `TBD` anywhere public.
- [ ] V2 research note PDF exists and every number traces to a report/JSON.
- [ ] Claim ledger exists.
- [ ] Model-risk review and checklist exist.
- [ ] 10-minute walkthrough rehearsed.
- [ ] `pytest -q` passes (76 tests).
- [ ] The project is framed as ML Research, not MLOps.

---

## 8. Kill criteria and review dates

| Trigger | Action |
|---|---|
| **2026-12-07:** README placeholders still present | Stop all new work; fix the public surface first |
| **2026-12-21:** V2 note not drafted | Ship a 4-page note instead of 8; do not add scope |
| **2027-01-15:** second dataset not started | Drop it; state it as a limitation |
| **2027-02-15:** model-risk review not done | Ship one review, not three |
| **Health/applications conflict** | Prioritize applications; the repo is a supplement |

**Review dates:** **2026-12-07**, **2026-12-21**, **2027-01-15**, **2027-02-15**.

---

## 9. The one-sentence positioning

> “I study when high-stakes ML decisions are trustworthy: leakage-safe validation, calibration, cost-sensitive thresholds, and a written decision memo. This project is a falsification study of a fraud decision policy under delayed labels, limited review capacity, and drift.”

Use that sentence at the top of the README, the V2 note, and the interview walkthrough.
