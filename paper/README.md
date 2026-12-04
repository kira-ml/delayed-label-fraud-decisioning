# Flagship Paper

**Source:** [`paper_imrad.md`](paper_imrad.md)  
**Title:** *Decision Reliability for Financial Machine Learning (Financial ML):
Capacity, Delay, Dependence, and Cost-Misspecification Audits of an
Account-Opening Fraud Policy*  
**Version:** 3.0.0 — 2026-12-05

## Build

The Markdown source is the paper of record. A standalone HTML is generated
with:

```bash
python scripts/build_paper.py
```

This writes [`paper.html`](paper.html). DOCX/PDF generation requires Pandoc and
a LaTeX engine, which are not bundled:

```bash
pandoc paper_imrad.md -o paper.docx
pandoc paper_imrad.md --pdf-engine=xelatex -o paper.pdf
```

## Figures

```bash
python scripts/make_paper_figures.py
```

Generates:

- [`figures/fig_capacity_delay_advantages.png`](figures/fig_capacity_delay_advantages.png)
  — G1a/G1b advantage curves with 95% CIs.
- [`figures/fig_cost_frontier.png`](figures/fig_cost_frontier.png)
  — G3 fixed-rule relative regret over the cost grid.

## Consistency check

```bash
python scripts/check_paper_claims.py
```

The checker reads the paper and the result JSONs and fails if a headline
number, interval, or verdict string is missing or inconsistent. This is the
guard against a paper that drifts from the code.

## Course record

The submitted course paper and drafts are preserved under
[`course/`](course/). They are not the current paper.
