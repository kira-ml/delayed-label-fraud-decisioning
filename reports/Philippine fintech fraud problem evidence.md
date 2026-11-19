# Flagship Decision Memo — Audit-Ready Onboarding Policy Evaluation

**Date:** 2026-11-19
**Owner:** Ken Ira Lacson Talingting
**Status:** Recommendation for approval. No implementation committed yet.
**Evidence base:** six parallel reviews (regulatory, BSP thematic review, operations, loss landscape, literature, vendor capabilities) plus a framing comparison and a critical audit of V1/V2/V3.
**Evidence files:** `research_notes/Philippine fintech fraud problem evidence/`

**What changed from the first draft of this memo.** The first draft recommended transaction alert triage. The framing review then established that BAF is **account-opening** data, not transaction authorization data. The transaction framing would have been a fatal validity gap. This version corrects the decision unit to account opening and keeps the same measurement-layer method.

---

## 0. The decision

**Do not continue V3 as a transaction-authorization project on BAF.**

Adopt this flagship:

> **Who Gets Onboarded? Audit-Ready Evaluation of Account-Opening Fraud Policies under Selective and Delayed Labels.**

Build an open-source **measurement layer** for the decision a bank or e-wallet already makes — whether to **approve, review, or reject a new account** — not another fraud classifier, not another OPE library, and not another dashboard.

The product is an **onboarding policy change memo generator** and audit toolkit. It takes a logged application table and a candidate onboarding policy, and returns:

1. an estimate (or bounds) of the policy's value,
2. the uncertainty and the assumptions it depends on,
3. selection, overlap, and label-maturity diagnostics,
4. the review-capacity trade-off and the audit sample needed,
5. an audit-ready memo separating **measured**, **assumed**, and **unverifiable** claims.

The one-line pitch:

> *"Your onboarding change note says the new policy will catch more fraud without rejecting more good customers. This tool tells you whether that number survives the fact that rejected applicants have no outcome, approved accounts are labeled late, and review capacity is finite — and what it would take to make the estimate defensible."*

---

## 1. The correction that changes the project

The previous V1/V2/V3 work treats BAF as **transaction authorization** data. It is not.

**BAF is one million online bank account-opening applications** with a ~1.1% fraud rate, eight months of applications, and identity-theft/fictional-identity fraud modes. The dataset paper describes it as generated from an anonymized, real-world **bank account opening fraud detection** dataset (Jesus et al., NeurIPS 2022, arXiv:2211.13358).

The current project uses `proposed_credit_limit` as a transaction-amount proxy and evaluates a transaction approve/review/block policy on account-opening rows. A reviewer who knows BAF will ask the fatal question: **why is a transaction policy being evaluated on account-opening applications?**

The fix is not to abandon the method. It is to move the decision unit to the one the data actually measures: **the account application**.

This also preserves the strongest parts of the existing work:

- V1's cost-sensitive decision framing becomes **approve / review / reject** for onboarding.
- V2's review-capacity study becomes **onboarding review capacity**.
- V3's selective-label simulation becomes **policy-induced selection in onboarding**, which is the setting's native problem.
- The 22.29% fair-baseline discipline carries over as the standard for a defensible estimate.

**Pombal et al. (2022)** already used account-opening fraud as the case study for selective labels and performative prediction (ICML 2022 Workshop, arXiv:2206.13183). That is a precedent, not a competitor: they study bias and fairness in performative prediction; they do not provide a policy-evaluation toolkit, delay-aware estimator comparison, capacity layer, audit design, or public benchmark. That is the gap.

---

## 2. The documented problem

This is not a manufactured scenario. It is documented in Philippine regulation, the regulator's own thematic review, company operations, the vendor market, and the academic literature.

### 2.1 The regulator created an obligation to prove an onboarding policy is adequate — with data the mandated schema does not capture

**BSP Circular No. 1170 (2023)** governs eKYC and digital identity proofing/authentication, including anti-fraud and cyber-security processes for AML/CFT. It is the regulatory frame for account opening.

**BSP Circular No. 1213 (approved 22 May 2025; effective 25 June 2025)** requires:

- automated and real-time fraud monitoring and detection;
- a Fraud Management System (FMS) for covered BSFIs;
- rule-based **and machine-learning** approaches;
- **"constant calibration … through continuous data analysis, risk assessments, adaptive rule adjustments, machine learning refinements, regular stress testing, independent review and audits, and proactive monitoring of fraud patterns"**;
- at least **5 years** of tamper-protected transaction logs with **11 minimum fields**.

The 11 mandated fields are: sender name/account, date/time, amount/currency, receiving institution, recipient name/account, unique reference, payment-instruction mode, authentication mode, non-financial information, channel, and network/hardware/software information.

**None of the 11 fields is the decision taken, the score, the propensity, or the label/review outcome.** A team can satisfy the logging rule and still be unable to evaluate its own onboarding policy.

### 2.2 The regulator's own thematic review names the problem

**BSP Project Sapiens: Thematic Review on AI and Machine Learning in Financial Services (2024)** found:

