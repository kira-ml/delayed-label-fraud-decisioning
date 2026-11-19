# Research notes — Philippine fintech fraud problem evidence

**Question:** What genuine, documented problem in Philippine fintech fraud
detection should a flagship ML research project address, and what solution is
appropriate?

**Rule:** Separate primary evidence (regulator, law, company filing, peer-reviewed
paper) from secondary reporting (news, vendor blog). Do not manufacture a problem.

---

## 1. Macro evidence: fraud is large, growing, and concentrated in e-wallets/scams

| Finding | Source | Date | Confidence |
|---|---|---|---|
| BSP-supervised financial institutions lost **PHP 5.82 billion** to cyberattacks in 2024; phishing and card-not-present fraud were the most financially prominent attacks | BSP data reported by Philstar/The Freeman, Fintech Alliance PH, CIBI | Mar 2025 | High (BSP data, multiple outlets) |
| BSP consumer complaints rose **62.3%** in 2024; unauthorized-transaction complaints were **13%** of complaints; BSP cases covered **PHP 3.37 billion** in transactions | Manila Bulletin, BusinessMirror, citing BSP | Jun 2025 | Medium-high (BSP data, secondary) |
| Estimated **USD 8.1 billion** lost to scams in the Philippines in 12 months; average victim loss **USD 275 (~PHP 16,000)**; ~**PHP 460 billion** | GASA *State of Scams in the Philippines 2024*; Inquirer | Sep–Oct 2024 | Medium (survey-based; GASA/Feedzai) |
| CICC handled **10,004 cybercrime complaints in 2024** (roughly triple 2023); **18,633 in 2025**, up 86%; GCash was the top e-wallet used by fraud victims in 2024 | CICC via Newsbytes, Manila Bulletin, Sulat.ph | Jan 2025; Sep 2026 | Medium-high (government data, secondary) |
| **6,157,517 SMS scam messages** recorded in the Philippines in 2024 | Whoscall 2024 Philippine Scam Report | Jan 2025 | Medium (vendor data) |
| GCash users reported unauthorized transactions in **May 2023** (NPC concluded phishing, not hacking) and **November 2024** (GCash said not a hacking attack; BSP urged to investigate) | NPC, BSP, Philstar, BusinessMirror, Daily Tribune | 2023–2024 | High (regulator/company statements) |

**Implication:** The problem is not hypothetical. Fraud losses, scam prevalence,
and consumer complaints are large and growing. E-wallets and real-time payments
are a focal point. Account takeover/phishing and scams dominate the reported
incidents, not just card fraud.

---

## 2. Regulatory evidence: fraud management is mandated, including calibration and audit

### RA 12010 — Anti-Financial Account Scamming Act (AFASA)

- Approved **20 July 2024**.
- Defines and penalizes financial account scamming, including **money muling**
  and **social engineering schemes**.
- Gives BSP authority to investigate and impose sanctions; requires covered
  institutions to implement fraud controls.
- IRR/booklet published by BSP (103 pages).

### BSP Circular No. 1213 (10 June 2025)

Amends IT risk management regulations to implement Section 6 of AFASA.

Key requirements for covered BSFIs (complex electronic products/services, or
average monthly online transaction value >= **PHP 75 million** over six months):

- Implement **automated and real-time fraud monitoring and detection systems**
  to identify and block disputed, suspicious, or fraudulent online transactions.
- Adopt a **Fraud Management System (FMS)** capable of rapidly detecting,
  preventing, and blocking fraud, including new and evolving schemes.
- Essential fraud rules/mechanisms:
  - transaction velocity checks and thresholds;
  - mobile device and account-information change monitoring (account takeover);
  - geolocation monitoring;
  - blacklist screening (merchants, devices, IPs);
  - behavioral anomalies (individual and collective, e.g., many transfers to
    few recipients).
- Leverage a combination of **rule-based approaches, machine learning, and other
  technologies**.
- **Constant calibration** through:
  - continuous data analysis,
  - risk assessments,
  - adaptive rule adjustments,
  - machine learning refinements,
  - **regular stress testing**,
  - **independent review and audits**,
  - proactive monitoring of fraud patterns.
