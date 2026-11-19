# Philippine fintech fraud operations: organisation, manual review, labels, and model/policy evaluation

**Scope.** How GCash/Mynt, Maya, Sea/Monee (SeaBank/MariBank, ShopeePay), UnionBank, CIMB Philippines, Tonik, GoTyme, Grab and Shopee actually organise fraud work, review alerts, produce labels, and evaluate models and policies. Philippines focus, 2024–2026 preferred.

**Method and limits.** Job-board and careers-site text, company newsrooms, the Mynt IPO prospectus summary, BSP publications, and independent news. No browser tabs were opened. LinkedIn public job pages and company Workday/SuccessFactors boards were fetched directly; GCash's help centre returned HTTP 403, so its text is taken from the search index and flagged. Vendor marketing is labelled. Job postings describe **intended** role design, not confirmed daily practice; they are treated as evidence that a function exists and is staffed, not as proof of how it runs.

**Confidence rubric.** High = primary document (regulator, prospectus) or verbatim role text corroborated by a second source. Medium = named-company statement in independent media, or company newsroom factual claim. Low = vendor marketing, third-party aggregators, or legal commentary that disclaims accuracy.

---

## Corrections to the existing notes (read first)

Two claims in `notes.md` need correction before they propagate into the paper.

| Prior claim | What the source actually says | Implication |
|---|---|---|
| GCash **Risk/Fraud Data Analyst** job post, quoted as **2026**, containing "feedback loop" | The LinkedIn posting displays **"4 years ago"** as of Nov 2026, i.e. posted c. **2022**. The page is still live and was re-posted under a second ID, which is probably why it looked recent. [Source](https://www.linkedin.com/jobs/view/risk-fraud-data-analyst-at-gcash-mynt-globe-fintech-innovations-inc-2894308299) | The "feedback loop" language is real and useful, but it is **not** evidence of 2024–2026 practice. Do not date it 2026. |
| "BSP Circular 1112 = Model Risk Management Guidelines" (appears on an unofficial SAS battle-card site) | BSP Circular **1112 (2021)** is *Amendments to Operational Risk Management and Internal Control Measures* — a "people risk"/know-your-employee circular. [BSP](https://www.bsp.gov.ph/SitePages/Regulations/RegulationDisp.aspx?ItemId=4499); [BusinessWorld](https://www.bworldonline.com/editors-picks/2021/04/16/361257/bsp-tightens-know-your-employee-rules-for-banks/) | Model risk management in the Philippines is still a **draft** exposure circular (June 2025), with a two-year transitory period. Cite it as proposed, not issued. |

A third caution: the widely repeated GCash "feedback loop" quote is genuine but comes from a **Decision Strategy / Risk Decision Data** job family, not from an ML research role. It describes monitoring automated decision hits, not causal policy evaluation.

---

## 1. Organisational structure: what roles exist and what they own

### Takeaway
Philippine fintech fraud work is organised as a **three-layer stack** — decision strategy (rules, thresholds, business cases), analytics/ML (models, monitoring, MIS), and fraud operations/investigations (alerts, cases, dispositions) — with a separate product-owner/vendor layer and a second-line risk/audit layer. Only the largest firms (GCash, Maya, UnionBank) have dedicated ML research; everyone else runs a rules-first team where SQL and reporting dominate and machine learning is "a plus".

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| GCash separates fraud **strategy** from fraud **analytics** from **detection operations** | Analytics Manager owns "fraud detection rules and machine learning models"; Analyst Manager "Manages the Transaction Fraud team shift"; a "Fraud Detection Center Head" and "Transaction Fraud Detection Head" are named as escalation recipients | [GCash Fraud Analytics Manager](https://fincrimedesk.com/jobs/fraud-analytics-manager-gcash-mynt-00020563); [GCash Fraud Analyst Manager](https://fincrimedesk.com/jobs/fraud-analyst-manager-gcash-mynt-00016926) | Oct 2026 | Company (job posting) | High (role text), Medium (practice) |
| GCash has a **decision strategy** function with its own head | "Reports to **Head of decision strategy** on findings that are deemed substantial"; "Performs **periodic strategy review assessment of deployed strategies in the Risk Engine**"; "Create monitoring dashboards for daily strategy monitoring performance" | [GCash Risk/Fraud Data Analyst (Decision Strategy Lead / Risk Decision Data Lead)](https://www.linkedin.com/jobs/view/risk-fraud-data-analyst-at-gcash-mynt-globe-fintech-innovations-inc-2894308299) | c. 2022 | Company (job posting) | High (role text), Low (currency) |
| GCash created a **risk decision data operations** team to police the feedback loop | "Pioneer risk decision data operations team directly working with Strategists to enhance data strategies for risk engine/s"; "Collaborates with decision strategists to enhance automated decision hits via **detailed feedback loop**"; "Extends guidance to Fraud team for findings on feedback loop" | Same posting | c. 2022 | Company (job posting) | High (text), Low (currency) |
| GCash has a **product owner** for fraud/cyber tooling who runs vendor selection | "Leads the **vendor selection assessment process including POC, RFI/RFP**"; "Manages post launch activities ... **benefits realization**" | [GCash Cybersecurity and Fraud Management Product Owner](https://fincrimedesk.com/jobs/cybersecurity-and-fraud-management-product-owner-gcash-mynt-00020825) | Oct 2026 | Company (job posting) | High |
| GCash's public fraud narrative is led by security leadership alongside risk | CISO Miguel Geronilla; CTOO Pebbles Sy describes a "risk-tiered approach" where "a system making fraud-detection calls on real money gets a categorically stricter" level of oversight | [Mynt newsroom](https://mynt.com.ph/newsroom/gcash-chief-information-security-officer-miguel-geronilla-named-digital-leader-of-the-year-at-philsec-2025); [startup.ph](https://www.startup.ph/gcashs-own-tech-chief-just-drew-the-line-on-what-ai-doesnt-get-to-decide) | Oct 2025; Sep 2026 | Company; independent | Medium |
| Maya runs an **Anti-Fraud** group with separate systems, investigations, and research | Jobs are tagged Group: "Anti-Fraud", "Fraud Systems & Technology", "Fraud Investigations"; a "Head of Preliminary Fraud Investigations" role exists; a Staff Research Scientist must "Drive improvements across lending, **fraud**, marketing, and intelligent operations" | [Maya careers search](https://careers.maya.ph/search/?q=fraud); [Analyst, Fraud Risk Systems](https://careers.maya.ph/job/Metro-Gate-Indang-Analyst%2C-Fraud-Risk-Systems-Metr/1367746666/); [Staff Research Scientist](https://careers.maya.ph/job/Metro-Gate-Indang-Staff-Research-Scientist-Metr/1365533866/) | 2026 | Company (job postings) | High |
| Maya's research is centralised under the CTO, not embedded in fraud ops | Staff Research Scientist sits in Group "Office of the CTO", Specialization Tracks include LLMs/speech and operations research | Same Maya posting | 2026 | Company (job posting) | High |
| Maya has a **cybercrime case management** function outside Anti-Fraud | Role "Cybercrime Case Manager", Group "Office of the CISO" | [Maya careers search](https://careers.maya.ph/search/?q=fraud) | 2026 | Company (job posting) | High |
| UnionBank separates an **AI Center of Excellence** from fraud operations | Models built by "UnionBank's Artificial Intelligence and Innovation Center of Excellence team"; Dr. Adrienne Heinrich is "head of AI Center of Excellence, Data and AI Group"; branch staff do the investigating | [Rappler](https://www.rappler.com/business/unionbank-uses-voice-authentication-artificial-intelligence-fight-fraud/); [Daily Tribune](http://tribune.net.ph/2024/01/08/ai-eases-banks-fraud-detection) | Nov 2023; Jan 2024 | Independent (Rappler disclosed UnionBank sponsored the trip); company PR | Medium |
| UnionBank has a **Fraud Analytics Officer** who owns rules, parameters and monthly targets | "Mitigate fraud exposure by creating appropriate **rules**"; "Ensure that the strategy and/or control to be deployed are effective and efficient"; "Ensure that the metrics/targets set by the business ... are attained on a **monthly basis**"; "conduct fraud control and strategy review for any new products" | [UnionBank Fraud Analytics Officer](https://ph.linkedin.com/jobs/view/fraud-analytics-officer-at-unionbank-4332585941) | Feb 2026 (9 months ago) | Company (job posting) | High |
| Sea/Monee's PH bank runs **fraud risk analytics** and **fraud operations** as separate teams | "Fraud Risk Analyst – Risk, SeaBank" vs "Fraud Operations Agent" and "Lead of Fraud Operations"; analytics owns "fraud rule cycling ... creation, maintenance and performance monitoring" | [MariBank Fraud Risk Analyst](https://ph.linkedin.com/jobs/view/fraud-risk-analyst-risk-seabank-at-seabank-philippines-inc-a-rural-bank-4117496964); [MariBank Senior Fraud Risk Analytics Specialist](https://ph.linkedin.com/jobs/view/senior-fraud-risk-analytics-specialist-risk-maribank-at-maribank-philippines-inc-4470695645) | 2025; Oct 2026 | Company (job postings) | High |
| CIMB PH has distinct **Fraud Operations** and **Fraud Quality Assurance** roles | "Conrad Cueto, **Fraud Operations Manager** at CIMB Bank Philippines"; "Joanna Marie Velez, **Lead for Fraud Quality Assurance** at CIMB Bank Philippines" | [CIMB newsroom](https://www.cimbbank.com.ph/en/about-us/news-room/2026/be-fraud-proof-simple-security-checks-to-do-regularly-to-protect-yourself.html); [CIMB newsroom](https://www.cimbbank.com.ph/en/about-us/news-room/2026/financial-fraud-101-what-filipinos-need-to-understand-to-protect-their-money.html) | Sep 2026; Aug 2026 | Company | Medium |
| Tonik puts fraud under the CISO and runs a separate 24/7 fraud hotline | CISO Catherine Paleracio; "Please note that our customer service team is available from 6:00 AM to 9:00 PM. For **fraud related concern, our hotline is available 24/7**" | [Fintech News SG](https://fintechnews.sg/133084/security/deepfake-fraud-apac-banks-identity-checks-biometric-liveness); [Tonik FAQ](https://tonikbank.com/faq/how-do-i-report-suspicious-transaction) | Jun 2026; accessed Nov 2026 | Independent; company | Medium |
| Shopee/Monee fragment fraud work by business line | Separate postings for "Fraud Analyst, ShopeeFood", "Fraud Project Management Lead" (Shopee) and "Transactions Monitoring Senior Analyst – Operations, ShopeePay" (Monee) | [Shopee posting](https://ph.linkedin.com/jobs/view/fraud-analyst-shopeefood-at-shopee-4472885629); [Shopee posting](https://ph.linkedin.com/jobs/view/fraud-project-management-lead-at-shopee-4412708411); [Monee posting](https://ph.linkedin.com/jobs/view/transactions-monitoring-senior-analyst-operations-shopeepay-at-monee-4470458001) | 2026 | Company (job postings) | Medium |
| No GrabPay-specific PH fraud-operations role or disclosure was found | The only relevant Grab PH posting located is "Senior Associate, **Regional Operational Risk**" — not a payments-fraud role; no GrabPay fraud-analytics, review or model-evaluation material surfaced | [Grab posting](https://ph.linkedin.com/jobs/view/senior-associate-regional-operational-risk-at-grab-4474273100) | 2026 | Company (job posting) | Low (absence) |
| A meaningful share of PH fraud operations is **outsourced/BPO** | Cognizant runs "Fraud Prevention & Risk Operations Analyst \| FinTech Account" and "Fraud & Risk Analyst \| Financial Technology Account"; Probe CX, TCS and PwC AC Manila also staff fraud analyst/investigation roles in PH | [Cognizant](https://ph.linkedin.com/jobs/view/fraud-prevention-risk-operations-analyst-fintech-account-at-cognizant-4489097799); [Probe CX](https://ph.linkedin.com/jobs/view/fraud-risk-analyst-at-probe-cx-4482693095); [TCS](https://ph.linkedin.com/jobs/view/fraud-analyst-junior-and-senior-level-at-tata-consultancy-services-4486593643) | 2026 | Company (job postings) | Medium |

### Inferences
- The **decision-rights boundary** is between "strategy" (owns thresholds, rules, business case, monthly targets) and "analytics/ML" (owns models, monitoring, MIS). This matters for the proposed project: the buyer of a policy-evaluation method is the strategy/decision-science owner, not the ML team.
- Where the ML Centre of Excellence is separate (UnionBank), the hand-off to fraud ops is the weak point: the CoE reports detection uplift, ops absorbs the alert volume.
- Smaller digital banks (MariBank, CIMB, Tonik) appear to concentrate rules, monitoring and reporting in a small team, judging by the breadth of single job descriptions; that makes sophisticated evaluation unlikely and simple, auditable protocols valuable.
- The presence of BPO-run fraud ops means label quality depends on **third-party analyst training and QA**, not only on the bank's own staff.

### Gaps
- No public org chart, headcount, or reporting line for any of these firms.
- No evidence of a distinct "decision science" function at Maya, CIMB, Tonik or SeaBank; at GCash it is explicit.
- Unclear whether model validation sits in a second line, the CoE, or the vendor.

---

## 2. Job postings 2024–2026: responsibilities and exact language

### Takeaway
Postings show a **rules-and-monitoring** job market, not a causal-inference job market. The recurring verbs are *assess performance*, *review strategy*, *maintain balance between customer experience and risk*, *monitor rules*, *document for audit*. No Philippine posting in this search mentions backtesting, champion-challenger, shadow mode, propensity scoring or holdout evaluation.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| GCash models and rules are optimised together, with FPR as a named KPI | "Design, implement, and optimize and prioritize **fraud detection rules and machine learning models**"; "Define and track key performance indicators (KPIs) such as **False Positive Rates (FPR), Fraud Rates, and Operational Impact**" | [GCash Fraud Analytics Manager](https://fincrimedesk.com/jobs/fraud-analytics-manager-gcash-mynt-00020563) | Oct 2026 | Company | High |
| GCash evaluates strategies through a **business case + approval** artefact, not an experiment | "Lead the quality assurance of fraud strategies developed by the analysts. Ensuring all proposed strategies are **documented thoroughly, including the business justification, expected impact, and appropriate approvals**" | Same | Oct 2026 | Company | High |
| GCash hunts "low-and-slow" attacks and runs link analysis | "identify emerging fraud patterns and **'low-and-slow' attacks** that traditional systems might miss"; "internal **link-analysis** tools" | Same | Oct 2026 | Company | High |
| GCash detection staff work shifts, weekends and overtime | "Should be ok in **working in shifts, including weekends and holidays**"; "ok in working for **more than 8 hours a day**, and may be requested to work even on non-scheduled days" | [GCash Fraud Analyst Manager](https://fincrimedesk.com/jobs/fraud-analyst-manager-gcash-mynt-00016926) | Oct 2026 | Company | High |
| GCash QA's the *handling* of detections, not just the model | "**Quality assurance of fraud detections and how they were handled**"; "Assess performance of detection parameters, profiles, and processes; then provide recommendations" | [GCash Transaction Fraud Detection](https://fincrimedesk.com/jobs/transaction-fraud-detection-gcash-mynt-00021932) | Oct 2026 | Company | High |
| Maya investigation outputs are explicitly harvested for analytics | "Ensure output of actions and activities are **properly recorded and documented in the system for strategic analytics**"; "Review accuracy of investigation results and of actions taken" | [Maya Senior Associate, Fraud Investigations](https://ph.linkedin.com/jobs/view/senior-associate-fraud-investigations-at-maya-4488635918) | Nov 2026 | Company | High |
| Maya fraud systems staff own uptime, audit readiness and change control | "Monitor platform behavior, **job runs, alerts, and system outputs**"; "Maintain documentation ... to support **traceability, audit readiness**"; "Support infrastructure and application **change management**" | [Maya Analyst, Fraud Risk Systems](https://careers.maya.ph/job/Metro-Gate-Indang-Analyst%2C-Fraud-Risk-Systems-Metr/1367746666/) | Sep 2026 | Company | High |
| UnionBank's fraud analytics role is rules-first with monthly target attainment | "Mitigate fraud exposure by creating appropriate **rules**"; "parameters maintain a **healthy balance between customer experience and risk**"; "metrics/targets ... attained on a monthly basis" | [UnionBank Fraud Analytics Officer](https://ph.linkedin.com/jobs/view/fraud-analytics-officer-at-unionbank-4332585941) | Feb 2026 | Company | High |
| UnionBank expects named card-fraud tool certifications | "Required Certification/s: Visa and MasterCard fraud prevention trainings **TMX analytics training Instinct analytics training**" | Same | Feb 2026 | Company | High (tool names), Medium (current use) |
| SeaBank's rule lifecycle is explicitly "creation, maintenance and performance monitoring" | "Manages the overall **fraud rule cycling process**, i.e. from fraud rule creation, maintenance and performance monitoring"; "Assists ... in evaluating fraud system enhancements, **testing and in deployment verification**" | [MariBank Fraud Risk Analyst](https://ph.linkedin.com/jobs/view/fraud-risk-analyst-risk-seabank-at-seabank-philippines-inc-a-rural-bank-4117496964) | 2025 | Company | High |
| SeaBank's senior analytics role owns rule and authentication model performance | "Supervise the overall **fraud rule and authentication management** by ensuring that the existing fraud rules and authentication models are **performing effectively**"; "establishing the Bank's **fraud risk appetite and key risk metrics**" | [MariBank Senior Fraud Risk Analytics Specialist](https://ph.linkedin.com/jobs/view/senior-fraud-risk-analytics-specialist-risk-maribank-at-maribank-philippines-inc-4470695645) | Oct 2026 | Company | High |
| SeaBank treats ML as optional, SQL as mandatory | "Working knowledge of **SQL is a must-have**"; "Knowledge of Python or SAS is a plus"; "**Experience in machine learning is a plus**" | Same; [Fraud Risk Analyst](https://ph.linkedin.com/jobs/view/fraud-risk-analyst-risk-seabank-at-seabank-philippines-inc-a-rural-bank-4117496964) | 2025–2026 | Company | High |
| GCash strategy staff are expected to balance friction and risk at a threshold | "Provides guidance to business units in **balancing user experience and risk strategies through identified threshold**" | [GCash Risk/Fraud Data Analyst](https://www.linkedin.com/jobs/view/risk-fraud-data-analyst-at-gcash-mynt-globe-fintech-innovations-inc-2894308299) | c. 2022 | Company | High (text) |

### What the postings do **not** say
Across the 2024–2026 postings reviewed, there is **no mention** of: backtesting, champion-challenger, shadow mode, A/B tests, holdout samples, propensity logging, off-policy evaluation, uplift modelling, or randomised audit arms. Searches for `"champion/challenger" fraud Philippines`, `"shadow mode" fraud Philippines` and similar returned no Philippine bank/fintech page. This is a **search-based absence**, not proof of absence. It is, however, consistent with the monitoring-and-approval language that does appear.

### Inferences
- The evaluation artefact that actually exists inside these firms is the **strategy change note**: business justification, expected impact, approvals, plus post-deployment monitoring and QA. A research contribution that upgrades this artefact is more adoptable than one that proposes a new experiment platform.
- "Expected impact" in a change note is exactly where selection bias bites: it is usually estimated from the labelled cases the current policy produced.

### Gaps
- Whether any firm runs shadow scoring or challenger models internally is unknown; it would not appear in a job ad.
- Postings do not reveal sample sizes, label definitions, or how "expected impact" is computed.

---

## 3. Detection stack: rules vs ML, real-time scoring, vendors

### Takeaway
The modal Philippine stack is a **real-time rules engine with ML overlays**, device/behavioural signals, and a case-management layer. GCash publicly describes a purpose-built Fraud Management System with "thousands of risk variables"; SeaBank and UnionBank describe rule-centric operations; CIMB and Tonik claim real-time AI detection. Third-party platforms are used (NICE Actimize at GoTyme; TMX/Instinct at UnionBank), but the largest players emphasise in-house systems.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| GCash operates an in-house **Fraud Management System** as a real-time decision engine | "**Fraud Management System ("FMS")**, a real-time decision engine that analyzes transaction velocity and behavioral signals against **thousands of risk variables**" | [Mynt Preliminary Prospectus – Summary](https://cdn.prod.website-files.com/657bc5bc0b611d972cc8007f/6aaa5bbd8c4093fc2e11e219_Mynt%20Preliminary%20Prospectus%20-%20Summary%20(2026%20September%2010).pdf) | 10 Sep 2026 | Primary (IPO filing) | High |
| GCash layers behavioural biometrics, real-time payload monitoring, adaptive profiling | Four pillars: "**behavioral biometrics**"; "**payload systems** that monitor massive transaction volumes in real time"; "**adaptive risk profiling**"; "cloud-based architecture"; "continuously profiles consumer behavior" | [Mynt newsroom](https://mynt.com.ph/newsroom/gcash-advances-ai-powered-fraud-protection-to-safeguard-digital-payments) | 27 Mar 2026 | Company | Medium |
| GCash frames AI phishing/smishing as its dominant threat | "'**AI-generated phishing and smishing are the biggest problems** across different services that we have,' Beroña shared" | Same | 27 Mar 2026 | Company | Medium |
| GCash also polices the merchant network, not just users | "blocked more than **6,700 suspicious merchant accounts** linked to QR Ph-related scams" | [FintechNewsPH](https://fintechnewsph.com/gcash-cybersecurity-ai-growth/) | 27 Jul 2026 | Independent (secondary) | Medium |
| GCash runs risk/fraud modelling on Alibaba Cloud PAI | "AI model development for **risk modeling, fraud detection**, and user insights"; services include MaxCompute, Hologres, PAI, ZOLOZ Real ID | [AIUseCaseHub](https://www.aiusecasehub.com/cases?company=GCash) | Jun 2026 | Third-party aggregator | Low–Medium |
| UnionBank uses outlier detection **plus graph/network analytics** | "outlier detection ... establishes a user's normal pattern"; "network analysis to detect fraudulent relationships"; "expand ... to **three degrees of connection**"; measured "**centrality**" | [Rappler](https://www.rappler.com/business/unionbank-uses-voice-authentication-artificial-intelligence-fight-fraud/) | 23 Nov 2023 | Independent | High |
| UnionBank claims graph features detect more fraud faster | "**19 percent more fraudulent transactions** were detected by applying fraud indicators to include second and third degrees, with **80 percent saved for the turnaround time**" (wording ambiguous) | [Daily Tribune](http://tribune.net.ph/2024/01/08/ai-eases-banks-fraud-detection); [SunStar](https://www.sunstar.com.ph/manila/unionbank-improves-fraud-detection-rate-turnaround-time-with-ai) | Jan 2024 | Company PR reprinted by outlets | Medium |
| UnionBank also uses voice authentication and behavioural/network signals | Voice authentication PoC for callers; outlier detection flags anomalies then "human investigators can then take over" | [Rappler](https://www.rappler.com/business/unionbank-uses-voice-authentication-artificial-intelligence-fight-fraud/) | Nov 2023 | Independent | Medium |
| CIMB claims real-time AI detection on app usage and transaction patterns | "CIMB employs **AI-powered fraud detection** to analyze app usage and spot suspicious transaction patterns **in real time**"; biometric verification; "advanced money-tracing capabilities to flag fraud" | [Context.ph](https://context.ph/2026/07/02/digital-lender-boosts-app-security-introduces-money-lock-features-to-fight-rising-digital-fraud) | 2 Jul 2026 | Independent (company claims) | Medium |
| Tonik uses device, behavioural and third-party data for credit and fraud signals | "Tonik uses **device, behavioural, in-app and third-party data** to extract **credit and fraud indicators**"; "controlled automation with clear decision rights" | [The Banking Academy](https://thebankingacademy.com/updates-and-articles/ai-autonomy-stops-where-banks-cannot-account-for-decisions) | 25 Jun 2026 | Trade publication (interview) | Medium |
| Tonik's terms disclose automated/AI fraud decisioning and training on de-identified data | "Tonik may use **automated systems and AI tools** ... **detecting and preventing fraud**"; "may use **de-identified or aggregated data** to develop, improve, and train its AI systems" | [Tonik T&Cs](https://tonikbank.com/general-terms-and-conditions) | updated 31 Oct 2026 | Company (legal) | High |
| GoTyme deployed NICE Actimize cloud FRAML at launch | "NICE Actimize will provide ... **Suspicious Activity Monitoring, Customer Due Diligence (CDD-X), Sanctions Screening (WL-X), and IFM-X** end-to-end enterprise fraud prevention" | [Financial IT](https://financialit.net/news/artificial-intelligence/nice-actimize-powers-innovation-gotyme-bank-its-cloud-financial-crime) | 22 Sep 2023 | Vendor press release | Medium (deployment real), Low (performance) |
| NICE Actimize is the clearest documented third-party FRAML deployment in PH | "In the Philippines, **GoTyme Bank selected NICE Actimize in 2023** for cloud-based deployment covering AML, enterprise fraud management..." | [ZIGRAM](https://www.zigram.tech/article/top-10-framl-solution-providers-philippines) | 15 Oct 2026 | Vendor/consultancy marketing | Low |
| UnionBank's tooling includes TMX and Instinct analytics | Required certifications: "**TMX analytics training Instinct analytics training**" | [UnionBank job posting](https://ph.linkedin.com/jobs/view/fraud-analytics-officer-at-unionbank-4332585941) | Feb 2026 | Company (job posting) | Medium |
| BSP now mandates the stack's capabilities | Circular 1213 requires a "robust **Fraud Management System (FMS)** capable of rapidly detecting, preventing, and blocking disputed, suspicious, or other fraudulent transactions"; 5 capability areas incl. real-time monitoring | [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Published%20Issuances/Images/Circular_1213.pdf) | Jun 2025 | Primary (regulator) | High |
| BSP Circular 1213 is explicitly about real-time detection, identity integrity, authentication and financial-crime monitoring | "Circular 1213 strengthens controls across **real-time fraud detection, identity integrity, authentication security, customer-protection alerts, and financial-crime monitoring**" | [Mynt newsroom](https://mynt.com.ph/newsroom/gcash-advances-ai-powered-fraud-protection-to-safeguard-digital-payments) | Mar 2026 | Company | Medium |

### Inferences
- Rules remain the backbone because they are explainable to auditors and adjustable within a shift; ML is an overlay that must justify itself against FPR and operational load.
- The presence of **case management** and **link analysis** in GCash's and UnionBank's descriptions means graph/network signals are already operational, which weakens "graph ML for mule detection" as a novel contribution.
- Vendor penetration is real but narrower than vendor marketing implies; the biggest wallets appear to build in-house, which means **proprietary label pipelines**, not vendor-provided ones.

### Gaps
- No public confirmation of which vendor (if any) Maya, GCash, CIMB or Tonik use for core detection; GCash's in-house FMS suggests not a turnkey vendor.
- No information on scoring latency, model refresh cadence, or feature stores.

---

## 4. Manual review: volumes, capacity, SLAs, cost, false positives

### Takeaway
There are **no public Philippine numbers** for alerts per day, cases per analyst, cost per case, or false-positive rate at any of the named firms. The best operational evidence is qualitative: 24/7 shift teams, named SLAs, branch-based investigation at UnionBank, and a documented 40% reduction in alerts needing investigation after graph features were added. Any model in the research project must therefore treat capacity as a **parameter to be elicited**, not a published constant.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| UnionBank's alerts were investigated manually by branch staff | "Only when these transactions are flagged do staff at the **branch** conduct a **manual investigation**" | [Rappler](https://www.rappler.com/business/unionbank-uses-voice-authentication-artificial-intelligence-fight-fraud/) | Nov 2023 | Independent | High |
| Better network features cut UnionBank's investigative load | "the bank **reduced the number of alerts that were in need of investigation by 40%**, freeing up branch manpower" | Same | Nov 2023 | Independent | High |
| UnionBank frames false positives as investigator time | "there can be so many **false positives** in suspicious transaction reporting, but because we have an AI model in place, we've brought these findings down significantly. This gives **investigators more time to focus on the real critical cases**" | [GMA News](https://www.gmanetwork.com/news/money/companies/935915/unionbank-taps-ai-to-detect-suspicious-transactions/story) | 11 Feb 2025 | Independent | High |
| GCash runs a shift-based detection centre with named SLAs | "Manages the Transaction Fraud team **shift**"; "**Escalations and SLAs** are followed particularly with updates provided to the Transaction Fraud Detection Head and **Fraud Detection Center Head**" | [GCash Fraud Analyst Manager](https://fincrimedesk.com/jobs/fraud-analyst-manager-gcash-mynt-00016926) | Oct 2026 | Company | High |
| GCash's job ad warns of long shifts and overtime | "more than 8 hours a day ... may be requested to work even on non-scheduled days" | Same | Oct 2026 | Company | High (quote), Medium (workload inference) |
| Maya reviews investigation quality and team output against KRAs | "Review accuracy of investigation results and of actions taken"; "Evaluate, approves and corrects output of the team to ensure fulfillment of **quantitative/qualitative goals and KRA's**" | [Maya Senior Associate, Fraud Investigations](https://ph.linkedin.com/jobs/view/senior-associate-fraud-investigations-at-maya-4488635918) | Nov 2026 | Company | High |
| CIMB offers 24/7 reporting for unauthorized transactions | "continuous ease of contact through **24/7 customer support**, allowing users to report unauthorized transactions immediately via the #CIMB hotline or the in-app Help Center" | [Context.ph](https://context.ph/2026/07/02/digital-lender-boosts-app-security-introduces-money-lock-features-to-fight-rising-digital-fraud) | Jul 2026 | Independent (company claims) | Medium |
| Tonik separates general support hours from 24/7 fraud reporting | "customer service team is available from 6:00 AM to 9:00 PM. For **fraud related concern, our hotline is available 24/7**" | [Tonik FAQ](https://tonikbank.com/faq/how-do-i-report-suspicious-transaction) | accessed Nov 2026 | Company | High |
| Some "unauthorized transaction" reports are not fraud at all | GCash tells users to first "Check other platforms where you linked GCash: You may have **subscriptions** on platforms (i.e., App Store, Google Play Store, Netflix, Spotify)" | [GCash Help Center](https://help.gcash.com/hc/en-us/articles/4416637093145-Report-unauthorized-transactions-in-my-GCash-account) | indexed Nov 2026 (page 403) | Company (via search index) | Medium |
| No regulator publishes fraud caseloads or time per case | "**There is no public figure.** No regulator publishes caseloads or time per case for bank fraud teams, and the numbers that circulate online have no traceable source." | [Botminds](https://www.botminds.ai/solutions/fraud-case-management/day-in-the-life-of-a-fraud-analyst) | 26 Oct 2026 | Vendor blog | Low (but accurate as a statement about public data) |
| Cross-industry benchmark: half of investigation teams close cases within 30 days | "**51%** of fraud investigation teams close cases within **30 days**"; "50% of fraud investigators have an average caseload ... **<5** at any given time"; banking average caseload 19 | [ACFE 2025 Benchmarking Report](https://www.acfe.com/-/media/files/acfe/pdfs/in-house-fraud-investigation-teams-benchmarking-report-2025.pdf) | Jan 2025 | Industry survey (global, cross-sector) | Low–Medium (not PH, not fintech) |

### Inferences
- Review capacity is a **first-class constraint**: UnionBank's headline benefit was not more fraud caught but fewer alerts needing humans; GCash staffs shifts and overtime; Tonik routes fraud to a dedicated 24/7 line.
- Because branch staff at UnionBank did the investigating, label quality historically depended on **non-specialist** judgement — a plausible source of label noise that a specialist fraud-ops model would not have.
- The absence of published FPR/caseload numbers is itself a finding: vendors and banks compete on detection claims, not on review economics.

### Gaps (do not fill these with invented numbers)
- Alerts/day, cases/analyst/day, average handle time, cost/case, SLA hours, FPR, and review-confirmed fraud rate for every named firm.
- How much review is outsourced to BPOs, and whether BPO QA differs from in-house QA.
- Whether "review" means blocking, holding, stepping up, or only closing an alert.

---

## 5. Label sources and delays

### Takeaway
Labels come from five uneven sources: **investigation dispositions** (fast, but only for alerted cases), **customer reports** (bounded by a 15-day reporting window at GCash), **BSP/consumer complaints** (second-level, slow, ~120k/year), **dispute/chargeback outcomes** (network clocks, weeks-to-months), and **mule/AFASA investigations** (legal, slowest). The pipeline is selective by construction: a transaction can only be labelled if the incumbent policy alerted on it, a customer reported it, or a dispute was raised. There is no public evidence of a negative-label sampling process.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| Investigation outcomes are captured for analytics | "Ensure output of actions and activities are properly recorded and documented in the system for **strategic analytics**" | [Maya Senior Associate, Fraud Investigations](https://ph.linkedin.com/jobs/view/senior-associate-fraud-investigations-at-maya-4488635918) | Nov 2026 | Company | High |
| Investigation outputs are QA'd, so labels have a review layer | "**Review accuracy of investigation results** and of actions taken on suspected accounts"; CIMB has a "Lead for **Fraud Quality Assurance**" | Maya posting; [CIMB](https://www.cimbbank.com.ph/en/about-us/news-room/2026/financial-fraud-101-what-filipinos-need-to-understand-to-protect-their-money.html) | 2026 | Company | Medium–High |
| GCash customers must report within **15 days** of the transaction | "**Report the transaction within 15 days of the transaction date** by ..." | [GCash Help Center](https://help.gcash.com/hc/en-us/articles/4416637093145-Report-unauthorized-transactions-in-my-GCash-account) | indexed Nov 2026 (page 403) | Company (via search index) | Medium |
| Customer reports are a real label stream but include non-fraud noise | GCash's own first step is to check subscriptions and linked platforms before reporting | Same | 2026 | Company | Medium |
| BSP complaint volume is large and growing | "the Bank received and processed **over 120,000 new complaints** ... a **72.6-percent rise from 70,112 in 2024**"; "19,181 in 2021" | [BSP Annual Report 2025](https://www.bsp.gov.ph/Media_And_Research/Annual%20Report/AnnRep_2025.pdf); [Inquirer](https://business.inquirer.net/604842/consumer-complaints-on-the-rise) | 2026 | Primary; independent | High |
| Unauthorized transactions are a minority of complaints | "**13 percent** were categorized as **unauthorized transactions**" in 2024 | [Manila Bulletin](https://mb.com.ph/2025/06/11/bsp-consumer-complaints-jump-62-in-2024-mediation-success-rate-improves) | 11 Jun 2025 | Independent (BSP briefing) | High |
| BSP complaints are a **second-level** channel, so they arrive after the institution's own process | "the BSP said this **first-level complaint is required** before escalating the matter to the central bank"; "No wrong door" policy | [PIA](https://pia.gov.ph/news/bsp-urges-public-check-protect-financial-info-report-scams/); [BusinessMirror](https://businessmirror.com.ph/2026/09/14/consumer-complaints-handled-by-bsp-exceeded-full-year-2025-tally-says-official) | Nov 2026; Sep 2026 | Government; independent | High |
| BSP mediation outcomes show long tails and incomplete resolution | 1,188 cases handled; 876 concluded; **409 successful, 144 failed, 323 terminated**; 37 of 68 formal complaints still pending at year-end | [BSP Annual Report 2025](https://www.bsp.gov.ph/Media_And_Research/Annual%20Report/AnnRep_2025.pdf) | 2026 | Primary | High |
| AFASA creates a **30-day hold** window, i.e. a potential 30-day label delay | "Institutions may **hold disputed funds for up to 30 days** ... based on findings from their own or another BSI's fraud management system or on complaints from account owners" | [BSP Annual Report 2025](https://www.bsp.gov.ph/Media_And_Research/Annual%20Report/AnnRep_2025.pdf); [Manila Bulletin](https://mb.com.ph/2026/08/10/record-banking-complaints-hit-bsp-amid-digital-shift) | 2026 | Primary; independent | High |
| Only a handful of AFASA cases have reached BSP formally | "five financial fraud cases from the Cybercrime Investigation and Coordinating Center since Republic Act No. 12010 or AFASA took effect" | [BusinessWorld](https://bworldonline.com/banking-finance/2026/08/10/768944/bank-consumer-complaints-rise-amid-tighter-regulations/) | 10 Aug 2026 | Independent | Medium |
| Chargeback/dispute clocks are long and source-specific | "60 days from statement date (BSP), but card networks let issuers re-present up to 120–540 days"; "45 days (cards) / 30–90 days (wallets)" | [Respicio & Co.](https://www.respicio.ph/commentaries/how-to-refund-unauthorized-online-payment-deductions) | 31 Jul 2025 | Law-firm commentary, self-disclaimed as possibly AI-assisted | Low |
| AFASA criminalises money muling and social engineering, creating investigation-derived mule labels | AFASA "defines and penalizes ... **money muling** and **social engineering schemes**"; BSP can obtain account information | [BSP Annual Report 2025](https://www.bsp.gov.ph/Media_And_Research/Annual%20Report/AnnRep_2025.pdf) | 2026 | Primary | High |

### Inferences
- The label set is the union of **(alert ∧ reviewed)**, **(reported ∧ within 15 days)**, **(disputed ∧ resolved)**, and **(investigated ∧ concluded)**. Each term has a different base rate, delay, and error process.
- The **denominator is unobservable**: transactions never alerted and never reported have no label, and there is no public evidence of random sampling to estimate that cell.
- Label delay is **multi-modal**, not a single lag: minutes-to-hours for auto-blocked cases, days for review, ~2 weeks for customer reporting, ~30 days for AFASA holds, weeks-to-months for chargebacks and BSP mediation.
- "Terminated" BSP cases (323/876) are labels that never resolve — a real missing-outcome category that naive pipelines would drop or code as negative.

### Gaps
- No public disposition taxonomy, label definition, or inter-rater agreement for any firm.
- No data on what fraction of alerts are closed as "no fraud" versus "insufficient evidence".
- No evidence that any firm samples non-alerted transactions to estimate false negatives.
- The 15-day GCash window is a reporting rule, not necessarily the label cutoff used internally; unconfirmed.

---

## 6. Model and policy evaluation practice

### Takeaway
Observed practice is **monitoring, QA, business-case approval, and audit readiness** — not causal evaluation. Firms track detection performance, FPR, monthly targets, and rule/model effectiveness; they document strategy changes with expected impact and approvals; they prepare evidence for internal audit and regulators. No public Philippine evidence was found for champion-challenger, shadow mode, holdout evaluation, randomised audits, or off-policy evaluation. The regulator is moving toward formal model-risk management, which sharpens the gap without yet prescribing counterfactual methods.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| GCash's evaluation artefact is a documented business case with expected impact and approvals | "Ensuring all proposed strategies are **documented thoroughly, including the business justification, expected impact, and appropriate approvals**" | [GCash Fraud Analytics Manager](https://fincrimedesk.com/jobs/fraud-analytics-manager-gcash-mynt-00020563) | Oct 2026 | Company | High |
| GCash monitors deployed strategies periodically | "Performs **periodic strategy review assessment of deployed strategies** in the Risk Engine"; "monitoring dashboards for **daily strategy monitoring performance**" | [GCash Risk/Fraud Data Analyst](https://www.linkedin.com/jobs/view/risk-fraud-data-analyst-at-gcash-mynt-globe-fintech-innovations-inc-2894308299) | c. 2022 | Company | High (text) |
| GCash QA's strategy quality, implying a review gate before deployment | "Lead the **quality assurance of fraud strategies** developed by the analysts" | [GCash Fraud Analytics Manager](https://fincrimedesk.com/jobs/fraud-analytics-manager-gcash-mynt-00020563) | Oct 2026 | Company | High |
| GCash testifies that AI models get validation and stress-testing — but the quoted context is its customer-service AI, not fraud models | "subjecting our **AI models** to regular **validation and stress-testing** to mitigate risks such as automated errors and hallucinations" (context: "Gigi" customer support) | [Mynt Prospectus Summary](https://cdn.prod.website-files.com/657bc5bc0b611d972cc8007f/6aaa5bbd8c4093fc2e11e219_Mynt%20Preliminary%20Prospectus%20-%20Summary%20(2026%20September%2010).pdf) | 10 Sep 2026 | Primary | High (quote), Low (fraud applicability) |
| UnionBank evaluates strategies against monthly business targets | "Ensure that the **metrics/targets set by the business** that highlight the effectiveness of fraud strategies are **attained on a monthly basis**" | [UnionBank Fraud Analytics Officer](https://ph.linkedin.com/jobs/view/fraud-analytics-officer-at-unionbank-4332585941) | Feb 2026 | Company | High |
| UnionBank tests whether a deployed control is "effective and efficient" — an outcome metric, not a counterfactual | "Ensure that the strategy and/or control to be deployed are **effective and efficient in capturing fraud activities**" | Same | Feb 2026 | Company | High |
| SeaBank evaluates system enhancements and verifies deployment | "Assists the Fraud Risk Management Lead in **evaluating fraud system enhancements, testing and in deployment verification**"; "fraud rule ... **performance monitoring**" | [MariBank Fraud Risk Analyst](https://ph.linkedin.com/jobs/view/fraud-risk-analyst-risk-seabank-at-seabank-philippines-inc-a-rural-bank-4117496964) | 2025 | Company | High |
| SeaBank reports fraud risk to regulators and group entities, creating an external validation audience | "preparation of reports, data and other documentation ... provided to internal teams (such as **Compliance and Internal Audit**) and external teams (such as other SEA entities and **regulators**)" | Same | 2025 | Company | High |
| BSP requires continuous calibration, stress testing, and independent review of fraud systems | Circular 1213 requires "**constant calibration**" via continuous data analysis, risk assessments, adaptive rule adjustments, ML refinements, "**regular stress testing**", "**independent review and audits**" | [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Published%20Issuances/Images/Circular_1213.pdf) | Jun 2025 | Primary | High |
| BSP is drafting model-risk-management rules covering the full lifecycle, including AI/ML | Framework covers "development, **validation**, implementation, use and **monitoring**"; "This also includes **artificial intelligence and machine learning**"; two-year transitory period | [Inquirer](https://business.inquirer.net/532242/bsp-wants-banks-to-adopt-model-risk-management); [BSP draft PDF](https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf) | 25 Jun 2025 | Independent; primary draft | High (draft status), Medium (finalisation) |
| BSP's operational-risk capital rules now respond to historical fraud/cyber losses | Circular 1241 (9 Oct 2026) adopts Basel III operational-risk framework responsive to "income and historical losses from risks such as **cyberattacks, fraud**, and technology failures" | [PhilBizNews](https://thephilbiznews.com/2026/10/19/bsp-tightens-bank-risk-rules-sets-full-rollout-in-2027/) | 19 Oct 2026 | Independent (secondary) | Medium |
| No Philippine evidence of champion-challenger / shadow / A-B testing was found | Searches for `"champion/challenger"`, `"shadow mode"`, fraud + Philippines returned no PH bank/fintech source; no job posting mentions them | This review (search-based) | Nov 2026 | Negative finding | Medium (absence in public sources) |

### Inferences
- The **evaluation gap is real but differently shaped than "no evaluation"**: firms do evaluate, but on the labelled subset produced by the incumbent policy, using before/after monitoring and business judgement. That is exactly the selective-labels problem, without the vocabulary.
- BSP Circular 1213's "independent review and audits" plus the draft MRM's "validation" create a **regulatory customer** for a defensible evaluation protocol, even if no product team asks for one.
- Because no firm publicly runs random audits, the proposed method cannot assume an existing audit arm; it must show how to get partial identification from logs alone, and what a small audit arm would buy.
- Operational-risk capital (Circular 1241) gives a financial channel: better evaluation → better fraud loss estimates → capital and provisioning. This is a stronger adoption argument than academic novelty.

### Gaps
- Whether any firm uses holdout samples, shadow scoring, or challenger models internally.
- Whether "independent review" under 1213 is done by internal audit, a model-validation team, or an external vendor.
- Whether the draft MRM circular has been finalised in 2026; searches found no final issuance.
- No public evidence of a failed or biased fraud-model launch in the Philippines, so the "limitations/failures" question is unanswered beyond incident reporting (e.g., the 2023 NPC phishing finding and the 2024 GCash incident).

---

## 7. Fraud types: what dominates operations

### Takeaway
Consumer-facing operations are dominated by **scams and account takeover via phishing/smishing**, with **mule accounts** as the cash-out layer. Card-not-present fraud matters for card issuers, but the largest wallets' public messaging and the regulator's enforcement agenda centre on social engineering and money muling. Unauthorized-transaction complaints are a minority of all BSP complaints, which matters for label volume.

### Evidence

| Claim | Evidence / quote | Source | Date | Type | Conf. |
|---|---|---|---|---|---|
| GCash says AI-generated phishing and smishing are its biggest fraud problem | "'**AI-generated phishing and smishing are the biggest problems** across different services that we have'" | [Mynt newsroom](https://mynt.com.ph/newsroom/gcash-advances-ai-powered-fraud-protection-to-safeguard-digital-payments) | 27 Mar 2026 | Company | Medium |
| AFASA's target offences are social engineering and money muling | AFASA penalises "**money muling**" and "**social engineering schemes**"; BSP can investigate accounts suspected of scam involvement | [BSP Annual Report 2025](https://www.bsp.gov.ph/Media_And_Research/Annual%20Report/AnnRep_2025.pdf) | 2026 | Primary | High |
| BSP's 2024 complaint mix: unauthorized transactions 13% | "**13 percent** were categorized as **unauthorized transactions**" | [Manila Bulletin](https://mb.com.ph/2025/06/11/bsp-consumer-complaints-jump-62-in-2024-mediation-success-rate-improves) | 11 Jun 2025 | Independent (BSP briefing) | High |
| CIMB describes phishing as among the most common PH fraud schemes | "**Phishing is among the most common types of fraud schemes** targeting consumers in the Philippines, according to Statista" | [CIMB newsroom](https://www.cimbbank.com.ph/en/about-us/news-room/2026/financial-fraud-101-what-filipinos-need-to-understand-to-protect-their-money.html) | 26 Aug 2026 | Company (citing Statista) | Medium |
| Survey evidence: most Filipino consumers were targeted | "**72 percent** of surveyed Filipino consumers were targeted by digital fraud in late 2025, with victims losing an average of **₱50,000**" (TransUnion, via Context.ph) | [Context.ph](https://context.ph/2026/07/02/digital-lender-boosts-app-security-introduces-money-lock-features-to-fight-rising-digital-fraud) | 2 Jul 2026 | Independent (survey) | Medium |
| Card fraud is a distinct operational stream | GCash Fraud Analyst Manager requires "Knowledgeable on **card fraud transactions**"; UnionBank requires Visa/Mastercard fraud-prevention certification | [GCash](https://fincrimedesk.com/jobs/fraud-analyst-manager-gcash-mynt-00016926); [UnionBank](https://ph.linkedin.com/jobs/view/fraud-analytics-officer-at-unionbank-4332585941) | 2026 | Company | High |
| Mule/merchant networks are an operational target | GCash blocked "**6,700 suspicious merchant accounts** linked to QR Ph-related scams" | [FintechNewsPH](https://fintechnewsph.com/gcash-cybersecurity-ai-growth/) | 27 Jul 2026 | Independent (secondary) | Medium |

### Inferences
- The dominant decision is not only "is this transaction fraudulent?" but "**is this customer being coached?**" — an authorised-push-payment problem where the customer is complicit at authorisation time and the label arrives later as a complaint.
- Mule accounts turn the problem into a **network/entity** problem, which is why graph analytics and merchant-network enforcement appear in GCash and UnionBank descriptions.
- Because unauthorized-transaction complaints are only ~13% of BSP complaints, complaint volume is a **poor proxy** for fraud volume; it is a proxy for escalations.

### Gaps
- No public, firm-level loss split by fraud type for any named company.
- No data on what share of alerts are scam/APP versus ATO versus CNP versus mule.
- Incident reporting (e.g., 2023 NPC phishing finding, 2024 GCash incident) is not granular enough to infer detection performance.

---

## Synthesis

### The operating model

Philippine fintech fraud work is a **four-part assembly line** with a fifth, external check:

1. **Decision strategy** owns the policy: rules, thresholds, risk-engine configuration, the friction/risk trade-off, and the monthly target. At GCash this is an explicit job family reporting to a Head of Decision Strategy; at UnionBank it is a Fraud Analytics Officer; at SeaBank it is the Fraud Risk Management Lead plus a senior analytics specialist.
2. **Analytics / ML** owns models, monitoring dashboards, MIS and ad-hoc deep dives. Only GCash (Fraud Analytics Manager), Maya (research under the CTO) and UnionBank (AI CoE) show dedicated model-building capacity. Elsewhere the same person does rules, SQL, reporting and vendor liaison.
3. **Fraud operations / investigations** owns alerts, cases, customer contact, dispositions and 24/7 coverage. GCash runs shift teams in a Fraud Detection Center with named SLAs; Maya runs Fraud Investigations with QA and KRAs; UnionBank historically used branch staff; CIMB and Tonik route fraud to 24/7 lines. Some of this work is outsourced to BPOs (Cognizant, Probe CX, TCS).
4. **Product / vendor management** owns the tooling: POC, RFI/RFP, deployment verification, benefits realisation (GCash Product Owner; Maya Fraud Risk Systems; SeaBank deployment verification).
5. **Second line / external**: compliance, internal audit, regulators. SeaBank explicitly prepares fraud data for Compliance, Internal Audit, other SEA entities and regulators; BSP requires independent review and audits under Circular 1213.

The stack itself is **rules-first, ML-augmented**. GCash's IPO filing describes a real-time FMS scoring "thousands of risk variables"; UnionBank combines outlier detection with graph centrality; SeaBank manages a "fraud rule cycling process"; UnionBank's job ad names TMX and Instinct; GoTyme is the clearest third-party FRAML deployment (NICE Actimize). Device, behavioural and network signals are already operational at the large players, which narrows the novelty space for "graph ML" or "behavioural analytics" as contributions.

### The label pipeline

A transaction gets a label through one of five doors, each with a different clock and a different selection rule:

| Door | Who creates the label | Typical delay | Selection bias |
|---|---|---|---|
| Alert → investigation disposition | Fraud ops analyst; QA'd by a senior/lead | Minutes to days | Only transactions the incumbent policy alerted on; capacity determines which alerts get reviewed |
| Customer report | Customer; triaged by support/fraud | Report must be filed within 15 days; resolution later | Only customers who notice and report; includes non-fraud (subscriptions, family transfers) |
| BSP / consumer complaint | Regulator's CAM, after first-level complaint | Weeks | Only escalations; ~13% of complaints are unauthorized transactions |
| Dispute / chargeback | Issuer/acquirer workflow | Weeks to months | Only card/eligible rails; outcome depends on network rules |
| AFASA / mule investigation | Bank + law enforcement/regulator | Up to 30-day hold; longer for cases | Only accounts that surface through FMS or complaints; legal thresholds |

Three consequences follow, and they are the empirical core of the proposed project:

- **Selection.** The label set is generated by the current policy. A transaction that the policy approves and nobody reports is unlabelled, not negative. Any offline AUC or precision computed on this set is a statement about the *reviewed* population, not the transaction population.
- **Delay.** Labels arrive in multiple modes, from immediate block confirmation to 30-day holds to multi-month mediation. A model retrained on "matured" labels is always training on a lagged, partially observed version of the world.
- **Definition noise.** "Fraud" means different things at each door: a scam victim authorised the payment; an ATO victim did not; a mule account may be a victim or a perpetrator; a subscription complaint is neither. CIMB's Fraud QA role, Maya's "review accuracy of investigation results", and GCash's "quality assurance of fraud detections and how they were handled" are all attempts to stabilise this.

### The evaluation gap

The firms are **not** doing nothing. They monitor FPR, fraud rate and operational impact (GCash); they review deployed strategies periodically and daily (GCash); they hold strategy changes to a business case with expected impact and approvals (GCash); they track monthly target attainment (UnionBank); they evaluate system enhancements and verify deployments (SeaBank); they QA investigation accuracy (Maya, CIMB); they prepare audit evidence (Maya, SeaBank). The regulator adds calibration, stress testing and independent review (Circular 1213), and is drafting lifecycle model-risk management including AI/ML.

What is missing is the step from **monitoring** to **counterfactual comparison**. Every observed metric is computed on the population the current policy chose to alert on, review, or pay out. None of the public artefacts answers: *would a different threshold, queue order, or hold policy have produced better outcomes across the transactions we never labelled?* The vocabulary of the gap — propensity, overlap, off-policy estimation, audit arms — is absent from every posting and public document reviewed.

That is a credible research opening, but it must be sold as **upgrading the artefacts firms already produce** (the strategy change note, the QA sample, the monthly target report, the audit pack), not as importing an unfamiliar experimental regime. The regulatory tailwind is real: independent review and validation are mandated or being drafted, and operational-risk capital now responds to fraud-loss history. The constraint is data: no firm publicly samples non-alerted transactions, so the method must work from logs alone first, and quantify what a small audit arm would add.

### What would kill the project

- Evidence that GCash, Maya or a digital bank already runs **randomised audit arms or challenger models** internally. None was found publicly, but this is exactly what an insider interview would reveal.
- Evidence that BSP's independent review is satisfied by **vendor backtests on labelled data**, removing demand for a new estimator.
- Evidence that the binding operational problem is **scam intervention UX** (warn/coach/delay) rather than model selection, where labels are even sparser and the action is not a threshold.
- Inability to obtain any transaction-level data under the Data Privacy Act, making the work purely methodological.

---

## Open questions and what an insider interview must confirm

**Organisation and decision rights**
1. Who signs off a threshold change — decision strategy, fraud ops, CISO, model risk, or a committee? What evidence is required in the memo?
2. Is model validation a second-line function, the AI CoE, or the vendor? Has any fraud model been rejected or rolled back?
3. How much of alert review is in-house versus BPO, and who owns BPO QA?

**Volumes and capacity**
4. Alerts per day by typology (scam/APP, ATO, CNP, mule, account opening), and the % auto-closed versus human-reviewed.
5. Analyst handle time, cases per shift, SLA clock, and cost per case.
6. False-positive rate: numerator, denominator, and whether "false positive" means "no fraud" or "not actionable".
7. What happens to alerts when the queue is full — ageing, auto-close, or backlog? (This determines label missingness.)

**Labels**
8. The disposition taxonomy and who assigns each code; inter-rater agreement; rework rate after QA.
9. Label latency distribution by source (review, customer report, chargeback, BSP, mule investigation).
10. Whether non-alerted transactions are ever sampled or audited; if not, whether the firm believes its false-negative rate is estimable.
11. How "insufficient evidence" and "customer withdrew complaint" are coded — dropped, negative, or separate?
12. Whether labels are stored at transaction, account, or case level, and whether the label timestamp is the event or the disposition.

**Evaluation**
13. Has the firm ever run a shadow score, challenger model, holdout, or randomised hold/step-up arm? What happened?
14. How is "expected impact" computed in a strategy change note — historical backtest, judgement, vendor benchmark, or pilot?
15. What does BSP's independent review actually examine — documentation, backtests, outcome monitoring, or code?
16. Would the firm share de-identified logs for a methods pilot, and under what DPA/DPO conditions?
17. Does the firm measure customer harm (friction, abandonment, complaint) alongside fraud loss, and how is the trade-off priced?

**Fraud mix**
18. Loss and alert share by fraud type; whether scam/APP or ATO drives the queue.
19. How mule accounts are identified and what proportion of mule labels come from law enforcement versus internal graph analysis.

---

## Source quality note

- **Primary:** Mynt Preliminary Prospectus Summary (Sep 2026); BSP Circular 1213; BSP Annual Report 2025; BSP draft MRM circular; company legal terms (Tonik).
- **Company-published but not independent:** GCash/Mynt newsroom, CIMB newsroom, Tonik FAQ, job postings. Useful for roles, tooling and self-described process; not evidence of performance.
- **Independent:** Rappler (with a sponsorship disclosure for the 2023 UnionBank piece), GMA News, Inquirer, BusinessWorld, Manila Bulletin, BusinessMirror, PIA, FintechNewsPH, Context.ph, The Banking Academy.
- **Vendor/consultancy (treat as marketing):** NICE Actimize, Featurespace, ZIGRAM, Botminds, AIUseCaseHub, the unofficial "SAS battle cards" site.
- **Low-confidence:** law-firm commentaries that disclaim accuracy (Respicio), cross-industry benchmarks (ACFE), and any third-party aggregator describing vendor deployments.

**Do not cite as fact without an insider check:** any specific alert volume, caseload, cost per case, false-positive rate, label delay in days, or claim that a named firm uses a named vendor. The public record does not support them.