- The **top AI use case** is "Patterns and Anomalies," usually **fraud and AML** (25 of 48 respondents).
- 40% have deployed AI/ML in production; 46% use external models from outsourced service providers.
- The bias taxonomy explicitly includes **Sampling Bias** and **Labelling Bias**.
- **Six of ten** deep-dive institutions perform AI model validation both during development and on an ongoing basis; a handful have not formally included periodic validation for deployed AI.
- Only a few include AI model development and data management in Internal Audit and Compliance; **some banks only include select critical use cases (e.g., credit/lending)** — fraud may be outside the audit perimeter.
- "The methodology for labeling … must be systematic and must also be documented."
- "Only two (2) [of ten] have demonstrated Stage 2 maturity with approved guidelines and enforced practices" for responsible AI.

This is the regulator saying: fraud is the top AI use case, sampling and labelling bias are named risks, validation is uneven, and labeling must be documented. The project addresses exactly that.

### 2.3 The law ties inadequate controls to restitution

**RA 12010 (AFASA), Section 6:** institutions that fail to employ adequate risk management systems and controls are liable for **restitution of funds**; **"Conviction shall not be a prerequisite to the restitution of funds."**

This converts "we cannot demonstrate the new onboarding policy is better" from a modelling inconvenience into a balance-sheet exposure.

### 2.4 The label structure is selective by construction

An account application can be labeled only through a few doors. The table below is **derived** from the account-opening setting and the operations evidence; the exact clocks inside a given bank are not public.

| Door | Who creates the label | Typical delay | Selection |
|---|---|---|---|
| Application review / KYC disposition | Onboarding analyst; QA'd | Minutes to days | Only applications the incumbent policy reviewed |
| Post-approval fraud detection | Fraud ops / customer report | Days to months | Only approved accounts that are used and detected |
| Customer complaint / dispute | Customer; support/fraud | Days to weeks | Only customers who notice and report |
| Mule / AFASA investigation | Bank + law enforcement/regulator | Weeks to months | Only accounts that surface through FMS or complaints |
| Rejected applicant | **No outcome** | Never | The rejected population is unobserved |

The denominator is unobservable: applications never reviewed and never reported have no label. This is the selective-label problem, and account opening is the cleanest example of it.

### 2.5 The harm narrative is local and documented

- **Social engineering, account takeover, and identity theft = 76% of reported cyber-fraud losses in H1 2025** (BSP data reported by BusinessWorld/Philstar).
- **BPI: social engineering is ~39% of fraudulent transactions and ~36% of fraud-related losses** in Philippine banking (October 2026).
- **AMLC: 821,279 money-mule-related suspicious transaction reports worth PHP 510.17 billion** (Q1 2016–Q1 2022).
- **GCash blocked four million accounts in 2023**; over 900,000 in Q1 2023 alone.
- **APAC synthetic identity data rose 142% year over year** (Sumsub, reported by Fintech News PH).
- **BSP consumer complaints: 70,112 in 2024 → >120,000 in 2025** (+72.6%); only **41.2%** of 2024 escalated complaints were resolved fully in the complainant's favour.

Fraudulent onboarding is the entry point for mule accounts and scams. A stricter onboarding policy can reduce fraud but also reject legitimate, often lower-income applicants — a financial-inclusion harm. That trade-off is exactly what a cost-sensitive policy evaluation should measure.

### 2.6 The operational gap is real, but it is not "no evaluation"

Public evidence comes from Philippine **fraud** teams, not specifically from onboarding/KYC teams. The same three-layer stack (decision strategy, analytics/ML, operations) applies; the onboarding adaptation below is an inference, not a direct observation.

Philippine fraud teams already:

- monitor **FPR, fraud rate, and operational impact** (GCash Fraud Analytics Manager posting);
- document strategy changes with **business justification, expected impact, and approvals** (same);
- QA **how detections were handled**, not just model accuracy (GCash);
- harvest investigation outputs **for strategic analytics** and QA investigation accuracy (Maya);
- track monthly targets and rule performance (UnionBank, SeaBank);
- prepare data for **Compliance, Internal Audit, and regulators** (SeaBank);
- run 24/7 shift teams and, in UnionBank's case, branch-based manual investigation.

What is missing is the step from **monitoring** to **counterfactual comparison**:

> *Would a different onboarding threshold or review policy have produced better outcomes across the applicants we never reviewed or rejected?*

No public Philippine posting, document, or vendor page reviewed mentions backtesting, champion–challenger, shadow mode, holdouts, propensity logging, or randomized audit arms. That is a search-based absence, not proof of absence — but it is consistent with the rules-and-monitoring language that does appear.

### 2.7 The vendor market leaves the measurement layer open

A capability review of 18 vendors found:

- **Replay backtesting is commoditized** (IBM, Alloy, Sardine, Unit21; claimed by Feedzai/SAS).
- **Champion–challenger is live traffic splitting**, not causal estimation.
- **Randomized audit arms are essentially absent as a product feature.** Stripe is the only detailed public implementation (randomly allow a fraction of would-be-blocked transactions, log propensity, weight by 1/propensity). Sardine discusses 1% control groups as an advanced practice requiring scale and loss budget.
- **No vendor publicly documents** propensity logging as a first-class field, label-delay distributions, overlap/ESS diagnostics, audit-power/loss-budget tooling, capacity-constrained triage optimization, or an audit memo separating measured/assumed/unverifiable claims.
- **No fraud-specific OPE library exists.** General OPE (Open Bandit Pipeline, SCOPE-RL), causal (EconML, DoWhy), and credit reject inference (`rejectkit`) exist, but none combines fraud actions, delay, selection, and capacity.
- `rejectkit`'s own benchmark warns that selection corrections can **hurt** under MNAR (naive AUC 0.749 vs oracle 0.820). A credible tool needs negative controls and honesty checks, not just an estimator.

**Precise gap:** existing tools answer *"what would this rule have done to the events we already logged?"* and *"which version does better live?"* They do not answer *"what is the value of a policy that would have changed which applications were reviewed, approved, rejected, and labeled — when labels arrive late and only for a selected subset?"*

### 2.8 The literature confirms the joint problem is open

The targeted review of 25 primary sources found:

- **Selective labels** are well established (Lakkaraju et al. 2017; Kleinberg et al. 2018; Ensign et al. 2018; Perdomo et al. 2020), but the established remedies identify **relative** performance or rely on quasi-random assignment; they do not solve a new policy with no overlap.
- **Reject inference** in credit scoring has a weak empirical track record (Crook & Banasik 2004; Ehrhardt et al. 2021); recent work shifts value to **evaluation-side correction and controlled exploration** (Kozodoi et al. 2025; Scarone & Baeza-Yates 2026; 2–5% exploration can diagnose the loop). This is the closest analogue to account-opening selection.
- **PU learning** is identifiable under SCAR, but fraud violates SCAR; **calibration is fragile** while ranking can survive (Bourazas et al. 2026).
- **Delayed feedback** is modelable, but fraud feedback is delayed, censored, corrupted, and counterfactually missing (Chapelle 2014; Dal Pozzolo et al. 2015; Vernade et al. 2017; Dhama 2026). Dhama's theory says reporting quality and dispute-process quality can matter more than model complexity.
- **OPE** is mature but its core assumptions — positivity, unconfoundedness — are exactly the ones fraud violates; Namkoong et al. (2020) show small per-decision confounding can heavily bias OPE, using human fraud screening as the motivating example.
- **No peer-reviewed fraud-specific paper evaluates a policy or intervention with a counterfactual design.** The closest are cost-sensitive PU learning, value-based thresholding, and delayed-label alerting. Alert-triage work optimizes ranking/queue efficiency, not intervention value.
- **Pombal et al. (2022)** use account-opening fraud as the selective-label/performative-prediction case study, but do not provide a policy-evaluation toolkit, delay-aware estimator comparison, capacity layer, audit design, or benchmark.

**The strongest case against the project:** if the target policy has no overlap with the logging policy, and no audit/exploration data exist, no estimator can recover a calibrated policy value without strong assumptions. A credible project must do one of three things:

1. prove **bounds** under explicitly stated assumptions,
2. design and cost an **audit arm**, or
3. restrict claims to **ranking/relative performance**.

This is the research contribution, not a limitation to hide.

### 2.9 The competitive landscape

The core selective-label idea is no longer novel at the idea level:

- **OSCAR** (Intesa Sanpaolo AI Research; ICAIF 2026): certified online learning for auditable financial screening under selective and delayed labels.
- **Beyond Holdout Error** (Bloomberg LP; ICAIF 2026): a layered framework showing estimator rankings can reverse under selective labels.
- **DOiT** (KFTC/KAIST; ICAIF 2026): better money-flow ranking can coexist with worse account selection in AML review.
- **The Alert-Feedback Trap** (ICAIF 2026): drift-adaptive fraud detectors fail under realistic label feedback.
- **Cost-Sensitive Top-K Review** (Zhang et al., 2026): ranked scores to review queues under capacity and case-level costs.
- **A Standardized Training and Evaluation Protocol for Sequential Fraud Detection** (Mašková & Šmídl; ICAIF 2026): model training/evaluation protocol and code.

The project must not compete on "a new selective-label estimator." It must compete on the **account-opening application, the logging schema, the audit design, the capacity layer, and the usable memo** — the applied measurement layer that these papers do not ship.

---

## 3. The problem statement to build around

> **A bank or e-wallet must decide whether to approve, review, or reject a new account. The incumbent onboarding policy determines which applications are reviewed and therefore which fraud outcomes are ever observed; approved accounts are labeled only if fraud is detected later, and rejected applicants have no outcome at all. BSP Circular 1170 (eKYC), AFASA (money muling/social engineering), and BSP Circular 1213 (FMS calibration, stress testing, independent review/audit) require the institution to demonstrate that its controls are adequate — but the labels are selective and delayed, and the mandated log schema does not capture the decision, score, or outcome. As a result, the "expected impact" of a new onboarding policy is estimated on the reviewed/approved subset the incumbent policy produced, and no one can tell whether a stricter policy reduces fraud without disproportionately rejecting legitimate applicants, or whether the estimate would survive an audit.**