- Detection through FMS is a ground for **temporary holding of funds** and
  coordinated verification.
- Requires **24-hour Transaction Pause Period** after key account changes
  (mobile number, email, registered device), with possible shortening if strong
  authentication is in place.
- Mandates strong authentication (biometric, behavioral biometrics, passwordless,
  adaptive authentication); limits interceptable OTP via SMS/email.
- Requires customer notification, kill switch, money lock, customizable limits.
- Requires transaction logs retained **at least 5 years**, including date/time,
  amount, sender/recipient, reference, authentication mode, channel, device
  fingerprint, IP, browser.

**Implication:** The regulator explicitly requires continuous calibration,
stress testing, independent review, and audits of fraud systems. A principled
way to evaluate a fraud policy from logged, selectively labeled, delayed data
maps directly onto these obligations. The action space includes **hold, step-up
authentication, limit, notify, block**, not just approve/review/block.

### Other regulatory context to verify

- BSP Circular No. 1160 (2024) — consumer redress mechanism for EMI-licensed
  wallets; dispute timelines. (Secondary source; verify.)
- BSP Memorandum No. M-2024-030 (Sep 2024) — consumer protection against fraud.
  (Secondary source; verify.)
- BSP Circulars 1214 and 1215 (2025/2026) — related AFASA fraud controls.
  (Secondary source; verify.)
- Data Privacy Act (RA 10173) and NPC guidance on automated decision-making.
- Electronic Funds Transfer Act (RA 11127) — liability for unauthorized
  electronic transfers.
- Financial Products and Services Consumer Protection Act (RA 11765).

---

## 3. Industry/operational evidence: how Philippine fintech fraud teams work

| Evidence | Source | Date | What it shows |
|---|---|---|---|
| GCash hiring **Lead, Machine Learning Researcher** and **Machine Learning Researcher**: research/develop ML for credit scoring, personalization, **fraud detection** | LinkedIn job posts | 2026 | The target role exists; fraud is an explicit ML research domain |
| GCash hiring **Risk/Fraud Data Analyst**: "Extends guidance to Fraud team for findings on **feedback loop**, as necessary. Reports to Head of decision strategy..." | LinkedIn job post | 2026 | Feedback-loop analysis is an explicit job responsibility |
| GCash hiring **Data Science Professionals**: "Pioneer risk decision data operations team directly working with Strategists to enhance data strategies for risk engine/s" | LinkedIn job post | 2026 | Risk decision strategy and data operations are being built out |
| Maya hiring **Senior Data Scientist (Anti-Fraud)**: anomaly detection, supervised classification, time series; operationalizing ML in fraud/risk/fintech | LinkedIn/Foundit job posts | 2026 | Anti-fraud data science is a dedicated function |
| Maya CTO presented homegrown AI at AWS AI Day | Maya newsroom / Asian Banker | Mar 2025 | Local AI capability is a strategic priority |
| SeaMoney/Monee **Fraud Operations** roles: develop fraud/scam prevention plans, risk analysis, key indicators | LinkedIn job posts | 2026 | Fraud ops and scam prevention are active functions |
| UnionBank used **AI + graph analytics** for fraud detection; reported improved detection rate and turnaround time | Bankero, BusinessMirror, Daily Tribune, SunStar | Jan 2024 | Local banks are adopting advanced analytics; need the actual numbers |
| Manual fraud review is expensive; onshore fraud analyst cost cited at **USD 45–60/hour**, making 100% review impossible | Piton Global (outsourcing vendor blog) | Feb 2026 | Review capacity is a real constraint; vendor claim, not neutral |
| Mastercard: inefficient manual fraud reviews erode customer trust and cost | Mastercard Philippines | 2024 | Industry acknowledgment of review friction |

**Implication:** Philippine fintechs are hiring ML researchers for fraud, building
risk decision teams, and working on feedback loops. Review capacity is finite.
The operational problem is not "train a classifier"; it is "decide what to do
with each transaction under uncertainty, limited review capacity, and delayed,
selective labels."

**Open questions:**
- What are actual alert volumes, review capacity, and cost per case at GCash,
  Maya, SeaMoney, UnionBank, CIMB, Tonik?
