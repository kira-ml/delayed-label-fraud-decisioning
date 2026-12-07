# Flagship Paper

**Source:** [`paper_imrad.md`](paper_imrad.md)  
**Title:** *When Robustness Is Not Reliability: A Correction Audit of
Cost-Sensitive Account-Opening Fraud Decisions under Operational Stress*  
**Version:** 3.2.0 — 2026-12-07

## Build

The Markdown source is the paper of record. A standalone HTML is generated
with:

```bash
python scripts/build_paper.py
```

This writes [`paper.html`](paper.html). The typeset PDF is
[`paper.pdf`](paper.pdf), generated with Typst from the Markdown source:

```bash
python scripts/build_paper_typst.py
```

The builder writes [`paper.typ`](paper.typ) and compiles the PDF. It uses Times
New Roman on US Letter pages with the IEEE conference two-column layout: a
full-width title block, 10pt body text, Roman-numeral section headings, 8pt
captions, and full-width floats for wide tables and figures. It requires the
`typst` Python package and the Times New Roman font. A Typst CLI can compile the
generated source directly:

```bash
typst compile paper.typ paper.pdf
```

Pandoc remains an alternative for DOCX:

```bash
pandoc paper_imrad.md -o paper.docx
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
- [`figures/fig_tail_decomposition.png`](figures/fig_tail_decomposition.png)
  — cumulative net difference versus the pre-registered absolute tail.

## Consistency check

```bash
python scripts/check_paper_claims.py
```

The checker reads the paper and the result JSONs and fails if a headline
number, interval, or verdict string is missing or inconsistent. It checks the
corrected absolute-tail shares, the original-comparator disclosure, the
post-design-check label, the delay non-identification, and the correction
verdict. This is the guard against a paper that drifts from the code.

## Course record

The submitted course paper and drafts are preserved under
[`course/`](course/). They are not the current paper.