The buyer: **onboarding/decision strategy, KYC operations, model risk, compliance.**

The decision: **approve or reject a policy change; set review capacity; defend the control to internal audit or BSP.**

The cost of being wrong: **fraud losses and mule accounts, unnecessary rejections and inclusion harm, restitution exposure under AFASA s.6, and an audit finding.**

---

## 4. The solution

### 4.1 Product shape

An open-source Python package and CLI, `onboarding-audit`, that generates an **audit-ready policy change memo** from an application decision log.

```
onboarding-audit report \
  --log applications.parquet \
  --candidate candidate_scores.parquet \
  --capacity 0.02 \
  --costs costs.yaml \
  --audit-design \
  --out memo.md
```

### 4.2 Input contract

| Group | Fields |
|---|---|
| BSP 1213 floor (transaction/payment context) | sender, recipient, timestamp, amount/currency, reference, payment mode, auth mode, channel, device/IP/browser |
| eKYC context | application_id, applicant features, document type, identity-verification result, liveness/face-match result, device/phone/email signals, PhilSys/eKYC flags |
| Decision | `action` (approve / review / reject / step-up), `score`, `model_version`, `threshold_version`, `decision_time` |
| Observation | `reviewed` (0/1), `propensity` or `audit_flag`, `review_outcome`, `review_time` |
| Label | `label` (account-opening fraud), `label_time`, `label_source` (review / post-approval detection / customer report / mule investigation), `censoring_reason` |
| Context | `segment`, `amount`/exposure, `capacity_bucket`, `channel` |

The tool validates the schema and tells the team exactly which fields are missing for which estimator.

### 4.3 Estimators and diagnostics

- **Naive**: fraud rate on reviewed/labeled applications.
- **IPW**: inverse probability of review/observation; known from the logging policy or audit design.
- **DR**: cross-fitted outcome model + IPW residual; doubly robust under stated assumptions.
- **Delay-aware**: IPCW/survival for unresolved labels; label-maturity curves.
- **Bounds**: partial identification when overlap is weak or propensities are unknown; report what can and cannot be inferred.
- **Capacity-constrained review**: value of a review policy at `K` reviews; fraud caught per reviewer; legitimate applicants rejected; cost-sensitive trade-off.
- **Diagnostics**: propensity range, ESS, fraction with `e < 0.01`, label maturity, source mix, negative controls, MAR/MNAR sensitivity.
- **Audit designer**: required random post-hoc verification sample for a target precision/power; review cost; expected value of the audit. **Do not randomize approvals or rejections** — that would deliberately onboard fraud or exclude legitimate customers; randomize **post-hoc verification** of approved applications and **shadow scoring** of rejected applications.

### 4.4 Output

A memo with five sections:

1. **Decision** — the policy, capacity, and comparison.
2. **Estimate** — point estimate or bounds, uncertainty, and the estimator used.
3. **What would change it** — overlap, label delay, unmeasured confounding, cost assumptions, inclusion impact.
4. **Audit recommendation** — sample size, cost, and legal design (post-hoc verification/shadow scoring, not random approvals/rejections).
5. **Claim ledger** — measured / assumed / unverifiable.

This is the artifact a strategy owner can attach to an approval, a model-risk review, and an audit response.

### 4.5 Benchmark

A public benchmark with known ground truth:

- **Datasets:** BAF `Base.csv` (primary, account-opening applications), FiFAR (capacity layer with 50 synthetic analysts and review constraints).
- **Logging policies:** incumbent score + review capacity 1/2/5/10%; stricter/looser onboarding; random.
- **Observation:** review-based labels, post-approval detection, customer reports, mule investigations; delay mixture calibrated to PH-like clocks (days/weeks/months); censoring at the cutoff.
- **Candidate policies:** better model, different threshold, stricter review, looser review.
- **Estimators:** naive, IPW, DR, delay-aware, audit-only, bounds.
- **Metrics:** bias, RMSE, coverage, rank flips, cost of misranking, audit cost, legitimate-applicant rejection rate.
- **Negative controls:** full observation (all estimators unbiased), full audit, label permutation, no-leakage.

No public benchmark for **account-opening policy evaluation under selective/delayed labels** currently exists. The sequential-fraud benchmark from ICAIF 2026 evaluates models, not policy value.

### 4.6 Research contributions

1. **Formalization** of audit-ready account-opening policy evaluation: policy-induced selection + delayed/censored labels + capacity constraints + eKYC/legal log schema.
2. **Estimator comparison** under realistic PH-calibrated delay and observation mechanisms, including when correction hurts (the reject-inference warning).
3. **Audit value**: how much random post-hoc verification is needed, what it costs, and when logs-alone bounds are enough.
4. **A logging schema** that extends BSP 1213's 11 fields and BSP 1170's eKYC context with the missing decision/observation/label fields.
5. **A public benchmark** for account-opening policy evaluation, not model accuracy.
6. **A practical tool and audit memo** that upgrades the onboarding strategy change note already used in industry.

---

## 5. Why this is hard to dismiss