- What label sources exist (manual review dispositions, customer reports,
  chargebacks, investigation outcomes, BSP complaints, mule account reports)?
- What are the label delays (hours, days, weeks, months)?
- Do teams run champion-challenger, shadow mode, holdout, or randomized audits?
- What fraud types dominate (scams/APP, ATO, mule accounts, card-not-present,
  phishing)?
- Which vendors/tools are used (Feedzai, Featurespace, NICE Actimize, SAS,
  FICO, IBM, local)?
- What does BSP expect for independent validation/model risk management?

---

## 4. Academic evidence: the label problem is real and structurally hard

| Paper | Finding | Relevance |
|---|---|---|
| Dhama, *The Fundamental Limits of Fraud Detection in Card Payment Networks* (arXiv 2605.27557, 2026) | Formalizes card authorization as a sequential decision problem with **delayed, censored, corrupted, and counterfactually missing feedback**. Derives a minimax regret lower bound showing these impairments enter multiplicatively in the denominator of the learning rate. Improving issuer reporting quality or reducing censorship can reduce the regret floor more than increasing model complexity. Issuer heterogeneity worsens learnability. | Direct theoretical support: labels are structurally impaired; reporting/experimentation quality is a first-order lever, not model architecture |
| Bourazas et al., *Fraud Detection via Bayesian Positive-Unlabeled Learning with Gaussian Processes and Multilayer Networks* (arXiv 2609.38586, 2026) | Confirmed fraud labels exist only for **audited cases**; remaining observations are **unlabeled, not verified compliant**. Develops PU learning with a nondetection probability and identification bounds. | Direct evidence that fraud labels are selective; PU learning is the modeling response |
| SAGE (arXiv 2605.20157, 2026) | Positive-unlabeled learning with negative harvesting for music-streaming fraud. | Shows PU/selection issues generalize across fraud domains, but not fintech-specific |
| OPE for fraud | Search did not surface a mature fraud-specific off-policy evaluation literature. | Potential gap; but absence of evidence is not evidence of a market need |

**Classic references to verify and cite:**
- Lakkaraju et al., *The Selective Labels Problem: Evaluating Algorithmic
  Predictions in the Presence of Unobservables* (KDD 2017).
- Kleinberg et al., *Human Decisions and Machine Predictions* (QJE 2018).
- Ensign et al., *Runaway Feedback Loops in Predictive Policing* (FAT* 2018).
- Reject inference in credit scoring (Crook & Banasik; Hand; etc.).
- Elkan & Noto, *Learning classifiers from only positive and unlabeled data*
  (KDD 2008).
- Bekker & Davis, *Learning from Positive and Unlabeled Data: A Survey*
  (Machine Learning 2020).
- Dudík, Langford, Li, *Doubly Robust Policy Evaluation and Learning* (ICML 2011).
- Swaminathan & Joachims, *The Self-Normalized Estimator for Counterfactual
  Learning* (NeurIPS 2015).
- Thomas & Brunskill, *Data-Efficient Off-Policy Policy Evaluation for
  Reinforcement Learning* (ICML 2016).

---

## 5. The candidate problem framings (to evaluate against evidence)

### A. Selective/delayed-label policy evaluation (current V3)
**Claim:** Fraud teams evaluate new policies on labeled subsets chosen by the
incumbent policy; the estimates are biased; corrected estimators and a logging
protocol are needed.
**Evidence for:** BSP Circular 1213 requires calibration, stress testing,
independent review; academic theory on delayed/censored/missing feedback; PU
learning literature; industry feedback-loop job responsibility.
**Evidence against / gaps:** No direct public evidence that PH teams make bad
launch decisions because of this; proprietary data unavailable; the problem may
be seen as a methods contribution without a local operational hook.
**Verdict:** Promising, but needs a sharper local problem statement and
operational evidence.

