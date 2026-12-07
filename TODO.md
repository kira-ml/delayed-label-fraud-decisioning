# TODO — Resume Point

**Updated:** 2026-12-07  
**Branch:** `main`  
**Status:** Correction audit complete; 114 tests pass; paper rebuilt at 15 pages.  
**Verdict:** The 22.29% claim is **not reliable under the conjunctive R1–R7
rule**. It is a documented boundary result.

---

## Where things stand

- **Independent red-team audit** completed. Findings and disposition:
  [`docs/red_team_audit.md`](docs/red_team_audit.md).
- **Correction audit** implemented:
  - Code: `src/v3/correction_audit.py`
  - Report: `reports/v3/correction_audit.md`
  - JSON: `reports/v3/intermediate/correction_audit.json`
  - Tests: `tests/test_correction_audit.py`
  - Figure: `paper/figures/fig_tail_decomposition.png`
- **Corrected findings:**
  - The pre-registered **absolute** top 1% is 24.1% fraud and higher-amount in
    G1a; it accounts for 107.2% of the net difference. The other 99% are net
    worse by 0.000141/application.
  - G1a's original comparator gave **0.00%** at 1%, 2%, and 5%; A1 was adopted
    after that null design check. G1a is post-design-check exploratory. A
    capacity-filling diagnostic gives 11.27%.
  - G1b is an **earlier-split sensitivity**; the two-month delay is **not
    identified**.
  - G3's A2 oracle is **post-hoc**; the unconstrained-oracle worst regret is
    110.56% and the capacity-matched figure is 22.51%.
  - G4's known-propensity recovery is an **identity**; the worst corrected
    relative bias is 1.15%; real-queue validity is not established.
- **Paper** retitled *When Robustness Is Not Reliability: A Correction Audit of
  Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress*.
  PDF: `paper/paper.pdf`; HTML: `paper/paper.html`; Typst: `paper/paper.typ`.
- **Verification:**
  - `pytest -q` -> **114 passed**
  - `ruff check src/v3 scripts tests` -> clean
  - `python scripts/check_paper_claims.py` -> **39 checks passed**
  - `python scripts/build_paper_typst.py` -> **15 pages**

---

## Next steps

### 1. Commit the correction (exact order)

```powershell
git add -A
git commit -m "fix: correct the headline after independent red-team audit"
git status --short
```

The working tree should be clean. If `data/external/` appears, it is ignored; it
must not be committed.

### 2. Re-run the clean-code correction metadata

The correction JSON records the code commit from the run. If the commit changes,
re-run:

```powershell
.\.venv\Scripts\python.exe -m src.v3.correction_audit
git add reports/v3/intermediate/correction_audit.json reports/v3/correction_audit.md
git commit -m "chore: record clean-code correction metadata"
```

This retrains the H2 logistic regression and can take a few minutes.

### 3. Final verification

```powershell
.\.venv\Scripts\python.exe -m pytest -q
ruff check src/v3 scripts tests
.\.venv\Scripts\python.exe scripts/check_paper_claims.py
.\.venv\Scripts\python.exe scripts/build_paper_typst.py
```

Expected: **114 passed**, ruff clean, **39 checks passed**, **15 pages**.

---

## Open research items (not blockers)

- **G5:** deferred until the boundary result is consolidated (D7). Do not add a
  second dataset as a rescue.
- **Real selective-label queue:** estimated propensities, overlap diagnostics,
  and misspecification scenarios are not implemented. G4 remains a known-
  propensity identity.
- **Between-month dependence:** not identified from two months.
- **Like-for-like delay test:** not implemented; G1b is a split sensitivity.
- **Ex-ante tail targeting:** not established. The tail decomposition selects on
  realized labels.
- **External validity:** not claimed.

---

## Files to check when resuming

- `README.md` — corrected headline and status.
- `docs/red_team_audit.md` — findings and disposition.
- `reports/v3/correction_audit.md` — corrected tail/comparator/delay analysis.
- `paper/paper_imrad.md` — corrected paper source.
- `paper/paper.pdf` — primary deliverable.
- `docs/research_ledger.md` — RT-1 row and corrected study rows.
- `docs/decision_reliability_charter.md` — v1.0 status and verdict.
- `DECISIONS.md` — D6 (correction) and D7 (G5 deferral).