| Test | Why it passes |
|---|---|
| **Is the problem real?** | BSP 1170 eKYC, BSP 1213 calibration/audit, AFASA s.6 restitution; BSP Project Sapiens names sampling/labelling bias; operations confirm expected-impact estimates and selective labels. |
| **Is it documented in the Philippines?** | Primary regulation, the regulator's own thematic review, company job postings/prospectus, and independent reporting. |
| **Does the data match the decision?** | BAF is account-opening data; the decision is approve/review/reject; the label is account-opening fraud. This fixes the V1/V2 domain mismatch. |
| **Is it already solved?** | Vendors sell replay and champion–challenger, not selection/delay-aware policy evaluation or audit-arm design. No fraud-specific OPE library exists. |
| **Is the research novel?** | Pombal et al. use the setting for selective labels/performative prediction, but no policy-evaluation toolkit, delay-aware comparison, capacity layer, audit design, or benchmark. |
| **Can a team use it?** | It fits the change-note/audit-pack pattern they already produce; the onboarding version is the adaptation. It does not require a new experiment platform. |
| **Is it feasible?** | Public BAF + FiFAR; existing OPE primitives; 90 days with a tight MVP. |
| **Is it honest?** | It reports bounds when identification fails, designs an audit when needed, and separates measured/assumed/unverifiable. |
| **Is it ego-driven?** | It does not claim a new fraud detector or a better model; it claims a missing measurement layer for a decision teams already make. |

---

## 6. Why not the alternatives

| Framing | Verdict | Reason |
|---|---|---|
| **B. Scam/APP intervention evaluation** | Best problem, worst data — future extension | 76% of losses, AFASA, BSP 1215; but no public intervention logs. A 90-day project would be a simulation with assumed effect sizes. Use as the opening motivation and future extension if a bank/e-wallet partner provides warn/delay/step-up/hold data. |
| **C. Transaction alert triage** | Safe fallback (C+A) | Feasible with FiFAR/IEEE-CIS, but BAF is not transaction data; L2D is crowded; less locally distinctive. Use if the account-opening pilot shows the selective-label premise is weak. |
| **D. Money-mule / network detection** | Reject as flagship | AFASA and BSP 1213 make it salient, but 2026 production papers already report 89% yield / 83% precision; no PH graph data; crowded. |
| **E. Model-risk validation** | Governance hook only | BSP 1213 is an FMS circular, not MRM; the MRM guidelines are a June 2025 draft, not final. Useful for the "why a bank cares" section, not the research core. |
| **F. Account-opening detection alone** | Incomplete | "Can we detect fraudulent applications?" is a standard classifier. The research question is "can we evaluate a new onboarding policy when the incumbent policy chooses its own labels?" That is A+F. |
| **G. Customer friction / false-positive optimization** | Cost parameter | No public friction labels; fold into the cost matrix. |

---

## 7. Ninety-day plan

| Phase | Days | Work | Deliverable |
|---|---|---|---|
| **0. Archive and frame** | 1–3 | Tag V2.1.0; write `ARCHIVE.md`; freeze the new problem statement | Archived V2; problem spec |
| **1. Evidence and schema** | 4–14 | BAF/FiFAR data audit; define actions and costs; eKYC/1213 logging schema; audit-design note; pre-register hypotheses; PH evidence brief | `SCHEMA.md`, `AUDIT_DESIGN.md`, `PILOT_SPEC.md` |
| **2. Pilot** | 15–30 | BAF account-opening DGP; logging policy; action-dependent review/observation; 1-month delay; 1% audit; naive/IPW/DR; bias and rank flips | Pilot report + go/no-go |
| **3. Delay and capacity** | 31–45 | IPCW/delay-aware estimators; capacity layer with FiFAR's 50 analysts; review-capacity sweep; diagnostics | Estimator/capacity report |
| **4. Tool and memo** | 46–60 | Package, CLI, input validation, report template, tests, docs, examples; two external readers | `onboarding-audit` v0.1 |
| **5. Replication and paper** | 61–90 | FiFAR-only capacity study or second public dataset; sensitivity; paper draft; claim ledger; release; interview walkthrough | Paper v1 + public repo |

**Minimum viable flagship:** BAF pilot + naive/IPW/DR + capacity layer + audit designer + memo + tests + docs. FiFAR capacity study and paper are stretch, not prerequisites for the release.

---

## 8. Success metrics and kill criteria

### Success metrics

- A strategy/KYC analyst can run the tool on a sample log and get a memo in **under 30 minutes**.
- The pilot shows **material naive bias** and/or at least one **rank flip** under a realistic PH-like regime — or a well-supported null.
- At least one estimator or bound is **honest about when it fails**; the memo says so.
- The audit designer gives a **defensible sample size and cost** for a target precision.
- **Two external readers** (a fraud/KYC practitioner and a researcher) can explain the problem, the estimate, and the limitations after reading the memo.
- The repo has docs, tests, examples, a license, and a reproducible benchmark.

### Kill criteria

