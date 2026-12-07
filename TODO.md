# TODO — Resume Point

**Paused:** 2026-12-05  
**Branch:** `main`  
**Last commit:** `ca11bdc` (`docs: amend G4 verdict to use the corrected estimator`)  
**Working tree:** intentionally dirty; the paper redesign and G4 implementation are **not committed yet**.

---

## Where things stand

- The paper has been retitled and rebuilt as a typeset Typst PDF.
  - Title: **“Auditing Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress: Capacity, Delayed and Selective Labels, Temporal Dependence, and Cost Misspecification”**
  - PDF: `paper/paper.pdf` — **15 pages**, Times New Roman, A4, booktabs tables, numbered equations, figures, structured references.
  - Typst source: `paper/paper.typ` (generated).
  - Builder: `scripts/build_paper_typst.py` (uses the `typst` Python package, 0.15.2).
  - HTML remains available at `paper/paper.html`.
- G4 selective-label scoping is implemented and run.
  - Code: `src/v3/g4_selective_labels.py`
  - Tests: `tests/test_g4_selective_labels.py`
  - Report: `reports/v3/g4_selective_labels.md`
  - Result JSON: `reports/v3/intermediate/g4_selective_labels.json`
  - Result: naive estimates optimistic by **1.96–6.58pp**; best corrected relative bias **0.98%**; verdict **selection-correctable under known propensities**.
- Verification currently passes:
  - `pytest -q` → **108 passed**
  - `ruff check src/v3 scripts tests` → clean
  - `python scripts/check_paper_claims.py` → **33 checks passed**
  - Links in README, paper, docs, and course record resolve.
- `.serena/` is now ignored via `.gitignore`.

---

## Why the work is not committed yet

The G4 result JSON records `code_commit = ca11bdc`, but `ca11bdc` predates the G4 implementation. To keep the research metadata honest:

1. Commit the G4 code and the paper redesign first.
2. Re-run G4 on that committed code.
3. Commit the refreshed JSON (and report, if regenerated).

Do **not** describe the current JSON as clean-code metadata until this is done.

---

## Next steps (exact commands)

From `D:\delayed-label-fraud-decisioning` in PowerShell:

### 1. Commit everything except the G4 JSON

```powershell
git add TODO.md .gitignore CHANGELOG.md CITATION.cff README.md docs/README.md `
  docs/decision_reliability_charter.md docs/flagship_architecture.md `
  docs/research_ledger.md paper/README.md paper/figures/fig_capacity_delay_advantages.png `
  paper/figures/fig_cost_frontier.png paper/paper.html paper/paper.pdf paper/paper.typ `
  paper/paper_imrad.md requirements.txt scripts/build_paper.py scripts/build_paper_typst.py `
  scripts/check_paper_claims.py scripts/make_paper_figures.py tests/test_paper_assets.py `
  tests/test_g4_selective_labels.py src/v3/g4_selective_labels.py reports/v3/g4_selective_labels.md

git commit -m "feat: typeset the paper with Typst and add G4 selective-label audit"
git status --short
```

`.serena/` should not appear.

### 2. Re-run G4 on the committed code

```powershell
.\.venv\Scripts\python.exe -m src.v3.g4_selective_labels
```

Expected:
- pre-run checks pass;
- truth 16.55%;
- naive 18.51–23.13%;
- IPW/AIPW 16.55–16.74%;
- verdict `selection_correctable`;
- `code_commit` in the JSON equals the commit from step 1.

Check:

```powershell
.\.venv\Scripts\python.exe -c "import json; d=json.load(open('reports/v3/intermediate/g4_selective_labels.json')); print(d['code_commit'], d['truth'], d['max_corrected_relative_bias'], d['verdict'])"
```

### 3. Commit the clean G4 metadata

```powershell
git add reports/v3/intermediate/g4_selective_labels.json reports/v3/g4_selective_labels.md
git commit -m "chore(g4): record clean-code selective-label metadata"
git status --short
git log --oneline -4
```

### 4. Final verification

```powershell
.\.venv\Scripts\python.exe -m pytest -q
ruff check src/v3 scripts tests
.\.venv\Scripts\python.exe scripts/check_paper_claims.py
.\.venv\Scripts\python.exe scripts/build_paper_typst.py
```

Expected: **108 passed**, ruff clean, **33 checks passed**, PDF rebuilt at **15 pages**.

If the G4 numbers change after the rerun, stop and run the claims checker; the paper and JSON must agree before committing.

---

## Open research items (not blockers)

- **G5:** external validity on a second financial decision; not started.
- **Selective labels:** G4 is a simulation with known propensities, not a real review queue. Real-queue validity is **not established**.
- **Between-month dependence:** not identified from two months; only within-month dependence is audited.
- **DOCX:** not generated; Pandoc is unavailable. Typst PDF is the primary artifact.

---

## Files to check when resuming

- `paper/paper.pdf` — primary deliverable.
- `paper/paper.typ` — generated Typst source.
- `scripts/build_paper_typst.py` — template and Markdown→Typst converter.
- `paper/paper_imrad.md` — Markdown source of record.
- `reports/v3/g4_selective_labels.md` — G4 result.
- `reports/v3/intermediate/g4_selective_labels.json` — G4 metadata needing refresh.
- `docs/decision_reliability_charter.md` — v0.8 status.
- `docs/research_ledger.md` — G4 ledger entry.
