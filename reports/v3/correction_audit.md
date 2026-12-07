# Correction Audit — Tail Definition, Comparator Amendment, and Delay Identity

> **Status:** post-hoc correction audit, 2026-12-07. It supersedes the **interpretation** of the G1/G1b reports, not their arithmetic.
> **Trigger:** independent red-team review; see [`../../docs/red_team_audit.md`](../../docs/red_team_audit.md).
> **Pre-registration rule:** the top 1% is defined by **absolute** paired difference. The original report used the **signed** difference; both are shown below.

---

## 1. Verdict

The net cost advantage is real as an average, but it is a **concentrated tail effect**. Under the pre-registered absolute definition, the top 1% of applications accounts for more than 100% of the net advantage; the remaining 99% are approximately flat to slightly worse. The original report's headline concentration figure used the signed difference and therefore overstated the concentration while describing the tail as lower-fraud and lower-amount. The absolute tail is higher-fraud and higher-amount.

G1a's final comparator was adopted after the original pre-registered comparator produced a null design check. G1a is therefore **exploratory, post-design-check**, not confirmatory. G1b is an **earlier-split re-development check**, not a two-month delay test: the same rows and labels are used under one- and two-month delays. G3's A2 oracle is post-hoc. G4's known-propensity correction is an identity, not a real-queue validation.

**Updated claim verdict:** the 22.29% claim is **not reliable under the conjunctive R1–R7 rule**. It is a documented boundary result: a net-cost tail effect under a frozen benchmark, a frozen cost matrix, and a comparator/interpretation that required correction.

---

## 2. Tail decomposition

`signed` selects the rows with the largest positive paired difference; `absolute` selects the rows with the largest absolute difference. The pre-registration specifies `absolute`. `out-of-tail net` is the net difference after removing the tail; a negative value means the policy is worse than the baseline on the remaining rows.

### Unconstrained fair-baseline comparison (V2.1 / 22.29%)

Policy **0.007491**, baseline **0.009640**, advantage **22.29%**. Net difference **488.79** (0.002149/row); positive 738.01; negative -249.22.

| Definition | Top 1% sum | Share of positive | Share of net | Out-of-tail net | Out-of-tail/row | Fraud rate | Mean amount |
|---|---:|---:|---:|---:|---:|---:|---:|
| signed | 618.25 | 83.8% | 126.5% | -129.46 | -0.000569 | 15.2% | 402.07 |
| absolute | 503.37 | 68.2% | 103.0% | -14.58 | -0.000064 | 37.1% | 786.82 |

Overall fraud rate **1.26%**, overall mean amount **483.70**.

### G1a capacity comparison (A1 comparator, 16.55%)

Policy **0.009923**, baseline **0.011891**, advantage **16.55%**. Net difference **447.71** (0.001968/row); positive 654.04; negative -206.33.

| Definition | Top 1% sum | Share of positive | Share of net | Out-of-tail net | Out-of-tail/row | Fraud rate | Mean amount |
|---|---:|---:|---:|---:|---:|---:|---:|
| signed | 647.60 | 99.0% | 144.6% | -199.89 | -0.000879 | 11.1% | 421.81 |
| absolute | 479.81 | 73.4% | 107.2% | -32.10 | -0.000141 | 24.1% | 743.96 |

Overall fraud rate **1.26%**, overall mean amount **483.70**.

### G1b earlier-split re-development check (17.67%)

Policy **0.009367**, baseline **0.011377**, advantage **17.67%**. Net difference **496.46** (0.002010/row); positive 843.72; negative -347.27.

| Definition | Top 1% sum | Share of positive | Share of net | Out-of-tail net | Out-of-tail/row | Fraud rate | Mean amount |
|---|---:|---:|---:|---:|---:|---:|---:|
| signed | 819.88 | 97.2% | 165.1% | -323.43 | -0.001309 | 17.4% | 478.61 |
| absolute | 634.44 | 75.2% | 127.8% | -137.98 | -0.000559 | 25.6% | 851.76 |

Overall fraud rate **1.16%**, overall mean amount **493.68**.

**Reading.** The unconstrained absolute tail is 37.1% fraud and higher-amount; the signed tail is 15.2% fraud and lower-amount. The G1a absolute tail is 24.1% fraud and higher-amount; the signed tail is 11.1% fraud and lower-amount. The original report quoted the signed figures (11.1% / 423.64) and called the tail 'not higher-amount'; that statement is an artifact of the signed definition. The correct pre-registered statement is the absolute one.

---

## 3. The comparator amendment (A1)

The original pre-registered comparator used the policy's savings rule for both rules. It selected a 98% validation band and its test cost equalled the policy's at 1%, 2%, and 5% capacity.

| K frac | Policy cost | Original comparator | Advantage |
|---:|---:|---:|---:|
| 1% | 0.010344 | 0.010344 | 0.00% |
| 2% | 0.009923 | 0.009923 | 0.00% |
| 5% | 0.008346 | 0.008346 | 0.00% |
| 10% | 0.007491 | 0.007480 | -0.15% |

Original verdict: **killed**. The pre-registered savings-rule comparator selected a 272,998 / 278,627 validation band, produced validation cost equal to K x review_cost, and its test cost equalled the policy's at 1%, 2%, and 5%. It was not a threshold rule.

A1 comparator: policy **0.009923**, baseline **0.011891**, advantage **16.55%** (frozen CI 14.09%–19.10%). The A1 baseline reviews **3,135** of **4,550** slots; the policy reviews **4,550**.

**Capacity-filling diagnostic.** Re-tuning the same baseline family on the test window under K (uses test labels; not deployable) gives **0.011184** with **4,550** reviews. The policy's advantage against this stronger-comparator upper bound is **11.27%**. The A1 result survives the 5% rule, but the effect size is smaller and the comparator is post-design-check.

---

## 4. The 'delay' identification

The H2 split (train 0-1, validation 2-3, test 4-5) uses rows that are observed under both a one-month and a two-month delay. The censored months (6-7) are never used. A row-set check confirms identical IDs and labels under both delays. **The two-month delay is not identified.** G1b is an earlier-split re-development check; its 17.67% is a split-sensitivity result, not a delay result.

---

## 5. What this changes

- The README and paper must state the absolute-tail reversal, not only the positive-difference share.
- G1a must be labeled **post-design-check, exploratory**; the original comparator result must be reported.
- G1b must be relabeled an **earlier-split re-development check**; all delay claims are removed.
- G3's A2 oracle is **post-hoc**; both oracles are reported.
- G4's known-propensity correction is an **identity**; the real-queue claim is not established.
- The 22.29% claim is **not reliable under R1–R7**; it is a documented boundary result.

---

## 6. Reproduction

```bash
python -m src.v3.correction_audit
```

The artifact records the frozen point estimates and the recomputed decompositions. It does not re-run the frozen bootstraps; the frozen intervals are quoted from the original result JSONs.