| Trigger | Action |
|---|---|
| **Day 14:** the account-opening reframing cannot be defended (BAF labels not selective enough, cost model arbitrary) | Pivot to C+A with FiFAR; keep the estimator work |
| **Day 30:** naive relative bias ≤5% and no policy-rank inversion in the pilot | The A premise is weak; pivot to a descriptive decision-value benchmark or C+A |
| **Day 45:** no corrected estimator achieves ≤5% relative bias and ≥80% CI coverage even with a 2% audit | Narrow to a diagnostic/checklist paper; do not force a method |
| **Day 60:** two external readers cannot use the CLI/report | Drop the tool; keep the paper and protocol |
| **Day 75:** replication is not feasible | State it as a limitation; do not add scope |
| **Any time:** asked to claim PH production data, GCash data, or a causal deployment effect | Stop; rewrite the claim |
| **Any time:** the only way to get data is to scrape or use PII | Stop; the project is public-data only |

---

## 9. Risks and open questions

| Risk / open question | Why it matters | Mitigation |
|---|---|---|
| **No public PH account-opening logs** | The empirical claim is simulation-based | Use BAF/FiFAR; calibrate to PH/industry parameters; state the limitation in the first paragraph |
| **No public PH review capacity, alert volumes, or label delays** | Parameters are asserted, not measured | Treat as elicitation parameters; run a sensitivity grid; interview 3–5 practitioners if possible |
| **No public evidence of PH champion–challenger/shadow/audit practice** | The gap could be smaller than it appears | Frame as a protocol/tool, not a claim about current practice; ask in interviews |
| **Cost of rejecting a legitimate applicant is not in BAF** | The inclusion trade-off is central | Build an explicit cost parameter; sensitivity-test it; report the rejection rate separately |
| **BAF is synthetic** | External validity is limited | State it; use IEEE-CIS/PaySim only as a transaction extension, not the primary claim |
| **FiFAR analysts are synthetic** | Human-behavior claims are discounted | Use FiFAR for capacity mechanics, not for claims about real analyst bias |
| **Pombal et al. (2022) precedent** | A reviewer may say the setting is already studied | Differentiate: they study bias/fairness in performative prediction; this project provides the toolkit, delay-aware comparison, capacity layer, audit design, and benchmark |
| **MRM framework is still a draft; BSP AI governance is voluntary** | Do not overclaim a binding mandate | Rest the argument on BSP 1170, 1213, and AFASA s.6; cite MRM as draft |
| **NPC, not BSP, is the binding explainability/fairness regime** | A BSP-only framing would be legally wrong | Include NPC Advisory 2024-04 and Circular 2022-04 |
| **The GCash "feedback loop" job post is c. 2022** | Date inflation would undermine credibility | Cite it as historical role design, not current practice |
| **13% vs 30% unauthorized-transaction share conflict** | Do not pick a number to fit the story | Report both and the denominator problem |
| **GASA scam-loss estimates vary 3–4×** | Survey definitions differ | Use as order-of-magnitude only; rely on BSP administrative data for the core |
| **Losses were flat 2023–2024** | "Fraud is exploding" would be false | Frame as mix shift to scam/ATO and regulatory change, not exponential growth |
| **The project is ambitious for 90 days** | Scope creep is the main execution risk | Ship the MVP first; FiFAR and paper are stretch |

---

## 10. What would change this recommendation

1. **A bank/e-wallet partner provides account-opening logs with actions and label timestamps.** Then A+F becomes an empirical study, not a simulation. This is the ideal outcome.
2. **A bank/e-wallet partner provides intervention-level scam data.** Then B+A becomes the best framing: warn/delay/step-up/hold/block outcomes with a real counterfactual. Re-rank immediately.
3. **The A+F pilot shows negligible bias or no rank flips.** Then the premise is weak; pivot to C+A or a descriptive decision-value benchmark.
4. **Evidence that PH teams already run mature shadow/challenger/audit evaluation.** Then the tool is redundant; focus on the benchmark, logging schema, and audit protocol.
5. **The MRM guidelines are finalized with fraud-model-specific requirements.** Then E becomes more relevant as a compliance hook, but still not the ML research core.

---

## 11. Immediate next steps

1. **Approve or reject the direction.** If approved, archive V1/V2 as `v2.1.0` and start a new repo (`onboarding-audit`).
2. **Write the one-page problem brief** for a fintech reviewer, using the problem statement in §3 and the evidence in §2.
3. **Draft the decision-log schema** (BSP 1170/1213 + decision/observation/label fields) and the audit-design note (post-hoc verification/shadow scoring; no random approvals/rejections).
4. **Run the BAF pilot** with naive/IPW/DR, a 1%/2% audit arm, and a 1-month delay; reframe V3's simulation to account opening.
5. **Interview 3–5 PH fraud/KYC practitioners** (GCash, Maya, SeaBank, UnionBank, CIMB, Tonik) to test the onboarding change-note framing and elicit capacity/label/cost parameters.
6. **Decide the release scope** after the pilot: tool + memo (MVP), FiFAR capacity study, or paper.

---

## Appendix A — Claim ledger

