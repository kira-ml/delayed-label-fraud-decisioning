# TODO — Resume Point

**Updated:** 2026-12-07  
**Branch:** `main`  
**Status:** Correction audit complete; 115 tests pass; paper rebuilt at 15 pages.  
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
  - `pytest -q` -> **115 passed**
  - `ruff check src/v3 scripts tests` -> clean
  - `python scripts/check_paper_claims.py` -> **39 checks passed**
  - `python scripts/build_paper_typst.py` -> **15 pages**

---

## Next steps

### Done (2026-12-08)

- The correction is committed; working tree clean.
- Clean-code metadata recorded for G1b, G4, and the correction audit.
- `docs/boundary_result.md` written and wired into the README and docs index.
- Verification: **115 passed**, ruff clean, **39 checks passed**, **15-page PDF**.

### Next

1. **External read.** Give the one-page boundary result and the paper to one
   reader who has not seen the project, and ask them to state the claim, the
   five corrections, and the main limitation.
2. **Do not start G5.** D7 defers it until the boundary result is consolidated
   and externally readable.
3. **If a new study is started,** pre-register it as a new experiment with its
   own comparator, delay design, and dataset. Do not use it to rescue the
   current claim.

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
