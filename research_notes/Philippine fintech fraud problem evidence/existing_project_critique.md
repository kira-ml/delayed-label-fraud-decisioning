# Critical evaluation of the existing project (V1/V2/V3 draft)

**Question:** If a fintech data science or ML research team opened this repo,
would they find something they could use, or would they see a course project
about a public dataset?

**Short answer:** The current project is technically competent and unusually
disciplined for a student project, but its problem framing is inward-looking.
It demonstrates method on a public dataset; it does not yet solve a named
operational problem for a named user. That is the gap the flagship must close.

---

## 1. What is genuinely strong

- **Temporal validation and leakage discipline.** Chronological splits,
  preprocessing fit on training folds only, censored month excluded and counted.
  Many industry notebooks get this wrong; this one does not.
- **Cost-sensitive decision framing.** The policy, not the classifier, is the
  unit of analysis. This is the right abstraction for fraud operations.
- **Fair-baseline correction.** The 57.91% vs 0.5 cut-off was recognized as
  inflated and corrected to 22.29% vs the best cost-optimal threshold, with a
  paired bootstrap CI. This is honest and rare.
- **Pre-registered falsification.** Six hypotheses with numeric kill criteria,
  non-findings reported as non-findings, evidence traced to JSON.
- **Calibration and uncertainty.** ECE gate, bootstrap CIs, sensitivity sweep.
- **Tests and reproducibility.** 76 passing tests, deterministic reports.

These are real assets. The flagship should keep them.

---

## 2. What is weak — and why it matters for value

### 2.1 The problem is generic, not named

"A transaction must be approved, reviewed, or blocked in milliseconds, but the
label may not arrive for weeks." This is true, but it is a textbook description
of fraud detection, not a specific problem with a specific owner. It does not
say:

- which institution or market,
- which decision is failing,
- what the current practice is,
- what it costs when the decision is wrong,
- who would use the result,
- why existing methods are insufficient.

A fintech team can read it and say "yes, fraud is hard" without recognizing
their own pain.

### 2.2 The headline was optimized for impact, then corrected

Leading with 57.91% and correcting to 22.29% is honest in the end, but the
sequence signals that the project reached for a striking number first. A
reviewer who sees the correction may trust the project more, but a reviewer who
sees only the first screen may dismiss it as threshold placement. The flagship
must lead with the defensible number and a fair baseline.

### 2.3 The cost matrix is assumed, not estimated

The entire result depends on `fraud_loss_rate`, `false_positive_cost`,
`review_cost`, and `residual_fraud_loss`. These are plausible, but they are not
derived from a real operation, a regulatory schedule, or an industry study. The
sensitivity sweep varies them by 2×, but it does not establish that the values
are realistic. A fintech team will ask: "Where did these numbers come from?"
The answer is currently "we chose them."

### 2.4 One synthetic dataset, one split family

BAF is synthetic (designed to be realistic, but still synthetic). The V2 delay
test uses a different split of the same dataset. There is no independent
replication. The README says "not production estimates," which is honest, but
it also limits the project's claim to a methodological demonstration.

### 2.5 No external user, no adoption signal

There are no interviews, no practitioner feedback, no issue tracker, no
external reader, no downstream use. The "value" is asserted in the README, not
demonstrated by anyone using the artifact. For an open-source flagship, that is
the difference between a portfolio piece and a tool.

### 2.6 Scope is broad but shallow

Six hypotheses, three classifiers, a capacity-aware policy, a drift detector, a
Streamlit app, a paper, a communication kit. Each is competent; none is deep
enough to be the reason someone adopts the project. A flagship needs one sharp
contribution, not seven supporting ones.

### 2.7 The public surface undermines the research

The README begins with course context and a placeholder for co-authors. The
PRODUCT.md describes a non-technical panel watching a projector demo. The
"product" is a course demo, not a fraud-operations tool. This is a symptom of
the deeper issue: the project was designed for a course, then extended for a
portfolio, rather than designed for a user.

### 2.8 V2's falsification mostly defends V1

V2 asks whether V1's advantage survives. Most answers are "yes" (H1, H2),
"confirmed but fragile" (H3), "yes" (H4), or "killed" (H5, H6). The exercise is
rigorous, but it is a defense of an incumbent result, not an investigation of a
real operational failure. A flagship should ask a question whose answer is
genuinely uncertain and whose failure would be informative.

### 2.9 The V3 draft repeats the pattern at a higher level

V3 proposes off-policy evaluation under selective/delayed labels. It is a
stronger research question, but it currently assumes that this is the problem
teams need solved. Without evidence that fraud teams (a) make policy changes
from biased logs, (b) lack a way to correct them, and (c) would use a tool, V3
is a methods project in search of a use case. The current research is testing
that assumption. Do not build until it is confirmed.

---

## 3. What the flagship must do differently

| Requirement | Implication |
|---|---|
| Name a real problem, user, and decision | Cite regulator, industry, and academic evidence; state who feels the pain and what decision changes |
| Make the value legible in 60 seconds | Lead with the problem and the artifact, not the method or the course |
| Provide a usable artifact | Package, CLI/API, docs, examples, tests, license, contribution guide |
| Validate against known ground truth | Simulation + public data + negative controls; no claim without a traceable number |
| Be honest about limits | Separate measured, assumed, and proposed; state what would change the conclusion |
| Be adoptable | Minimal input contract, clear outputs, no proprietary data, permissive license, reproducible examples |
| Be research-quality | A paper with a clear contribution, related work, and a claim ledger |
| Avoid ego | No "we beat X" framing; the value is "here is a tool/protocol that solves a named problem" |

---

## 4. The candidate flagship (to be validated by the research)

**Problem:** Fraud decision policies are evaluated on labels generated by the
current policy, after delays. Teams cannot reliably estimate the value of a new
approve/hold/step-up/block policy from their own logs, yet regulators require
calibration, stress testing, and independent review.

**Artifact:** An open-source policy-evaluation toolkit and logging protocol for
fraud decisioning, with:
- a logged-decision input contract,
- naive/IPW/DR/delay-aware estimators,
- uncertainty and overlap diagnostics,
- an audit-arm design guide,
- a Markdown/HTML report,
- a benchmark on public data with known ground truth,
- a paper.

**Why it is hard to dismiss:** It addresses a named decision (launch/change a
fraud policy), a named constraint (selective/delayed labels), a named
obligation (calibration/audit), and a named user (fraud analytics/model risk).
It ships a usable artifact and a benchmark, not just a result.

**What would kill it:** evidence that teams already have randomized experiments
and mature OPE; that vendors already solve it; that the binding problem is
scam/mule detection; or that the tool's assumptions are infeasible in practice.

---

## 5. What not to do

- Do not add more classifiers, more hypotheses, or more dashboards to V1/V2.
- Do not lead with a headline that a fair baseline can deflate.
- Do not claim production, GCash data, or deployment.
- Do not build a methods library without a named user and decision.
- Do not optimize for course optics or LinkedIn aesthetics.
- Do not preserve V1/V2 out of sunk-cost loyalty; preserve it as an archived
  origin, and let the flagship stand on its own.
