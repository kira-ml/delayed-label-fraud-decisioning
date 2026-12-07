# Red-Team Audit and Disposition

> **Status:** Independent adversarial review, 2026-12-07. Findings verified
> against the artifacts before any claim was changed. This document records what
> was accepted, what was rejected, and what the project changed in response.
> **Reviewer:** red-team subagent (independent session); **Owner:** Ken Ira
> Lacson Talingting.

---

## 1. Why this audit exists

The project's thesis is that **robustness is not reliability**: a result can
survive operational stress tests and still fail an evidence audit. The audit
was run against the project's own headline claims. It found material defects.
The response is the strongest evidence the project can offer for its thesis.

---

## 2. Findings and disposition

| # | Finding | Severity | Disposition | Evidence |
|---|---|---|---|---|
| R1 | The tail diagnostic uses the **signed** top 1%, not the pre-registered **absolute** top 1%; the net advantage reverses outside the tail. | Critical | **Accepted.** Recompute both definitions; report the reversal; correct the paper and README. | `g1a_capacity.json` concentration; pre-registration §4.3 |
| R2 | G1a's final comparator (A1) was adopted after the original pre-registered comparator produced a 0% advantage and a `killed` verdict. The final result is not a clean confirmatory test. | Critical | **Accepted.** Report the original comparator, label G1a as a post-design-check amendment, add a capacity-filling diagnostic, downgrade the confirmatory language. | `discarded_g1a_capacity_design_check_1.json`; pre-registration A1 |
| R3 | G1b's "2-month delay" uses the **same rows, labels, and split** as a 1-month delay; the censored months are never used. It is a split sensitivity, not a delay manipulation. | High | **Accepted.** Relabel G1b as an earlier-split re-development check; remove all delay claims; state that delay is not identified. | `src/v2/delay_regime_2m.py`; row-set equality check |
| R4 | The A1 baseline reviews 3,135 of 4,550 rows (68.9%), so the comparison is not capacity-matched; a test-tuned capacity-matched oracle could reduce the advantage. | High | **Partially accepted.** The baseline under-utilizes capacity. A capacity-matched, test-tuned oracle gives **11.27%**, not the review's implied collapse; report it as a stronger-comparator diagnostic. The review compared an **unconstrained** oracle (0.009129) to a **capacity-constrained** policy, which is not a valid capacity-matched comparison. | Recomputed with `capacity_aware_two_threshold` on test at K=4,550: oracle 0.011184 vs policy 0.009923 |
| R5 | G3's A2 capacity-matched oracle was committed with the final result, so it is post-hoc; Part B's policy is the oracle by construction. | High | **Accepted.** Label A2 post-hoc; report both oracles; clarify that Part B's non-tautological result is the win rate vs the re-tuned baseline, not zero regret. | `00615d8` commit; G3 code |
| R6 | G4's IPW/AIPW recovery is an identity under known propensities; the best-of-two verdict can rescue a broken estimator. | High | **Accepted.** Use the worst corrected estimator for the verdict; relabel "selection-correctable" as a known-propensity identity; add post-hoc estimated-propensity and misspecification scenarios if feasible. | `src/v3/g4_selective_labels.py:281–296` |
| R7 | The "22.29% reduces cost" claim needs a positive/negative decomposition; the unconstrained result may share the tail reversal. | High | **Accepted.** Compute the decomposition for the unconstrained comparison; report it in the paper. | Recomputed: signed top 1% = 126.5% of net; absolute top 1% = 103.0% of net |
| R8 | "Partially reliable" is inconsistent with a conjunctive R1–R7 rule. | Medium | **Accepted.** State that the claim is **not reliable under the conjunctive rule**; report the gate profile. | Charter §4, §6 |
| R9 | External validity is not tested. | High | **Deferred, not rejected.** A second dataset (PaySim) was acquired and audited, but the core claims required correction first. The charter's kill rule says to consolidate a boundary result before adding G5. | PaySim feasibility audit; charter §7 |

---

## 3. What the red team got right

1. **The signed-tail denominator is a real defect.** The pre-registration
   specifies the top 1% by absolute paired difference. The code used the signed
   difference. The signed tail is 11.1% fraud and lower-amount; the absolute
   tail is 24.1% fraud and higher-amount. The original paper reported only the
   signed figure; the corrected paper reports both.
2. **The net advantage reverses outside the tail.** For G1a, the signed top 1%
   accounts for 144.6% of the net difference; the other 99% are net worse by
   0.000879 per application. Under the pre-registered absolute definition, the
   top 1% accounts for 107.2% of net and the other 99% are net worse by
   0.000141 per application. Either way, the claim is a concentrated net-cost
   reduction, not a broad improvement.
3. **G1b is not a delay test.** The row sets and labels are identical under
   one- and two-month delays for the H2 split. The result is a split
   sensitivity.
4. **G1a's final comparator was amended after a null design check.** The
   original comparator was degenerate, but the timing means the final result
   is exploratory, not confirmatory.
5. **G4's known-propensity result is an identity.** It quantifies the naive
   bias, not the performance of a correction in a real queue.
6. **G3's A2 oracle is post-hoc.** The capacity-matched oracle is defensible,
   but it was not pre-registered.

## 4. What the red team overstated or got wrong

1. **The capacity-matched oracle comparison.** The review compared the
   **unconstrained** test-tuned two-threshold oracle (0.009129) with the
   **capacity-constrained** policy (0.009923) and concluded the oracle beats the
   policy. That is not a capacity-matched comparison. Re-tuning the same
   baseline family on the test window **under K = 4,550** gives 0.011184, so the
   policy still wins by **11.27%**. The under-utilization critique stands; the
   implied collapse does not.
2. **"The 16.55% is a comparator-construction artifact."** The original
   comparator was degenerate (it selected a 98% review band and its validation
   cost was exactly `K × review_cost`). A1 fixed a construct-validity failure.
   The final result is not cleanly pre-registered, but it is not merely an
   artifact; a capacity-matched test-tuned oracle still gives 11.27%.
3. **"The policy is worse on 99% of rows" without qualification.** True in net,
   but the absolute tail is high-fraud and higher-amount, and the out-of-tail
   net is small under the pre-registered definition. The correct statement is
   "the net gain is concentrated in a small high-cost tail; the rest is
   approximately flat to slightly negative," not "the policy is harmful
   everywhere."

## 5. Changes made in response

- `reports/v3/correction_audit.md` and
  `reports/v3/intermediate/correction_audit.json`: signed and absolute
  top-1% decompositions for the unconstrained, G1a, and G1b comparisons.
- G1 report: original comparator result, A1 disclosure, absolute-tail
  correction, capacity-filling diagnostic.
- G1b report: relabeled as an earlier-split re-development check; delay claim
  removed.
- G3 report: both oracles; A2 labeled post-hoc; Part B clarified.
- G4 report: worst corrected estimator; "known-propensity identity" language;
  real-queue limitation.
- Paper: abstract, results, discussion, threats, and claim ledger corrected.
- README, charter, and research ledger: verdict changed from "partially
  reliable" to "not reliable under the conjunctive R1–R7 rule; documented
  boundary result."

## 6. What did not change

- The 22.29% arithmetic and its paired bootstrap CI.
- The G1a 16.55% point estimate under the A1 comparator.
- The G1b 17.67% point estimate as a split sensitivity.
- The G3 grid arithmetic and the G4 simulation arithmetic.
- The construct correction: BAF is account-opening, not transaction data.

The corrections are about **what the numbers mean**, not about recomputing them
to a more favorable value.
