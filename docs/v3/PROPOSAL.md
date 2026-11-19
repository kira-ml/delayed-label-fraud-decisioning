# V3 Proposal — Fraud Policy Evaluation Under Selective and Delayed Labels

> **Status (2026-11-19): SUPERSEDED — do not implement as written.**
> This proposal evaluates a **transaction** approve/review/block policy on BAF.
> BAF is **account-opening** data, not transaction-authorization data, so the
> domain does not match the decision. The corrected flagship framing is in
> [`reports/Philippine fintech fraud problem evidence.md`](../../reports/Philippine%20fintech%20fraud%20problem%20evidence.md):
> **audit-ready evaluation of account-opening fraud policies under selective
> and delayed labels**, with capacity-constrained review. This document is kept
> for history and as the origin of the method.

**Status:** Proposal. Not started.  
**Date:** 2026-11-19  
**Owner:** Ken Ira Lacson Talingting  
**Predecessor:** `delayed-label-fraud-decisioning` v2.1  
**Constraint:** none on method complexity; every method must be justified by the data-generating process, not by appearance.

---

## 1. Why V2 is not the flagship

V2 is strong: 76 passing tests, a cost-sensitive approve/review/block policy, six pre-registered falsification tests, and a fair-baseline correction to **22.29%** vs the best cost-optimal threshold. The **57.91%** figure vs a 0.5 cut-off is disclosed as inflated.

But V2 treats the label problem as **delay and censoring**. The deeper problem is **selection**:

> The logging policy decides which transactions are reviewed, approved, or blocked — and therefore which fraud labels are ever observed. The evaluation sample is not a random sample of the population. It is a sample chosen by the policy being evaluated.

That means the standard offline evaluation can be biased in a direction that flatters the incumbent policy. A new policy may look better or worse than it is, and model/policy rankings can flip.

V2 tests robustness. V3 asks whether the **evaluation itself is trustworthy** when labels are selective and delayed.

---

## 2. V3 thesis

> **When the policy chooses its own labels, standard offline evaluation is biased. V3 measures that bias, compares estimators that correct it, and gives teams a tool and a logging protocol to evaluate fraud policies from their own logs.**

This is an **off-policy evaluation** project for fraud decisioning, not another fraud classifier.

The question:

> Given logged decisions, delayed labels, and a known or reconstructable logging policy, can we estimate the value of a new fraud policy without randomized experiments — and when does the estimate become unreliable?

A fintech team can use the answer immediately: log the right fields, keep a small random audit arm, check overlap, and report a corrected policy value instead of a naive one.

---

## 3. Why this is valuable to a fintech team

Fraud teams rarely have randomized experiments. They have logs:

- prior decisions (approve / review / block),
- delayed labels for some transactions,
- no labels for many others,
- and a new model or policy they want to evaluate.

The naive approach — evaluate on the labeled subset — is biased because the labeled subset was chosen by the old policy. V3 provides:

1. **A measurement of the bias** under realistic logging policies and delay regimes.
2. **A comparison of estimators**: naive, inverse propensity weighting (IPW), doubly robust (DR), and delay-aware IPCW/survival variants.
3. **A tool** that takes a logged decision table and a candidate policy, and returns a policy-value estimate with uncertainty and overlap diagnostics.
4. **A logging protocol**: what to record so the evaluation is possible — propensities, decision timestamps, label timestamps, and a small random audit arm.
5. **A practical warning**: when positivity fails, no estimator can save you; the tool says so.

That is a real, reusable contribution. It is not “another fraud model.”

---

## 4. Research questions

1. How large is the bias of naive policy evaluation under realistic selective-label and delayed-label regimes?
2. Which estimator — IPW, DR, IPCW, or a combined estimator — is most robust across logging policies, delay, and capacity?
3. Do model or policy rankings flip between naive and corrected evaluation?
4. How much does a small random audit arm (0.5%, 1%, 2%) reduce bias and improve overlap?
5. How do positivity/overlap violations affect the estimate, and can the tool detect them?
6. Do the conclusions replicate across two public fraud datasets?

