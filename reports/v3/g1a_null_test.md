# G1a — Post-Hoc Label-Permutation Null

> **Status:** Post-hoc diagnostic. Not pre-registered. It does not change the
> G1a verdict.
> **Date:** 2026-12-05

## Method

The G1a policy and capacity-aware baseline actions are held fixed at the
assumed costs and `K = 4,550`. Fraud labels are shuffled **within each test
month**, preserving the month sizes and fraud counts. The relative advantage is
recomputed on 500 permutations (seed 42).

## Result

- Observed G1a advantage: **16.55%**
- Null mean: 4.35%
- Null 95% interval: [3.32%, 5.50%]
- Null maximum: 6.84%
- Permutation p-value: **0.0020**

## Interpretation

The observed advantage is far outside the label-permutation null: it is above
all 500 permutations, so the p-value is at the resolution floor. The null
is **not centered at zero** (4.35%): the action
distributions and cost matrix produce a structural advantage even with random
labels. The relevant signal is the excess over the null, about
12.2pp. This rules out a simple
label-alignment artifact for G1a; it is not a selective-label correction.
Shuffling labels does not model the observation process, and G1b is not tested
because its per-row artifacts are not saved.

## Reproduction

```bash
python -m src.v3.g1a_null
```