| Claim | Status | Evidence | What would change it |
|---|---|---|---|
| BAF is account-opening fraud, not transaction authorization | **Verified** | Jesus et al., NeurIPS 2022, arXiv:2211.13358 | — |
| BAF is an account-opening setting with selective labels; Pombal et al. use it as a selective-label case study | **Verified** | BAF paper; Pombal et al. 2022, arXiv:2206.13183 | — |
| Pombal et al. (2022) use account-opening fraud for selective labels/performative prediction | **Verified** | arXiv:2206.13183, ICML 2022 Workshop | — |
| Fraud/AML is the top AI use case in PH financial institutions | **Measured** (BSP survey) | BSP Project Sapiens 2024, 25/48 respondents | A newer BSP survey with a different ranking |
| Sampling bias and labelling bias are named validation risks | **Measured** (BSP document) | BSP Project Sapiens 2024, bias taxonomy | — |
| Only 6/10 deep-dive institutions validate AI models during development and ongoing | **Measured** (BSP document) | BSP Project Sapiens 2024 | A different sample or a later review |
| BSP 1213 mandates calibration, stress testing, independent review/audit | **Measured** (regulation) | BSP Circular 1213 (2025) | A superseding circular |
| The 11 mandated log fields contain no decision, score, or outcome | **Measured** (regulation) | BSP Circular 1213, §148 logging provision | A new circular adding fields |
| BSP 1170 governs eKYC/digital identity proofing | **Measured** (regulation) | BSP Circular 1170 (2023) | A superseding circular |
| AFASA s.6 ties inadequate controls to restitution without conviction | **Measured** (statute) | RA 12010, s.6 | A statutory amendment |
| PH fraud teams produce strategy change notes with expected impact and approvals | **Measured** (job postings; the onboarding adaptation is inferred) | GCash Fraud Analytics Manager, 2026 | Insider evidence of a different process |
| No public PH evidence of champion–challenger/shadow/audit arms | **Search-based absence** | Operations review, Nov 2026 | An insider disclosure or vendor case study |
| Vendors sell replay/champion–challenger but not selection/delay-aware policy evaluation | **Measured** (vendor review) | Vendor capability matrix, 18 vendors | A vendor shipping the missing layer |
| No fraud-specific OPE library exists | **Search-based absence** | Vendor/open-source review | A new release |
| No peer-reviewed fraud-specific policy evaluation with a counterfactual design | **Search-based absence** | Literature review, 25 sources | A paper not surfaced by the search |
| Naive onboarding evaluation is materially biased under realistic selective/delayed labels | **To be measured** | BAF/FiFAR pilot | A pilot showing negligible bias |
| An audit arm can recover the ranking/value | **To be measured** | Pilot audit sweep | A pilot showing audit does not help |

---

## Appendix B — Key sources

### Regulation and regulator

- RA 12010 (AFASA), 20 Jul 2024: https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html
- BSP Circular 1170 (2023), eKYC: https://www.bsp.gov.ph/Regulations/Issuances/2023/1170.pdf
- BSP Circular 1213 (2025): https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf
- BSP Circular 1214 (2025): https://www.bsp.gov.ph/Regulations/Issuances/2025/1214.pdf
- BSP Circular 1215 (2025): https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf
- BSP Circular 1160 (2022): https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf
- BSP Circular 1195 (2024): https://www.bsp.gov.ph/Regulations/Issuances/2024/1195.pdf
- BSP Project Sapiens thematic review (2024): https://www.bsp.gov.ph/Media_And_Research/Special%20Publications/BSP_Thematic_Review_on_the_Use_of_AI_and_ML_in_Financial_Services.pdf
- BSP AI governance principles, M-2026-031 (2026): https://www.bsp.gov.ph/Regulations/Issuances/2026/M-2026-031.pdf
- NPC Advisory 2024-04: https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf
- NPC Circular 2022-04: https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04.pdf

### Data and benchmark

- BAF paper (Jesus et al., NeurIPS 2022): https://arxiv.org/abs/2211.13358
- BAF GitHub: https://github.com/feedzai/bank-account-fraud
- FiFAR paper (Alves et al., 2023): https://arxiv.org/abs/2312.13218
- FiFAR dataset: https://github.com/feedzai/fifar-dataset
- Pombal et al. (2022), account-opening selective labels: https://arxiv.org/abs/2206.13183

### Industry and operations

- GCash/Mynt newsroom, AI-powered fraud protection (27 Mar 2026): https://mynt.com.ph/newsroom/gcash-advances-ai-powered-fraud-protection-to-safeguard-digital-payments
- Mynt preliminary prospectus summary (10 Sep 2026): https://cdn.prod.website-files.com/657bc5bc0b611d972cc8007f/6aaa5bbd8c4093fc2e11e219_Mynt%20Preliminary%20Prospectus%20-%20Summary%20(2026%20September%2010).pdf
- GCash Fraud Analytics Manager (Oct 2026): https://fincrimedesk.com/jobs/fraud-analytics-manager-gcash-mynt-00020563
- Maya Staff Research Scientist (2026): https://careers.maya.ph/job/Metro-Gate-Indang-Staff-Research-Scientist-Metr/1365533866/
- Maya Senior Associate, Fraud Investigations (Nov 2026): https://ph.linkedin.com/jobs/view/senior-associate-fraud-investigations-at-maya-4488635918
- UnionBank AI/graph fraud (Jan 2024): https://www.sunstar.com.ph/bacolod/unionbank-improves-fraud-detection-turnaround-time-with-ai
- UnionBank 40% fewer alerts (Nov 2023): https://www.rappler.com/business/unionbank-uses-voice-authentication-artificial-intelligence-fight-fraud/
- IBM Think, operational capacity (16 Jun 2026): https://www.ibm.com/think/insights/fraud-detection-no-longer-limited-models-limited-by-operations