A well-supported null — “the bias is small under this logging policy” — is a valid result if the simulation and assumptions are sound.

---

## 5. What V3 will build

### A. Simulation benchmark

Use a public dataset with known labels as ground truth. Simulate a **logging policy** and an **observation mechanism**:

- Logging policy: a baseline score + cost matrix + capacity chooses approve/review/block.
- Observation: labels are observed with action-dependent probability and delay; some labels are censored at the evaluation cutoff.
- Random audit: a small fraction of all decisions is labeled regardless of action.
- Candidate policy: a new score/threshold; estimate its value from the logged data; compare with the ground-truth value.

This gives a controlled setting where bias, variance, CI coverage, and rank flips can be measured exactly.

### B. Estimators

- **Naive:** mean cost on the labeled subset.
- **IPW:** inverse probability of observation weighting.
- **DR:** outcome model + propensity weighting; cross-fitted to reduce overfitting.
- **IPCW / delay-aware:** account for censoring by time since decision.
- **Audit-only:** estimate from the random audit arm; unbiased but high variance.

Start with naive, IPW, DR. Add IPCW if delay is a core factor. Cross-fitting is optional but recommended for DR.

### C. Open-source tool

**Repo:** `fraud-policy-eval`  
**Package:** `fraudlab`

Input contract:

| Column | Meaning |
|---|---|
| `decision` | logged action (approve/review/block) |
| `score` | logging-policy score |
| `label` | observed fraud label (may be missing) |
| `amount` | transaction amount |
| `decision_time` | when the action was taken |
| `label_time` | when the label arrived (if observed) |
| `propensity` | probability of observation, if known |
| `audit` | whether the row was in the random audit arm |
| `segment` | optional |

CLI:

```bash
fraudlab policy-report \
  --log logged.csv \
  --policy new_scores.csv \
  --config costs.yaml
```

Outputs:

- estimated policy value and uncertainty,
- naive vs corrected comparison,
- overlap/positivity diagnostics,
- bias warning when assumptions fail,
- recommended audit size,
- a Markdown/HTML report.

The tool does **not** train the candidate policy. It evaluates it. That is the point: a team can bring its own scores and logs.

### D. Paper

**Working title:** *When the policy chooses its own labels: selective-label bias in fraud policy evaluation.*

Sections:

1. Problem: logged fraud labels are selected by prior decisions and delayed.
2. Data-generating process and assumptions.
3. Estimators and simulation design.
4. Results: bias, variance, coverage, rank flips, audit value.
5. Replication.
6. Logging protocol for practitioners.
7. Limitations and what would change the conclusion.

Add a claim ledger: measured, pre-registered, post-hoc, non-finding, limitation.

---

## 6. Assumptions to state explicitly

- **Known or reconstructable logging policy.** If propensities are unknown, the problem is harder; the tool should require or estimate them.
- **Positivity/overlap.** The candidate policy must not depend on regions where the logging policy never observes labels.
- **No unmeasured confounding of label observation**, or a random audit arm that identifies the bias.
- **Consistency.** The observed label is the label the policy would have received.
- **Delay mechanism is measurable.** Label timestamps and censoring cutoff are recorded.

The paper must not claim causal deployment effects beyond these assumptions. It estimates policy value under a stated observation model.

---

## 7. Experimental design

### Factors

| Factor | Levels |
|---|---|
| Logging policy | strong baseline, weak baseline, random-ish |
| Candidate policy | same family, better model, different threshold |
| Label delay | 1, 2, 3 months |
| Review capacity | 1%, 2%, 5%, 10% |
| Audit arm | 0%, 0.5%, 1%, 2% |
| Dataset | BAF primary; IEEE-CIS or PaySim replication |

### Metrics

- Bias: estimated value minus ground-truth value.
- RMSE.
- 95% CI coverage.
- Rank correlation between estimated and true policy rankings.
- Overlap diagnostics: propensity range, effective sample size.
- Cost of misranking: expected loss from choosing the wrong policy.

### Headline analyses