### B. Scam/APP fraud intervention evaluation
**Claim:** Scams are the largest loss category; interventions (warn, delay,
step-up, block) are hard to evaluate because outcomes are customer reports
(delayed, selective) and the counterfactual is unobserved; teams need a way to
measure intervention value.
**Evidence for:** GASA $8.1B; BSP/AFASA social-engineering scams; GCash/Maya
incidents; CICC complaints; BSP Circular 1213 (hold/step-up/notification).
**Evidence against / gaps:** Hard to get real data; interventions are often
product/UX, not just model; liability and reimbursement rules matter.
**Verdict:** High real-world value, but data access and causal identification are
harder for a public portfolio project.

### C. Alert triage / review-capacity allocation
**Claim:** Fraud teams have more alerts than analysts; they must prioritize which
cases to review; labels from investigations are selective; a policy evaluation
tool can compare triage policies under capacity.
**Evidence for:** Manual review cost; BSP FMS requirements; job postings for fraud
ops; V2's capacity work.
**Evidence against / gaps:** This is closer to a queueing/optimization problem;
may be considered an ops contribution rather than ML research.
**Verdict:** Strong operational grounding; can be a component of A.

### D. Mule-account / network detection
**Claim:** Money muling is criminalized by AFASA; mule networks are a key
laundering channel; labels come from investigations and are delayed/selective;
graph ML can help.
**Evidence for:** AFASA money muling; BSP behavioral anomaly rules (many
transfers to few recipients); UnionBank graph analytics; academic GNN fraud work.
**Evidence against / gaps:** Data access; graph labels are sparse; crowded
academic space; harder to evaluate with public data.
**Verdict:** Locally salient, but data and novelty risk.

### E. Model-risk / independent validation for fraud systems
**Claim:** BSP requires independent review, stress testing, and calibration;
fraud models are validated on biased labels; a validation protocol/tool is needed.
**Evidence for:** BSP Circular 1213; model risk management norms; job postings
for risk analytics.
**Evidence against / gaps:** Regulatory/consulting flavor; may be less "ML
research" and more "model governance."
**Verdict:** Strong local hook; could be the applied framing for A.

---

## 6. Working hypothesis (to test with more evidence)

The strongest framing may combine **A + E + C**:

> Philippine fintechs are required to calibrate, stress-test, and independently
> review fraud systems (BSP Circular 1213), but the data they can learn from is
> generated by the current policy: only reviewed/blocked/reported cases are
> labeled, labels arrive late, and review capacity is finite. Teams can measure
> detection metrics on the labeled subset, but they cannot reliably estimate the
> **value of a new approve/hold/step-up/block policy** from their own logs. This
> makes it hard to justify model changes, size review teams, or prove to auditors
> that a policy is better.

The solution would be a **policy evaluation protocol and tool** for fraud
decisioning under selective and delayed labels, with:
- a logging schema (action, timestamp, label timestamp, audit flag, propensity),
- estimators (naive, IPW, DR, delay-aware),
- overlap/positivity diagnostics,
- an audit-arm design,
- a decision memo/report that separates measured, assumed, and unverifiable claims.

Validated on public fraud data (BAF, IEEE-CIS) with a simulation calibrated to
Philippine operational parameters from BSP/AFASA/industry evidence, and framed
against BSP Circular 1213's calibration/audit requirements.

**What would kill this:** evidence that PH teams already have randomized
experiments/audit arms and mature OPE; or that the binding problem is something
else entirely (e.g., identity/KYC, mule networks, scam UX); or that the
regulatory/operational context makes random audits infeasible.

---

## 7. Next research steps

1. Read BSP Circular 1213 in full (done, key sections captured).
2. Read AFASA IRR for money mule, investigation, reporting, and audit requirements.
3. Find BSP consumer complaint/cyber fraud statistics primary pages.
4. Find label-delay evidence: dispute/chargeback timelines, investigation SLAs,
   customer report lag.
5. Find review-capacity evidence: alert volumes, analyst productivity, cost per
   case, false-positive rates.
6. Find evidence on how PH teams evaluate models: champion-challenger, shadow
   mode, holdout, backtesting, audits.
7. Map vendors/tools used in PH (Feedzai, Featurespace, NICE, SAS, FICO, IBM).
8. Search academic literature on selective labels, reject inference, delayed
   feedback, OPE, PU learning (get exact citations).
9. Search for failed/biased fraud model launches or regulatory findings.
10. Reassess the framing and write the evidence report.
