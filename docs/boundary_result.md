# Boundary Result — Decision Reliability for Financial ML

> **Status:** Corrected boundary result, 2026-12-08.
> **Claim under audit:** a cost-sensitive account-opening fraud policy on the
> Bank Account Fraud (BAF) benchmark.
> **Verdict:** the 22.29% claim is **not reliable under the conjunctive R1–R7
> rule**. It is a documented boundary result, not a production, general, or
> external-validity claim.
> **Full evidence:** [`../paper/paper.pdf`](../paper/paper.pdf),
> [`../reports/v3/correction_audit.md`](../reports/v3/correction_audit.md),
> [`red_team_audit.md`](red_team_audit.md),
> [`research_ledger.md`](research_ledger.md).

---

## 1. The corrected claim

The measured **net mean** advantage over the best fair cost-optimal baseline is
**22.29%** (95% CI [19.71%, 24.95%]). It is a **concentrated tail effect**: under
the pre-registered **absolute** top-1% definition, the top 1% of applications
accounts for **103.0%** of the net difference; the other 99% are net worse by
**0.000064 per application**. The absolute tail is **37.1% fraud and
higher-amount**. The original report's **99.0%** figure used a **signed**
denominator and described the tail as 11.1% fraud and lower-amount; that is not
the pre-registered diagnostic.

| Comparison | Result | Status |
|---|---|---|
| Unconstrained net advantage | 22.29% [19.71%, 24.95%] | Measured; tail effect; reused window |
| G1a at 2% capacity, A1 comparator | 16.55% [14.09%, 19.10%] | Post-design-check exploratory |
| G1a, original comparator | **0.00%** at 1%, 2%, 5% | `killed` design check; preserved |
| G1a, capacity-filling diagnostic | **11.27%** | Test-tuned; not deployable |
| G1b, earlier H2 split | 17.67% [15.10%, 20.14%]; absolute top 1% = **127.8%** of net; rest net worse by 0.000559/row | Split sensitivity; **delay not identified** |
| G2 dependence | Row CI adequate within month; widest block CI [14.13%, 19.03%] | Between-month not identified |
| G3 fixed policy vs baseline | 100% win (125/125); worst capacity-matched regret 22.51% | A2 post-hoc; fixed deployment cost-sensitive |
| G3 unconstrained-oracle regret | **110.56%** worst | Diagnostic only |
| G4 naive selective-label bias | 1.96–6.58pp optimistic | Observed under stated mechanisms |
| G4 known-propensity correction | Worst corrected bias **1.15%** | **Identity**, not a real-queue validation |

## 2. The five corrections

1. **Tail definition.** The original 99.0% used the signed top 1%; the
   pre-registered absolute top 1% is 107.2% of net for G1a, with the rest net
   worse by 0.000141/application. The unconstrained and G1b comparisons show the
   same reversal.
2. **Comparator history.** The original pre-registered G1a comparator gave
   0.00% at 1/2/5% and a `killed` verdict. A1 was adopted after that null; the
   final 16.55% is exploratory, not confirmatory. A capacity-filling diagnostic
   gives 11.27%.
3. **Delay identification.** The H2 split uses the same rows and labels under
   one- and two-month delays; the censored months 6–7 are never used. G1b is an
   earlier-split sensitivity; the two-month delay is **not identified**.
4. **Post-hoc oracle.** G3's A2 capacity-matched oracle was committed with the
   final result; it is post-hoc. Both the unconstrained (110.56%) and
   capacity-matched (22.51%) regrets are reported. Part B's zero regret is
   definitional.
5. **Selective-label identity.** With known propensities and positivity, IPW is
   design-unbiased and AIPW is consistent; the recovery is an identity. The
   empirical result is the size and direction of the **naive** bias. A real
   review queue is not established.

## 3. R1–R7 profile

| Gate | Verdict | Evidence |
|---|---|---|
| R1 Construct | Pass with correction | Account-opening, not transactions; amount proxy stated |
| R2 Labels | **Partial** | One-month delay simulated; two-month delay not identified; G4 is an identity |
| R3 Time | Pass with caveat | Chronological split; test windows reused |
| R4 Probability | Pass with caveat | Validation ECE 0.0033; block-stratum ECE 0.0600 |
| R5 Decision | Pass with caveat | Argmin, costs, capacity explicit; cost matrix assumed |
| R6 Stress | **Partial** | A1 post-design-check; delay not identified; A2 post-hoc; G4 identity |
| R7 Evidence | **Partial** | Original comparator 0.00%; tail reversal; no multiplicity correction |

Under the conjunctive rule, a single failed gate blocks the claim. The claim
fails R2, R6, and R7.

## 4. What survives

- The **fair-baseline correction** is real: 57.91% against a 0.5 cut-off becomes
  22.29% against the validation-tuned two-threshold baseline.
- The **absolute top-1% tail** is high-fraud and higher-amount, and it accounts
  for more than 100% of the net gain.
- G1a survives the 5% rule under A1 and under the capacity-filling diagnostic,
  but it is post-design-check exploratory.
- G2 is the cleanest diagnostic: the row interval is adequate within month;
  between-month dependence is not identified.
- G3 shows the fixed policy beats the fixed baseline across the cost grid; the
  re-optimized policy is the oracle by construction.
- G4 quantifies the **naive** bias under the stated observation mechanisms.

## 5. What is not claimed

- A broad-based average-case improvement; the result is a tail effect.
- A confirmatory capacity result; the comparator was amended after a null.
- A two-month delay result; the delay is not identified.
- A real-queue selective-label correction; the known-propensity result is an
  identity.
- Production readiness, external validity, or a general cost-robust guarantee.
- Any claim about GCash, a specific bank, or proprietary data.

## 6. What would change the verdict

A fresh, pre-registered, unused test window or second financial decision; a
capacity-matched baseline that closes the gap; a genuine like-for-like delay
manipulation; a positive out-of-tail net under the absolute definition; a real
review queue with estimated propensities, overlap diagnostics, and
misspecification analysis; or a richer baseline family that beats the policy.
Any of these is a **new study**; none retroactively repairs the current one.

## 7. Reproduce

```bash
python -m src.pipeline
python -m src.v3.g1_capacity --run
python -m src.v3.g1a_null
python -m src.v3.g1b_delay --run
python -m src.v3.g2_temporal --run
python -m src.v3.g3_cost_frontier --run
python -m src.v3.g4_selective_labels
python -m src.v3.correction_audit
pytest -q                                  # 114 passed
python scripts/check_paper_claims.py       # 39 checks passed
python scripts/build_paper_typst.py        # 15-page PDF
```

**One-sentence positioning.** I study when financial ML decision claims should
be believed; this project audits a cost-sensitive account-opening fraud policy,
finds that its headline is a concentrated tail effect with a post-null
comparator and a non-identified delay, and reports the boundary result instead
of rescuing it.