1. **Bias curve:** naive vs corrected estimate as delay and capacity change.
2. **Estimator comparison:** which estimator is robust across logging policies.
3. **Rank flips:** when does the naive evaluation choose the wrong policy?
4. **Audit value:** how much does a 1% random audit buy?
5. **Overlap failure:** what happens when the candidate policy explores unseen regions?

---

## 8. Data

- **Primary:** Bank Account Fraud (BAF) `Base.csv` — public, 1M rows, month-level timestamps, known labels.
- **Replication:** IEEE-CIS Fraud Detection or PaySim. One replication, not both, unless time allows.
- No sensitive data; no claim of GCash data.
- Data cards: license, base rate, timestamp semantics, synthetic vs real, known limitations.

---

## 9. 90-day plan

| Period | Work | Output |
|---|---|---|
| **Dec 1–14** | Freeze V2.1; write proposal; data audit; define logging/observation simulation; pre-register hypotheses | Proposal + frozen V2 tag |
| **Dec 15–31** | BAF simulation; naive vs IPW vs DR; first bias results | Pilot report |
| **Jan 1–15** | Add delay/IPCW; audit-arm sweep; overlap diagnostics | Estimator comparison |
| **Jan 16–31** | Package CLI/report; tests; docs; one external reader | `fraudlab` v0.1 |
| **Feb 1–15** | Replication dataset; rank-flip analysis | Replication results |
| **Feb 16–28** | Paper draft; claim ledger; practitioner logging guide | Paper v1 |
| **Mar–Apr** | Polish, release, applications, interviews | v1.0 |

---

## 10. Success criteria

- The simulation shows a **material bias** in naive evaluation under at least one realistic regime — or a well-supported null.
- At least one estimator is robust across logging policies and delay regimes, with honest failure modes.
- The tool produces a policy-value report with uncertainty and overlap diagnostics in under 10 minutes.
- A team can see what to log to make the evaluation possible.
- The paper is clear enough for a non-specialist and honest about assumptions.
- Two external readers try the tool and give feedback.

---

## 11. Kill criteria

| Trigger | Action |
|---|---|
| **2026-12-31:** naive vs corrected bias is negligible in the pilot | The premise is weak; pivot to the decision-value benchmark (model/delay/capacity/cost) |
| **2027-01-15:** estimators cannot recover the true value even with a 2% audit | Narrow to a diagnostic/checklist paper; do not force a method |
| **2027-02-15:** replication dataset not feasible | Use one dataset; state the limitation |
| **Overlap is always violated** | The problem is ill-posed; report the conditions under which evaluation is possible |
| **A method requires assumptions you cannot state** | Cut it |
| **Health/applications conflict** | Prioritize applications |

---

## 12. Versioning

- Tag the existing repo **`v2.1.0`**.
- Add `ARCHIVE.md`: “This repo is the single-dataset delayed-label case study. The generalized policy-evaluation benchmark is `fraud-policy-eval`.”
- New repo for the package/benchmark; link back to V2 as the origin.
- Do not rewrite or delete V2.

---

## 13. Risks

- **The bias may be small.** If so, the project loses its premise. The December pilot is the cheapest test.
- **The simulation may be too artificial.** Use realistic action-dependent observation, delay, and audit; state the limits.
- **The method may be seen as causal overreach.** Frame it as policy-value estimation under a stated observation model, not a causal deployment claim.
- **Too many estimators.** Start with naive, IPW, DR; add IPCW only if delay is central.
- **Tool adoption.** The CLI/report must be genuinely easy; the logging protocol is the practical hook.
- **Course optics.** V2 is the origin; V3 must be clearly individual, open-source, and documented.

---

## 14. First pilot — two weeks

Before building the package:

1. Take BAF.
2. Define a logging policy: baseline score + capacity + cost matrix.
3. Simulate labels observed with action-dependent probability and a one-month delay.
4. Add a 1% random audit arm.
5. Evaluate a candidate policy with naive, IPW, and DR.
6. Compare with the ground-truth value.

**Decision rule:** if the naive bias is material (say, more than 5% relative to the policy’s value) or the policy ranking flips, the project has a real premise. If not, pivot to the decision-value benchmark.

This pilot is the most important step. Do not build the full package before it.