### Academic and competitive

- Lakkaraju et al. (2017), The Selective Labels Problem: https://doi.org/10.1145/3097983.3098066
- Kleinberg et al. (2018), Human Decisions and Machine Predictions: https://doi.org/10.1093/qje/qjx032
- Crook & Banasik (2004), Reject inference: https://doi.org/10.1016/j.jbankfin.2003.10.010
- Ehrhardt et al. (2021), Reject inference methods: https://doi.org/10.1080/02664763.2021.1929090
- Kozodoi et al. (2025), Fighting sampling bias: https://doi.org/10.1016/j.ejor.2025.01.040
- Scarone & Baeza-Yates (2026), The Illusion of Improvement: https://doi.org/10.1007/978-3-032-37654-1_27
- Bourazas et al. (2026), Bayesian PU learning for tax fraud: https://arxiv.org/abs/2609.38586
- Dal Pozzolo et al. (2015), Delayed supervised information: https://doi.org/10.1109/IJCNN.2015.7280527
- Dhama (2026), Fundamental Limits of Fraud Detection: https://arxiv.org/abs/2605.27557
- Dudík et al. (2011), Doubly Robust Policy Evaluation: https://doi.org/10.1145/1956830.1956838
- Swaminathan & Joachims (2015), Self-Normalized Estimator: https://arxiv.org/abs/1503.04287
- Namkoong et al. (2020), Off-policy evaluation with confounded bandit feedback: https://arxiv.org/abs/2003.08538
- OSCAR (Kuroki et al., ICAIF 2026): https://doi.org/10.1145/3858063.3858757
- Beyond Holdout Error (Bhola et al., ICAIF 2026): https://doi.org/10.1145/3858063.3858808
- DOiT (Hong et al., ICAIF 2026): https://doi.org/10.1145/3858063.3858842
- The Alert-Feedback Trap (ICAIF 2026): https://doi.org/10.1145/3858063.3858681
- Cost-Sensitive Top-K Review (Zhang et al., 2026): https://ieeexplore.ieee.org/abstract/document/11701063
- A Standardized Training and Evaluation Protocol for Sequential Fraud Detection (Mašková & Šmídl, ICAIF 2026): https://doi.org/10.1145/3858063.3858860

### Vendor / tooling

- IBM Safer Payments 6.8.0 docs: https://www.ibm.com/docs/en/safer-payments/6.8.0
- Alloy Backtesting Suite (2026): https://www.alloy.com/blog/june-2026-product-release-backtesting-workforce-analytics
- Sardine rules engine: https://www.sardine.ai/rules-engine
- Sardine fraud-strategy episode (label delay/control groups, 6 Jun 2026): https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection
- Sphinx AML backtesting/shadow (5 Oct 2026): https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode
- Stripe/InfoQ fraud ML (propensity holdouts): https://www.infoq.com/presentations/stripe-ml-models-fraud/
- Riskified A/B testing and power: https://medium.com/riskified-technology/uncovering-the-importance-of-a-b-testing-and-power-analysis-in-fraud-detection-a7e1454f68a7
- Open Bandit Pipeline: https://github.com/st-tech/zr-obp
- SCOPE-RL: https://github.com/hakuhodo-technologies/scope-rl
- rejectkit: https://github.com/HangilKim11/rejectkit

---

## Appendix C — What not to do

- Do not build another fraud classifier or another graph-mule model. GCash, Maya, and UnionBank already have sophisticated detection; the gap is evaluation.
- Do not claim a new OPE estimator. OSCAR and Beyond Holdout Error already cover the core; the contribution is the account-opening audit/logging/tool layer.
- Do not evaluate a transaction policy on BAF. It is account-opening data, and a reviewer will catch it.
- Do not assume a random approval/rejection arm. That deliberately onboards fraud or excludes legitimate customers; use post-hoc verification and shadow scoring.
- Do not claim a calibrated policy value from logs alone. Report bounds or design an audit.
- Do not treat complaints as ground truth. Only 41.2% of 2024 escalated complaints were resolved fully in the complainant's favour.
- Do not cite the MRM draft as binding; it is still a draft.
- Do not claim BSP mandates explainable AI; BSP's AI principles are voluntary. The binding explainability/fairness duties come from the NPC.
- Do not lead with "fraud is exploding." Losses were roughly flat 2023–2024; the mix shifted to scam/ATO.
- Do not use placeholders, course framing, or "TBD" on the public surface.
- Do not optimize for LinkedIn aesthetics over a usable artifact.
