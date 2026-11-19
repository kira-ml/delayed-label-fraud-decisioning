# Alternative Framings for a Philippine Fintech Fraud Research Project

**Prepared:** 2026-11-19  
**Scope:** Compare seven candidate problem framings for a flagship ML research project in Philippine fintech fraud, assess each against documented Philippine evidence and public-data feasibility, and recommend a primary framing plus a secondary component.  
**Rule used throughout:** Primary evidence (regulator, law, peer-reviewed paper, dataset paper) is separated from secondary reporting and vendor claims. Inferences are labelled as inferences. Where the evidence is thin, that is stated rather than filled in.

---

## 1. What is the documented evidence for each framing?

### Bottom line

1. **The best-documented Philippine problem is scam / authorized push payment (APP) fraud (B).** Social engineering, account takeover, and identity theft account for **76% of reported cyber-fraud losses** in BSP's H1 2025 surveillance, and BPI, citing banking-industry data, reports that social engineering is **39% of fraudulent transactions and 36% of fraud-related losses**. AFASA, BSP Circular 1213, and BSP Circular 1215 give the problem a legal and operational spine.
2. **The best data-problem fit is account-opening / KYC fraud (F).** The Bank Account Fraud (BAF) dataset — the dataset the current project already uses — is **not transaction authorization data**. It is one million online **bank account-opening applications**, built around the identity-theft and fictional-identity fraud modes. The BAF paper explicitly discusses selective labelling: pre-screened/rejected applicants are left out, so the observed labels are not a random sample of all applications.
3. **The current framing (A) is methodologically strong but domain-mismatched.** It evaluates a transaction approve/review/block policy on account-opening data, and its Philippine evidence is indirect (regulatory requirements, job posts, academic theory). It is not supported by public evidence that Philippine teams make bad launch decisions because of selective-label bias.
4. **Recommendation: A + F + C.** Keep A's method — selective/delayed-label policy evaluation — but change the decision unit from transaction authorization to **account-opening fraud decisioning** (F), and add **capacity-constrained review/triage** (C) as the operational layer. Use **B** as the harm narrative and the future extension if intervention-level data ever becomes available. Use **E** only as a governance hook, and correct the premise: **BSP Circular 1213 is a fraud-management-system (FMS) circular, not a model-risk-management (MRM) circular.** The MRM guidelines were issued as a June 2025 draft, and I found no evidence of finalization.
5. **Do not make D, E, or G the flagship.** D is crowded and has no Philippine graph data; E is governance rather than ML research; G is not measurable with public data and is better treated as a cost parameter inside A+F.

### Takeaway

Philippine fraud is large, concentrated in scams and identity deception, and now heavily regulated. The evidence is strongest for B (scam/APP), then F (account-opening/KYC) and D (mule networks). A has regulatory and academic support but almost no direct Philippine operational evidence. E rests on a miscited circular. G is real but unquantified. C is visible in job postings and global benchmarks but not in Philippine loss data.

### 1.0 Cross-cutting macro evidence

These facts frame every option:

- **BSP-supervised financial institutions lost PHP 5.82 billion to cyberattacks in 2024**, up 2.6% from PHP 5.67 billion in 2023 — [Philstar / The Freeman, citing BSP](https://philstar.com/the-freeman/cebu-business/2025/03/27/2431410/bsp-cyber-losses-hit-p582-billion-2024).
- **BSP consumer complaints rose 62.3% in 2024 to about 70,000 cases**; **13% were unauthorized transactions**, and BSP cases covered **PHP 3.37 billion** in transactions — [Manila Bulletin, citing BSP](https://mb.com.ph/2025/06/11/bsp-consumer-complaints-jump-62-in-2024-mediation-success-rate-improves).
- **Digital payments were 57.4% of monthly retail payment volume and 59.0% of value in 2024**; by 2025 the value share fell to 53.32% (USD 125.07 billion of USD 234.57 billion) — [BSP 2024 e-payments report](https://www.bsp.gov.ph/SitePages/MediaAndResearch/MediaDisp.aspx?ItemId=7580); [BSP 2025 e-payments report](https://www.bsp.gov.ph/PaymentAndSettlement/2025_Report_on_E-payments_Measurement.pdf). The rails are now mainstream, so fraud is a mass-market problem, not a niche one.
- **CICC recorded 18,633 cybercrime complaints in 2025**, up from 10,004 in 2024 and 3,317 in 2023; **consumer fraud was 35% (6,453 complaints)**; reported losses across consumer fraud, online fraud, hacking, and phishing were **PHP 418.187 million** — [GMA News, citing CICC](https://www.gmanetwork.com/news/topstories/nation/973804/consumer-fraud-topped-cybercrime-complaints-in-2025-cicc/story/); [ABS-CBN, citing CICC](https://www.abs-cbn.com/news/business/2026/10/26/billions-lost-to-scams-why-filipinos-still-trust-the-wrong-person-online-1530).
- **GASA's 2024 Philippines survey estimated USD 8.1 billion (about PHP 460 billion) lost to scams in 12 months**, with 67% of respondents encountering a scam at least monthly — [GASA report](https://gasa.org/knowledge-base/reports/state-of-scams-in-the-philippines-report-2024); [Inquirer](https://newsinfo.inquirer.net/1993340/alarming-p460b-lost-to-scams-in-ph-says-study). A later GASA release gives **PHP 121.8 billion** and an average loss of **PHP 10,427** — [GASA](https://gasa.org/knowledge-base/blog/building-a-more-trusted-digital-philippines-new-report-underscores-the-need-for-collective-action-as-scam-exposure-continues-to-rise). The spread (PHP 121.8B vs PHP 460B vs CICC's PHP 418M reported losses) reflects different methods: survey-based estimate of all scam exposure vs complaint-reported losses. **Do not treat any single GASA figure as a precise loss estimate.** Use them as evidence of scale and victimization, not as a calibration target without a sensitivity range.

**Inference:** The macro evidence supports a fraud problem that is large, digital, and scam-heavy. It does not, by itself, tell us which decision layer (onboarding, transaction, review queue, mule network) is the binding constraint. That requires framing-specific evidence.

---

### A. Selective / delayed-label policy evaluation for fraud decisioning

**Documented Philippine problem.** The indirect evidence is real but not causal:

- BSP Circular 1213 requires a Fraud Management System with **"constant calibration ... through continuous data analysis, risk assessments, adaptive rule adjustments, machine learning refinements, regular stress testing, independent review and audits, and proactive monitoring of fraud"** — [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf).
- BSP issued a **draft circular on Model Risk Management in June 2025** covering model inventory, validation, documentation, and lifecycle governance — [BSP draft](https://bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf); [BusinessWorld](https://bworldonline.com/banking-finance/2025/06/25/681158/bsp-plans-guidelines-to-manage-risks-from-firms-use-of-models); [Inquirer](https://business.inquirer.net/532242/bsp-wants-banks-to-adopt-model-risk-management). I found **no evidence that the MRM guidelines have been finalized** as of this review. The draft is not the same instrument as Circular 1213.
- GCash's **Risk/Fraud Data Analyst** job description explicitly mentions extending guidance to the fraud team on **"feedback loop"** analysis — [LinkedIn job post, cited in the existing project notes](./notes.md). This is evidence that feedback-loop analysis is a named responsibility, not that OPE is practiced.
- GCash's **Machine Learning Researcher** role covers **fraud detection, credit scoring, personalization, and entity resolution**, and asks the researcher to "publish and share research internally" — [LinkedIn](https://ph.linkedin.com/jobs/view/machine-learning-researcher-at-gcash-3183750974). This is a demand signal for research-grade fraud ML, not specifically for OPE.

**Who feels the pain.** Data science and risk strategy teams who must justify a model or policy change to risk committees and auditors; compliance teams who must evidence calibration and independent review; product teams who cannot run clean experiments because decisions censor labels. Customers feel it only indirectly, through stale or poorly targeted policies.

**Existing solutions and what is missing.** Champion–challenger tests, holdout samples, backtesting, and auditor sign-off exist. What is missing is a **defensible way to estimate the value of a new policy from logs where the incumbent policy chose which cases were reviewed, blocked, or approved, and where labels arrive late or never**. The academic literature on selective labels and OPE is mature in general — [Lakkaraju et al., KDD 2017](https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf); [Pombal et al., 2022, account-opening fraud and selective labels](https://arxiv.org/abs/2206.13183) — but fraud-specific applications are sparse. A 2026 theory paper formalizes card authorization as a sequential decision problem with **delayed, censored, corrupted, and counterfactually missing feedback**, and argues that information quality is a first-order bottleneck — [Dhama, arXiv 2605.27557](https://arxiv.org/abs/2605.27557). That paper validates the problem but also occupies the "fundamental limits" theory space; a 90-day project cannot compete on theory and should not try.

**Data needed and available.** A logged decision table with action, score, decision time, label time, label, amount, and propensity/audit flag. No Philippine dataset is public. BAF has labels and a month column but **no propensities, no action log, and no transaction-level decision**. The current V3 design simulates the logging policy and observation mechanism on BAF, which is feasible but makes the empirical claim simulation-based. IEEE-CIS and PaySim are possible replications but are transaction data, not account-opening data, and still lack propensities.

**Research contribution.** Measuring the bias of naive labeled-subset evaluation under realistic action-dependent observation; comparing naive, IPW, DR, and delay-aware estimators; quantifying rank flips; deriving the value of a small random audit arm; and publishing a logging protocol. This is a legitimate methods contribution. The weak point is that it can be read as "a methods exercise in search of a Philippine problem."

**90-day feasibility.** High **if the domain is reframed to match the data**. The V3 proposal and pilot spec already exist in `docs/v3/`; the pilot config is in `configs/v3_pilot.yaml`, but I found no pilot results file. The estimator suite and simulation are a 6–10 week build for one person. The current transaction framing adds an unnecessary validity problem.

**Failure modes / reasons to reject as currently framed.**
- **Domain mismatch:** BAF is account-opening fraud, not transaction authorization. Using `proposed_credit_limit` as a transaction amount proxy is a stretch that a reviewer can attack in one question.
- **No direct PH evidence:** no public evidence that Philippine teams make bad launch decisions because of selective labels; the case is inferential.
- **Theory competition:** Dhama (2026) already provides a general theory of delayed/censored/counterfactual feedback in card networks. A generic OPE paper risks looking derivative.
- **Simulation critique:** the observation mechanism is assumed, not observed. If the bias result depends on the simulation choices, the paper's external validity is weak.
- **Audit-arm feasibility:** a random audit arm may be operationally or legally difficult in a live fraud system; the paper can propose it, but cannot prove a bank would adopt it.

---

### B. Scam / authorized push payment (APP) intervention evaluation: warn, delay, step-up, hold, block

**Documented Philippine problem.** This is the strongest evidence base of any framing.

- **BSP:** social engineering, account takeover, and identity theft accounted for **76% of the total amount lost** to reported cyber fraud in H1 2025 — [BusinessWorld](https://bworldonline.com/banking-finance/2026/02/05/728538/social-engineering-is-top-cyberthreat-for-phl-banks/); [Philstar](https://philstar.com/business/2026/02/05/2505751/social-engineering-tops-cyber-threats-philippines-bsp-study-2025); [Manila Bulletin](https://mb.com.ph/2026/02/04/human-error-not-hacking-cited-as-top-driver-of-philippine-financial-fraud).
- **BPI, October 2026, citing banking-industry data:** social engineering schemes account for **nearly 39% of fraudulent transactions and 36% of fraud-related losses** in Philippine banking; **vishing is the most prevalent reported threat, over 21% of incidents** — [BPI newsroom](https://www.bpi.com.ph/about-bpi/news/bpi-reinforces-commitment-to-digital-security-as-it-marks-175-years-of-trust); [Newsbytes](https://newsbytes.ph/2026/10/24/social-engineering-drives-39-of-ph-banking-fraud-bpi/).
- **CICC:** 18,633 complaints in 2025, consumer fraud the top category at 35% — [GMA News](https://www.gmanetwork.com/news/topstories/nation/973804/consumer-fraud-topped-cybercrime-complaints-in-2025-cicc/story/).
- **GASA:** USD 8.1 billion / about PHP 460 billion estimated lost in 12 months; 67% encountered scams monthly — [GASA](https://gasa.org/knowledge-base/reports/state-of-scams-in-the-philippines-report-2024).
- **Law:** RA 12010 (AFASA), approved 20 July 2024, defines and penalizes financial account scamming, **money muling**, and **social engineering schemes** — [LawPhil](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html); [Judiciary e-library](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690).
- **Regulation:** BSP Circular 1213 mandates automated, real-time fraud monitoring; a Fraud Management System; velocity checks; device and account-change monitoring; geolocation; blacklist screening; behavioral anomalies (including many transfers to few recipients); a **24-hour Transaction Pause Period** after key account changes; strong/adaptive authentication; customer notification; kill switch; and money lock — [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf); [Philstar summary](https://philstar.com/business/2025/06/13/2450104/bsp-follows-through-go-beyond-otps).
- **Hold power:** BSP Circular 1215 allows covered institutions to **temporarily hold disputed funds for up to 30 calendar days** (unless extended by court), with a coordinated verification process — [BSP Circular 1215](https://www.bsp.gov.ph/Regulations/Published%20Issuances/Images/Circular_1215.pdf); [Inquirer](https://business.inquirer.net/528900/bsp-enables-banks-to-freeze-funds); [Fintech News PH](https://fintechnews.ph/67101/security/bsp-lets-banks-freeze-funds-fraud-activity/).
- **Industry practice:** GCash has a "Send Money Protect" feature, scam reporting flow, "Lock My Account," and scam warnings — [BusinessWorld](https://bworldonline.com/corporate/2024/01/24/570854/gcash-adds-feature-for-user-protection-against-scams); [GCash Help Center](https://help.gcash.com/hc/en-us/articles/4413295284377-Report-a-scam). These are interventions, but I found no public evaluation of their causal effect.

**Who feels the pain.** Customers (loss, shame, delayed reporting), fraud operations (alert volumes, holds, complaints), compliance (AFASA, BSP reporting), product/UX (friction and abandonment), and regulators (consumer protection and system trust). Scams are also a financial-inclusion problem: fear of fraud can push people back to cash.

**Existing solutions and what is missing.** Warnings, step-up authentication, transaction delays, cooling-off periods, temporary holds, blocking, reimbursement, and customer education all exist. What is missing is **credible causal evaluation of which intervention works, for whom, at what cost, and with what collateral damage**. The UK is the clearest analogy: the PSR commissioned an independent evaluation of APP scam policies, including a theory of change and a full evidence base — [Frontier Economics summary report](https://www.frontier-economics.com/media/2ctd3jq2/app-fraud-evaluation-final-summary-report-26-06-26.pdf). A 2026 practitioner study notes that there has been **"very little research evaluating what works in fraud prevention"** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2949791426000084). A registered online trial is testing generic vs scam-specific warnings and a visual fraud warning before payment confirmation in a simulated banking app — [Social Science Registry](https://www.socialscienceregistry.org/trials/15071). This is a live research gap, not a manufactured one.

**Comparable-market evidence (analogies, not Philippine data).**
- **UK:** GBP 1.17 billion stolen through fraud in 2024; APP fraud losses GBP 450.7 million; banks reimbursed GBP 267.1 million, about **59%** of APP losses — [UK Finance 2025 fraud report](https://ukfinance.org.uk/news-and-insight/press-release/fraud-report-2025-press-release). Mandatory APP reimbursement began **7 October 2024** — [PSR](https://psr.org.uk/information-for-consumers/app-fraud-performance-data). One year on, **88% of claimed APP losses were returned**, up from 66% — [PSR](https://psr.org.uk/news-and-updates/latest-news/news/one-year-on-impact-of-app-reimbursement-on-victims). PSR-commissioned analysis estimated APP fraud losses fell by **GBP 73 million per year** after the scheme — [PSR](https://psr.org.uk/news-and-updates/latest-news/news/payment-fraud-falls-by-73m-following-psr-reimbursement-scheme). This is exactly the kind of intervention-evaluation question B would study.
- **Singapore:** at least **S$1.1 billion** lost to scams in 2024 across **51,501 cases**; authorities recovered more than S$182 million and averted at least S$483 million through proactive interventions — [Singapore Police Force Annual Scams and Cybercrime Brief 2024](https://www.police.gov.sg/-/media/Spf/Media-Room/Statistics/Annual-Scams-and-Cybercrime-Brief-2024/Annual-Scams-and-Cybercrime-Brief-2024.ashx). The Shared Responsibility Framework for phishing scams took effect **16 December 2024** — [IMDA](https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2024/implementation-of-shared-responsibility-framework).
- **Brazil:** Pix fraud reached **R$4.94 billion in 2024**, up about 70% from 2023; total financial scam losses were R$10.1 billion — [IBRINC observatory](https://en.ibrinc.org.br/observatorio/fraude-financeira). The central bank's MED 2.0 recovery mechanism has been reported at about **9% recovery** — [Clearing Post](https://clearingpost.com/insights/brazil-activates-med-2-0-to-combat-pix-fraud-after-recovery-rates-stall-at-nine-percent/). This shows that instant-payment fraud is a structural problem, not a Philippine idiosyncrasy.
- **Indonesia:** the OJK's Indonesia Anti-Scam Center recorded **Rp7.9 trillion (about USD 474 million)** in online-scam losses between November 2024 and November 2025 — [Jakarta Globe](https://jakartaglobe.id/news/online-scams-drain-474-million-from-indonesians-in-a-year-ojk-says). A separate October 2025 report counted more than **299,000 reports** and **94,344 blocked bank accounts** holding **Rp376.8 billion** — [Antara](https://en.antaranews.com/news/386853/indonesias-ojk-prevents-23-million-in-fraud-losses-in-one-year). The center is a centralized response model, not a model-level detection fix; it is a useful analogy for the Philippine AFASA/CICC architecture.

**Data needed and available.** Transaction-level intervention logs: who received a warning, delay, step-up, hold, or block; whether they completed the payment; whether the payment was fraudulent; when the fraud was reported; and the counterfactual. **No Philippine dataset is public.** Public comparable-market data are aggregate: PSR firm-level APP scam rates and reimbursement rates, UK Finance totals, Singapore police totals, Brazilian central-bank aggregates. There is no public transaction-level scam-intervention dataset that I could find. A 90-day project would have to simulate the intervention and calibrate to aggregate moments, or use a lab/survey experiment.

**Research contribution.** Causal evaluation of friction interventions under selective and delayed reporting: define the estimand (fraud prevented vs friction cost vs complaints), identify the biases (customers who are warned may change behavior; fraud may displace to another channel; reports are selective; interventions interfere across accounts), and design a randomized or quasi-experimental audit. This is high-novelty and policy-relevant. It is also harder than A because the outcome is a customer report, not a chargeback label.

**90-day feasibility.** **Low to medium.** A credible empirical project needs intervention logs that are not public. A simulation-only project is feasible, but it would be a design/methods paper, not an empirical evaluation of a Philippine intervention. The 90-day risk is that the project becomes an elaborate assumption stack.

**Failure modes / reasons to reject.**
- **No data:** the strongest problem is the least measurable with public data. A reviewer will ask "where is the intervention log?" and there is no good answer.
- **Interference and displacement:** scammers adapt; blocking one channel moves fraud to another. A naive evaluation will overstate or understate impact.
- **Selective reporting:** victims who are warned may not report; victims who are reimbursed may report more. The outcome is endogenous to the intervention.
- **Liability confound:** in the UK, reimbursement rules change reporting and bank incentives. In the Philippines, Circular 1215 changes hold behavior. Evaluation must model the liability regime, not just the model.
- **Survey-noise:** GASA's estimates vary by a factor of nearly four. Calibrating a simulation to them is fragile.

**Verdict.** B is the best **problem**, not the best **portfolio dataset**. Use it as the opening motivation and as the future extension if the project can partner with a bank or e-wallet. Do not make it the empirical core of a 90-day public-data project.

---

### C. Alert triage and review-capacity allocation

**Documented Philippine problem.** The evidence is operational rather than loss-based, but it is concrete:

- GCash's **Fraud Analyst Manager** role explicitly includes **"fraud alert handling and investigation"**, **"escalations and SLAs"**, and managing the transaction-fraud team shift — [GCash/Mynt Workday posting](https://globe.wd3.myworkdayjobs.com/en-US/Mynt/job/Fraud-Analyst_R0000016926); [LinkedIn](https://ph.linkedin.com/jobs/view/fraud-analyst-manager-at-gcash-4414714157).
- JobStreet listed **862 fraud analyst jobs in the Philippines** in November 2026 — [JobStreet](https://ph.jobstreet.com/fraud-analyst-jobs/in-Philippines). This is a rough demand signal, not a measure of review capacity.
- GCash reported **blocking four million accounts in 2023**, and **over 900,000 in Q1 2023** — [Inquirer](https://business.inquirer.net/419530/gcash-deactivates-4-million-suspicious-accounts); [GMA News](https://www.gmanetwork.com/news/money/companies/830493/gcash-blocks-900-000-fraudulent-accounts-in-first-quarter/story/). At that volume, even a small false-positive rate produces a large review and appeal burden.
- Global benchmarks: **90–95% of fraud/AML alerts are false positives** — [Flagright](https://flagright.com/post/how-ai-forensics-fixes-alert-overload-for-aml-compliance-analysts); [Retail Banker International](https://www.retailbankerinternational.com/comment/hidden-cost-of-aml-how-false-positives-hurt-banks-fintechs-customers/). Practitioner estimates put investigation time at **about 70 minutes per alert** and cost at **USD 70–93 per alert** — [Fraud Signals](https://fraudsignals.news/2026/09/17/false-positive-costs). A mid-market bank may generate **500–2,000 alerts per day** — [FluxForce, vendor blog](https://fluxforce.ai/blog/fraud-alert-fatigue). These are vendor/industry numbers, not Philippine data.

**Who feels the pain.** Fraud operations managers (SLAs, queue backlog, analyst burnout), analysts (repetitive triage), data science (model precision at the operating point), customers (delays, blocked accounts, appeals), and compliance (audit trails for decisions).

**Existing solutions and what is missing.** Rules-based queues, score thresholds, priority queues, case management, and learning-to-defer (L2D) models exist. What is missing is a **capacity-aware triage policy that accounts for selective labels and delayed outcomes**: the cases analysts review are not a random sample; the labels from those reviews are biased by what analysts choose to escalate; and the outcome of an unreviewed case may never be known. FiFAR is a public synthetic dataset built for exactly this: **30,000 alerts, 50 synthetic fraud analysts with varied bias and feature dependence, and explicit human-capacity constraints** — [FiFAR paper](https://arxiv.org/abs/2312.13218); [Feedzai OpenL2D](https://github.com/feedzai/openl2d/tree/main). FiFAR is derived from BAF, so it inherits the account-opening context.

**Data needed and available.** Alert-level scores, features, analyst decisions, analyst identity/capacity, outcomes, and timestamps. FiFAR provides a public synthetic version; BAF provides the underlying applications. No Philippine alert data is public. A project can simulate a queue on BAF/FiFAR and calibrate capacity to published benchmarks (1–10% review rates, 70 minutes/case).

**Research contribution.** Capacity-constrained L2D is established, but the combination of **capacity + delayed labels + selective labels + audit-arm evaluation** is not. The contribution would be a benchmark and diagnostic: when does capacity-aware triage help, when does label delay erase the gain, and what logging/audit design makes the policy evaluable? This is a solid ML/decision-science contribution, though less novel than B+A.

**90-day feasibility.** **High.** FiFAR and BAF are public, the current V2 already studies review capacity (1%, 2%, 5%, 10%), and the V3 simulation machinery is reusable. A one-person project can produce a benchmark, estimator comparison, and paper in 90 days.

**Failure modes / reasons to reject as a standalone flagship.**
- **Ops framing:** a reviewer may see it as queue optimization, not research.
- **Crowded L2D literature:** FiFAR already benchmarks capacity-aware L2D; a generic extension may be incremental.
- **Synthetic analysts:** FiFAR's analysts are synthetic; the paper argues they resemble real analysts, but a reviewer can discount the human-behavior claims.
- **No Philippine specificity:** the local hook is job posts and global benchmarks, not Philippine loss data.

**Verdict.** Best **secondary** component. It gives A+F an operational layer and a public dataset.

---

### D. Money-mule / network detection

**Documented Philippine problem.** Strong and legally salient:

- AFASA criminalizes **money muling** — using, borrowing, or allowing the use of a financial account to receive/transfer proceeds of crimes or social engineering — [RA 12010](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html).
- The AMLC reported **821,279 money-mule-related suspicious transaction reports valued at PHP 510.17 billion between Q1 2016 and Q1 2022** — [Newsbytes, citing AMLC](https://newsbytes.ph/2025/01/08/blog-scams-and-money-mules-fighting-financial-fraud-through-afasa/). The date range is old, but the scale is large.
- BSP Circular 1213 explicitly lists **behavioral anomalies, including "many transfers to few recipients"**, as an FMS requirement — [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf).
- A vendor report claims a major Philippine bank **froze over 200 accounts** suspected of mule activity, causing customer complaints and a temporary satisfaction dip — [Tookitaki, vendor blog](https://www.tookitaki.com/blog/unmasking-the-money-mule-crisis-in-the-philippines-time-for-action). Treat the specific number as a vendor claim.
- Sumsub reports that **1 in 4 end users in APAC** were targeted for money-mule activity, and APAC synthetic personal data rose **142% year over year** — [Fintech News PH, citing Sumsub](https://fintechnews.ph/70048/security/sumsub-identity-fraud-report/). This is APAC-wide, not PH-specific.
- BSP has warned account holders against letting others use their accounts — [BusinessMirror](https://businessmirror.com.ph/2026/06/22/bsp-warns-account-holders-vs-money-muling-schemes/).

**Who feels the pain.** Fraud/AML operations (mule alerts, account freezes), compliance (STR filing, AFASA), law enforcement (traceability), customers (frozen accounts, scams), and banks (reputation, liability).

**Existing solutions and what is missing.** Rule-based velocity/network rules, graph analytics, device intelligence, and manual investigation exist. UnionBank has publicly discussed AI + graph analytics for fraud detection — [Bankero](https://bankero.com.ph/human-scams-now-top-cyber-threat-to-philippine-banks-bsp-warns/main-news) (secondary). What is missing is **account-level, temporally valid mule detection that can be evaluated without leaking post-flag information**, and a way to distinguish a mule from a legitimate high-velocity account. The 2026 literature is already moving fast: one paper reports a production pipeline with **89% yield vs 61% for rules**, and another reports **nine in ten held-out mules at 83% precision and a 0.5% false-alarm rate** on a 400-million-transaction RBIH dataset — [Zhang et al., arXiv 2607.17586](https://arxiv.org/abs/2607.17586); [Ahmad & Deodhar, arXiv 2610.21314](https://arxiv.org/abs/2610.21314). These are strong, recent, and directly competitive.

**Data needed and available.** A transaction graph with account nodes, edges, timestamps, and confirmed mule labels. Public options: Elliptic (Bitcoin AML), AMLSim (synthetic bank transactions), IBM AML (synthetic), PaySim (mobile money). None is Philippine, and the public graph datasets are either crypto or synthetic. The RBIH dataset in the 2026 paper is not obviously public. A 90-day project would either simulate a mule network or use a public graph dataset with weak local relevance.

**Research contribution.** Graph ML for mule detection is crowded and increasingly production-grade. A Philippine-specific contribution would need either local graph data or a genuinely new identification insight (e.g., mule recruitment networks, cross-institution sharing under Circular 1214). Without that, the project is a reimplementation.

**90-day feasibility.** **Low to medium.** Data access is the binding constraint; the modeling is well-trodden.

**Failure modes / reasons to reject as flagship.**
- **Crowded space:** 2026 papers already report production deployments and strong numbers.
- **Data mismatch:** crypto/synthetic graphs are not Philippine bank accounts.
- **Label scarcity:** confirmed mule labels are rare and delayed; evaluation is hard.
- **Privacy/legal:** cross-institution graph sharing is sensitive; Circular 1214 permits BSP inquiry, not a public research dataset.
- **False-positive harm:** freezing a legitimate account is a serious customer harm; the project would need a cost-sensitive evaluation, which pushes it back toward A/C.

**Verdict.** Reject as flagship. Keep as a future extension if a graph dataset or bank partner appears.

---

### E. Model-risk validation and independent review for fraud systems

**Documented Philippine problem — with a correction.** The premise in the assignment needs fixing:

- **BSP Circular 1213 (2025) is not a model-risk-management circular.** It amends IT risk management regulations to implement Section 6 of AFASA and mandates a **Fraud Management System**. It does require **independent review and audits** of the FMS, but that is FMS governance, not model validation — [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf).
- **BSP's Model Risk Management guidelines were issued as a draft in June 2025** and, as far as I can find, have not been finalized — [BSP draft](https://bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf); [BusinessWorld](https://bworldonline.com/banking-finance/2025/06/25/681158/bsp-plans-guidelines-to-manage-risks-from-firms-use-of-models); [Philstar](https://philstar.com/business/2025/06/29/2454034/bsp-set-rules-managing-risks). The draft covers model inventory, validation, documentation, and lifecycle governance.
- There is real hiring demand: BPI's **Risk Models Validation Officer** provides "independent review of the use of existing as well as proposed risk models" — [LinkedIn/BPI](https://ph.linkedin.com/jobs/view/risk-models-validation-officer-at-bank-of-the-philippine-islands-bpi-4463262001); Tonik has a **Model Risk Officer** role — [Foundit](https://www.foundit.com.ph/job/model-risk-officer-tonik-philippines-69599318). This is evidence of a job market, not of a research gap.
- I found **no public evidence of a BSP enforcement action against a fraud model**, and no public Philippine model-validation findings. The problem is a compliance obligation in progress, not a documented failure.

**Who feels the pain.** Model risk/validation teams, internal audit, compliance, and data science teams who must document and defend models. Customers feel it only through model failures.

**Existing solutions and what is missing.** SR 11-7-style model risk management (conceptual soundness, ongoing monitoring, outcomes analysis, benchmarking) and vendor validation tooling exist. What is missing is a **validation protocol tailored to fraud models trained on selective, delayed labels**. That is a genuine gap, but it is a governance/methodology gap, not an ML research gap.

**Data needed and available.** Public fraud notebooks and datasets (BAF, IEEE-CIS, PaySim) can be audited. No Philippine bank model documentation is public. A project can produce a validation checklist and audit 2–3 public notebooks.

**Research contribution.** Low as ML research. The contribution would be a protocol/checklist, closer to consulting than to a research-scientist portfolio. It could be a strong **applied governance artifact** and a good interview talking point, but not a flagship.

**90-day feasibility.** High. It is mostly writing and auditing, not new modeling.

**Failure modes / reasons to reject as primary.**
- **Miscited regulation:** claiming Circular 1213 is an MRM rule is factually wrong and a reviewer who knows BSP will catch it.
- **Draft status:** the MRM guidelines are not final; the project would be validating against a moving target.
- **Not ML research:** a checklist is useful, but it does not demonstrate research taste or modeling depth.
- **No Philippine data:** the audit would be of public notebooks, not Philippine systems.

**Verdict.** Reject as primary. Use as a **governance hook** in A+F, with the correct citation: BSP Circular 1170 (eKYC), AFASA, Circular 1213 (FMS), and the draft MRM guidelines. Do not claim 1213 is the MRM rule.

---

### F. Identity / KYC and account-opening fraud

**Documented Philippine problem.** Strong, though the best PH-specific numbers are indirect:

- The BAF dataset is **bank account-opening fraud**: fraudsters either **impersonate someone via identity theft** or **create a fictional individual** to open an account, then max out credit or use the account to receive illicit payments — [BAF paper](https://arxiv.org/html/2211.13358v2). This is not a transaction dataset.
- BSP reports that **identity theft, account takeover, and social engineering** together are 76% of reported cyber-fraud losses — [BusinessWorld](https://bworldonline.com/banking-finance/2026/02/05/728538/social-engineering-is-top-cyberthreat-for-phl-banks/). Identity theft is the account-opening component.
- The AMLC's **821,279 mule-related STRs / PHP 510.17 billion** (2016–Q1 2022) show the scale of accounts used to move illicit funds — [Newsbytes](https://newsbytes.ph/2025/01/08/blog-scams-and-money-mules-fighting-financial-fraud-through-afasa/).
- GCash blocked **four million accounts in 2023** and **900,000 in Q1 2023** — [Inquirer](https://business.inquirer.net/419530/gcash-deactivates-4-million-suspicious-accounts); [GMA News](https://www.gmanetwork.com/news/money/companies/830493/gcash-blocks-900-000-fraudulent-accounts-in-first-quarter/story/). These are not all account-opening fraud, but they show the volume of suspicious accounts.
- Kaspersky reported Filipinos selling e-wallet accounts for as little as **PHP 150** — [Inquirer](https://newsinfo.inquirer.net/1772088/selling-sim-e-wallet-accounts-makes-you-prey-to-scammers). This is a market for verified accounts, which is an onboarding/KYC failure mode.
- Sumsub reports **APAC synthetic personal data up 142% year over year** and **1 in 4 APAC users targeted for mule activity** — [Fintech News PH](https://fintechnews.ph/70048/security/sumsub-identity-fraud-report/). APAC-wide, not PH-only, but directly relevant.
- BSP Circular 1170 (2023) governs eKYC and recognizes **PhilSys** as an acceptable digital identity system — [BSP Circular 1170](https://www.bsp.gov.ph/Regulations/Issuances/2023/1170.pdf); [BSP summary](https://www.bsp.gov.ph/Regulations/Published%20Issuances/Images/Circular_1170.pdf).
- Maya has a **Senior Data Scientist (Onboarding)** role, alongside its anti-fraud role — [LinkedIn](https://ph.linkedin.com/jobs/view/4387337419/); [Maya anti-fraud role](https://ph.linkedin.com/jobs/view/senior-data-scientist-anti-fraud-at-maya-4457415471). This is evidence that onboarding fraud is a dedicated data-science function.

**Who feels the pain.** KYC/onboarding teams, fraud operations (fake accounts, mule accounts), compliance (eKYC, AMLA, AFASA), customers (identity theft, account takeover), and banks (credit losses, reputation).

**Existing solutions and what is missing.** Document verification, liveness/face match, PhilSys authentication, device intelligence, velocity checks, and manual review exist. What is missing is a **defensible way to evaluate whether a stricter onboarding policy reduces fraud without disproportionately rejecting legitimate applicants**, when rejected applicants' outcomes are unobserved and fraud labels arrive after account opening. That is exactly the selective-label problem, applied to a dataset that actually matches it.

**Data needed and available.** Account-application features at decision time, the approve/review/reject action, the fraud outcome, and the time to outcome. **BAF provides all of this except the action log and label timestamps**: one million applications, 30 features, eight months, ~1.1% fraud, with identity-theft and fictional-identity fraud modes — [BAF paper](https://arxiv.org/abs/2211.13358); [BAF GitHub](https://github.com/feedzai/bank-account-fraud). FiFAR provides a derived alert-review dataset with synthetic analysts and capacity constraints — [FiFAR](https://arxiv.org/abs/2312.13218). No Philippine account-opening dataset is public, but BAF is a direct task match, not a proxy. BAF's license is **CC BY-NC-SA 4.0** (non-commercial); this is acceptable for a portfolio but must be disclosed.

**Research contribution.** Selective-label policy evaluation for account-opening fraud: the incumbent onboarding policy determines which applicants are rejected (and thus unlabelled); approved applicants are labelled only if fraud is later detected; fraud may be detected late; and the cost of a false rejection is a legitimate customer lost. The contribution is to quantify the bias, compare estimators, and provide a logging/audit protocol. Pombal et al. (2022) already use account-opening fraud as a case study for selective labels in performative prediction — [arXiv 2206.13183](https://arxiv.org/abs/2206.13183) — but they do not provide a policy-evaluation toolkit or a delay-aware estimator comparison. That is the gap.

**90-day feasibility.** **High.** The current project already uses BAF, the pipeline is built, and the V3 pilot config exists. The reframe changes the narrative, the action labels, the cost model, and the feature audit; it does not require a new dataset or a new model family.

**Failure modes / reasons to reject.**
- **Synthetic data:** BAF is synthetic (generated from a real bank's anonymized data). The paper documents its fidelity, but a reviewer can still discount it.
- **No Philippine data:** the PH evidence is about identity theft/mule accounts, not about a specific bank's onboarding logs.
- **Label observation:** BAF's pre-screening was minimal, so the dataset may contain labels for most applications; the selective-label mechanism must be simulated, not observed.
- **Cost model:** the cost of rejecting a legitimate applicant is not in the dataset; it must be assumed and sensitivity-tested.
- **Less salient than scams:** a reviewer may ask why the project is not about the PHP 5.82 billion scam problem. The answer is that account opening is the entry point that enables mule accounts and scams, but that is an inference, not a direct loss estimate.

**Verdict.** Strong. Best used as **A+F**, not F alone.

---

### G. Customer friction / false-positive optimization

**Documented Philippine problem.** Real but poorly quantified:

- GCash blocked **four million accounts in 2023** — [Inquirer](https://business.inquirer.net/419530/gcash-deactivates-4-million-suspicious-accounts). Even a small false-positive rate implies a large number of legitimate customers affected.
- There are public complaints about GCash account holds, silent restrictions, and permanent closures — [Reddit r/DigitalbanksPh](https://reddit.com/r/DigitalbanksPh/comments/1oqqley/gcash_froze_my_account_due_to_a_swindling/); [Reddit r/GCashPH](https://reddit.com/r/GCashPH/comments/1sfeztm/gcash_account_holds_no_disclosure_silent). These are anecdotes, not evidence of a rate.
- A vendor blog claims a Philippine bank froze **200+ accounts** and saw complaints and a satisfaction dip — [Tookitaki](https://www.tookitaki.com/blog/unmasking-the-money-mule-crisis-in-the-philippines-time-for-action). Vendor claim.
- J.P. Morgan reports that in card-not-present fraud, **false positives are about 19% of the total cost of fraud, while actual fraud is about 7%** — [J.P. Morgan](https://www.jpmorgan.com/insights/payments/data-intelligence/cnp-fraud-prevention-combat-chargebacks). This is a strong cost-asymmetry data point, but not Philippine.
- BAF's paper notes that the operating point is chosen at **5% FPR** because "each false positive is a dissatisfied customer that may wish to change the banking company" — [BAF paper](https://arxiv.org/html/2211.13358v2). This is a useful anchor for the cost model.

**Who feels the pain.** Customers (blocked payments, account holds, appeals), customer service (complaints), product (abandonment), compliance (consumer protection), and fraud ops (false-positive workload).

**Existing solutions and what is missing.** Risk-based authentication, step-up challenges, allowlists, appeal flows, and customer communication exist. What is missing is a **measured trade-off between fraud loss and friction** that can be used to set thresholds and evaluate policies. Most teams have complaint counts, not a friction cost curve.

**Data needed and available.** Friction outcomes: abandoned transactions, complaints, appeal reversals, churn, time-to-resolution. No public Philippine dataset. BAF has no friction labels; FiFAR has analyst decisions but not customer friction. A project could simulate friction costs, but that is an assumption, not a measurement.

**Research contribution.** Low as a standalone. Cost-sensitive decisioning already incorporates false-positive costs; the novel part would be estimating those costs, which requires data that is not public.

**90-day feasibility.** **Low.** Without friction labels, the project is a sensitivity analysis.

**Failure modes / reasons to reject.**
- **No outcome data:** complaints are not a rate; Reddit is not a sample.
- **Definitional drift:** "friction" includes declines, holds, step-ups, delays, and appeals; each has a different cost.
- **Not a research framing:** it is a parameter inside A/C, not a separate problem.
- **Reputational risk:** a project that optimizes for fewer false positives may look like it is softening fraud controls.

**Verdict.** Reject as standalone. Fold into the cost matrix and the C review-capacity layer.

---

### Evidence quality summary

| Framing | Strongest evidence type | Weakest link | Overall evidence |
|---|---|---|---|
| A | BSP Circular 1213 calibration/audit language; academic selective-label theory; job posts | No direct PH evidence of bad launch decisions; BAF is not transaction data | Medium |
| B | BSP 76% loss share; BPI 39%/36%; CICC complaints; AFASA; Circulars 1213/1215; UK/SG/BR analogies | No PH intervention-level data; GASA estimates conflict | Very strong problem, weak data |
| C | GCash Fraud Analyst Manager/SLAs; 862 job listings; 4M accounts blocked; global FP benchmarks | No PH alert volumes or FP rate | Medium |
| D | AMLC 821k STRs/PHP 510B; AFASA; BSP behavioral rule; 2026 production papers | No PH graph data; crowded literature | Medium-strong problem, weak data |
| E | BSP MRM draft; BPI/Tonik model-risk jobs | Circular 1213 is FMS, not MRM; no final rule; no enforcement evidence | Weak |
| F | BAF account-opening task; identity theft/ATO/scam loss share; mule STRs; 4M blocked; synthetic-ID +142% APAC; Circular 1170 | No PH account-opening dataset; BAF synthetic | Strong |
| G | 4M blocked; complaints; JPM 19% cost; BAF 5% FPR | No PH false-positive rate; anecdotes | Weak-medium |

---

## 2. How do the framings compare on evidence, data, novelty, and 90-day feasibility?

### Takeaway

No framing wins on every criterion. **B** wins on documented problem severity but loses on public-data feasibility. **F** wins on data-problem fit. **C** wins on 90-day feasibility. **A** wins on methodological fit but loses on domain validity as currently framed. The best overall combination is **A+F+C**; the most ambitious but least feasible is **B+A**.

### Comparison table

Scores are 1–5. **Evidence strength** = quality and directness of documented Philippine problem evidence. **Data feasibility** = availability of public data that actually matches the decision, not just any fraud data. **Research novelty** = gap vs crowded literature. **90-day feasibility** = one person, public data, no proprietary access.

| Framing | Documented PH problem | Evidence strength | Data feasibility | Research novelty | 90-day feasibility | Verdict |
|---|---|---:|---:|---:|---:|---|
| **A. Selective/delayed-label policy evaluation (transaction framing)** | Regulatory requirement to calibrate/stress-test/audit FMS; academic theory; feedback-loop job responsibility. No direct PH evidence of bad launch decisions. | **3/5** | **2.5/5** — BAF is account-opening, not transaction; no propensities; simulation required | **4/5** — fraud-specific OPE gap, but 2026 theory is emerging | **4/5** — V3 design exists; pilot not yet run | Methods strong, domain fit weak. Do not keep the transaction framing. |
| **B. Scam/APP intervention evaluation** | 76% of reported cyber-fraud losses from social engineering/ATO/identity theft; BPI 39% of fraud txns / 36% of losses; CICC 18,633 complaints; AFASA; Circulars 1213/1215. | **5/5** | **1.5/5** — no PH intervention logs; only aggregate UK/SG/BR/ID data; simulation only | **4.5/5** — intervention evaluation is under-researched; UK PSR is building the field | **2.5/5** — simulation-only; hard to validate | Best-evidenced problem, worst data fit. Use as motivation/future work, not empirical core. |
| **C. Alert triage / review capacity** | GCash Fraud Analyst Manager handles alerts/SLAs; 862 fraud analyst jobs; 4M accounts blocked; global 90–95% FP benchmarks. | **3.5/5** | **4.5/5** — FiFAR (30K alerts, 50 analysts, capacity) + BAF | **3.5/5** — L2D crowded, but capacity + delay + selective labels is a gap | **5/5** — public data, reusable V2 capacity work | Best secondary. Add as the operational layer to A+F. |
| **D. Money-mule / network detection** | AMLC 821,279 mule STRs / PHP 510.17B (2016–Q1 2022); AFASA; BSP "many transfers to few recipients" rule; 1 in 4 APAC targeted. | **3.5/5** | **1.5/5** — no PH graph data; Elliptic/AMLSim synthetic or crypto | **2/5** — crowded; 2026 production papers already at 89% yield / 83% precision | **2/5** — data access and novelty both weak | Reject as flagship. Future extension only. |
| **E. Model-risk validation (Circular 1213 premise)** | BSP MRM draft (June 2025, not final); Circular 1213 requires independent FMS review; BPI/Tonik model-risk jobs. | **2/5** | **4/5** — public notebooks can be audited; no PH model docs | **1.5/5** — governance, not ML research | **4/5** — mostly writing/audit | Reject as primary. Governance hook only; correct the 1213 attribution. |
| **F. Identity/KYC / account-opening fraud** | BAF is literally account-opening fraud; identity theft/ATO/social engineering 76% of reported cyber-fraud losses; AMLC mule STRs; 4M GCash accounts blocked; synthetic-ID +142% APAC; Circular 1170 eKYC. | **4/5** | **5/5** — BAF is a direct task match; FiFAR derived from BAF | **3/5** — selective-label account-opening angle; Pombal 2022 adjacent | **5/5** — existing pipeline can be reframed | Strong. Best used as A+F, not alone. |
| **G. Customer friction / false-positive optimization** | 4M blocked accounts; complaints about holds; JPM 19% vs 7% cost; BAF 5% FPR anchor. No PH FP rate. | **2.5/5** | **1/5** — no friction labels; anecdotes only | **1.5/5** — parameter, not framing | **1.5/5** — would be a sensitivity analysis | Reject as standalone. Fold into cost matrix. |
| **A+F (recommended)** | Account-opening fraud with selective/delayed labels: identity theft, synthetic IDs, mule accounts, eKYC. | **4.5/5** | **5/5** — BAF + FiFAR | **4/5** — policy evaluation for account opening is a real gap | **5/5** — reuse V3; reframe domain | **Recommended primary.** |
| **B+A (ambitious alternative)** | Scam/APP intervention evaluation with selective/delayed labels. | **4.5/5** | **1.5/5** — no intervention logs | **4.5/5** — highest novelty | **2.5/5** — simulation-only | High-risk, high-reward; only if simulation-only is acceptable. |
| **C+A (fallback)** | Capacity-constrained triage under selective/delayed labels. | **3.5/5** | **4.5/5** — FiFAR/BAF | **3.5/5** | **5/5** | Best fallback if A+F pilot fails. |

### Scoring rationale

**Evidence strength.**
- B gets 5 because the problem is documented by BSP, BPI, CICC, AFASA, and comparable regulators. The main weakness is not the existence of the problem but the precision of the loss estimates.
- F gets 4 because the PH evidence is strong on identity theft/mule accounts but thin on account-opening-specific loss rates; BAF is a non-PH dataset.
- A gets 3 because the regulatory language is real but the causal claim ("teams make bad decisions because of selective labels") is not directly documented in PH.
- D gets 3.5 because the AMLC data are strong but old (2016–Q1 2022) and aggregate.
- E gets 2 because the premise is partly miscited and the MRM rule is not final.
- C gets 3.5 because job posts and global benchmarks are real but not PH loss data.
- G gets 2.5 because the pain is visible but unquantified.

**Data feasibility.**
- F/A+F get 5 because BAF is a direct account-opening task match, and FiFAR adds alerts/analysts.
- C gets 4.5 because FiFAR is purpose-built, though synthetic.
- A gets 2.5 because BAF is not transaction data and has no propensities.
- B gets 1.5 because no public intervention-level data exists.
- D gets 1.5 because no PH graph data exists.
- E gets 4 because public notebooks can be audited, but no PH model docs.
- G gets 1 because no friction labels.

**Research novelty.**
- B+A gets 4.5 because intervention evaluation under selective reporting is a genuine gap, and the UK PSR is only beginning to build the field.
- A gets 4 because fraud-specific OPE is sparse, but Dhama (2026) is already staking out the theory.
- A+F gets 4 because account-opening selective labels are less studied than transaction fraud, and Pombal (2022) is adjacent but not a toolkit.
- C gets 3.5 because L2D is crowded, but the capacity + delay + audit combination is not.
- D gets 2 because 2026 papers already report production deployments.
- E gets 1.5 because it is governance.
- G gets 1.5 because it is a cost parameter.

**90-day feasibility.**
- A+F and C+A get 5 because the data and pipeline exist.
- A gets 4 because the V3 pilot is designed but not run, and the domain mismatch adds work.
- E gets 4 because it is writing/audit.
- B+A gets 2.5 because the simulation is feasible but the validation is weak.
- D gets 2 because data access and novelty are both problematic.
- G gets 1.5 because there is nothing to measure.

### What the comparison implies

1. **A alone is not the best framing.** Its method is strong, but the current domain (transaction authorization on BAF) is not what the data measures. A reviewer who knows BAF will ask why a transaction policy is being evaluated on account-opening applications. That is a fatal question for a flagship.
2. **B alone is not feasible.** The problem is the best documented, but a 90-day public-data project cannot observe warn/delay/step-up/hold/block outcomes. A simulation would be a design paper, not an empirical evaluation.
3. **A+F is the best joint fit.** It keeps the methodological contribution, matches the data to the decision, and gives the project a documented Philippine entry point: fraudulent account opening enables mule accounts and scams.
4. **C is the best secondary.** It adds the operational layer (review capacity) that makes the policy problem realistic, and it uses FiFAR, a public dataset built for exactly this.
5. **E is not a research framing.** It is a compliance wrapper. Use it for the "why this matters to a bank" section, not the research question.
6. **D and G are not flagship material.** D is crowded and data-poor; G is a cost parameter.

### Sensitivity of the recommendation

- If the goal is **maximum local salience** and the user accepts a simulation-only study, **B+A** becomes the top choice. The evidence is stronger, and the research gap is larger. But the project will not have a real Philippine intervention dataset, and the empirical claims will be conditional on the simulation.
- If the goal is **maximum feasibility** and the user wants to finish in 90 days with a public dataset, **C+A** is the safest choice. It is less locally distinctive than A+F but easier to execute.
- If the user can get **a bank or e-wallet partner** to provide account-opening logs or intervention logs, the ranking changes: B+A or A+F with real data would be strongest. Without a partner, A+F+C is the best public-data compromise.

### Gaps in the comparison

- No public Philippine transaction-level or account-opening dataset was found. The data-feasibility scores are therefore about **task-matched public proxies**, not Philippine data.
- No public Philippine alert volumes, false-positive rates, review capacity, or cost per case were found. C's scores rely on global benchmarks and job posts.
- No public evidence of Philippine OPE practice, champion–challenger design, or failed model launches was found. A's evidence is regulatory and theoretical, not operational.
- The GASA estimates conflict by a factor of nearly four. B's problem scale is robust, but any calibration to GASA would be fragile.
- The BSP MRM draft's final status could not be confirmed. E's regulatory premise should be treated as pending, not settled.

---

## 3. Which framing should be primary, and why?

### Takeaway

**Primary framing: A+F — "Selective-label policy evaluation for account-opening fraud decisions."** Keep A's method, but move it to the decision the data actually measures (account opening). **Secondary component: C — capacity-constrained review/triage**, which adds the operational layer and a second public dataset (FiFAR). Use B as the harm narrative and the future extension. Do not use E as the primary framing; correct the Circular 1213 attribution.

### Recommendation memo

#### Decision

Adopt **A+F as the primary framing, with C as the secondary component**:

> **When a bank or e-wallet decides whether to approve, review, or reject a new account, the fraud outcome is observed only for applicants who were approved, and only after the account has been used. The incumbent onboarding policy therefore chooses its own labels. This project measures the resulting bias in policy evaluation, compares estimators that correct it, and provides a logging and audit protocol that a Philippine fintech can use under BSP's eKYC and AFASA requirements.**

The unit of decision is the **account application**, not the transaction. The actions are **approve / review / reject** (with a possible step-up/KYC verification action). The outcome is **account-opening fraud** (identity theft, synthetic identity, mule account), observed with delay and selection. The operational constraint is **review capacity** (C). The harm narrative is **scams and mule accounts** (B).

This is not a cosmetic rename. It changes (i) the unit from transaction to application, (ii) the action from approve/review/block to approve/review/reject, (iii) the outcome from chargeback to account-opening fraud, (iv) the data from a transaction proxy to BAF's native task, and (v) the cost model from transaction amount to credit-line/identity risk. The only thing retained is the evaluation method.

#### Why this is the strongest framing

**1. It matches the data to the decision.**
BAF is one million **online bank account-opening applications** with a ~1.1% fraud rate and eight months of applications, built around identity-theft and fictional-identity fraud modes — [BAF paper](https://arxiv.org/html/2211.13358v2). The current project's transaction framing uses `proposed_credit_limit` as an amount proxy and treats account-opening rows as transactions. That is a validity gap. Reframing to account opening removes it.

**2. It has a documented Philippine problem.**
Social engineering, account takeover, and identity theft together are **76% of reported cyber-fraud losses** — [BusinessWorld, citing BSP](https://bworldonline.com/banking-finance/2026/02/05/728538/social-engineering-is-top-cyberthreat-for-phl-banks/). The AMLC recorded **821,279 mule-related STRs worth PHP 510.17 billion** — [Newsbytes, citing AMLC](https://newsbytes.ph/2025/01/08/blog-scams-and-money-mules-fighting-financial-fraud-through-afasa/). GCash blocked **four million accounts in 2023** — [Inquirer](https://business.inquirer.net/419530/gcash-deactivates-4-million-suspicious-accounts). APAC synthetic identity data rose **142% year over year** — [Fintech News PH, citing Sumsub](https://fintechnews.ph/70048/security/sumsub-identity-fraud-report/). BSP Circular 1170 governs eKYC and PhilSys — [BSP](https://www.bsp.gov.ph/Regulations/Issuances/2023/1170.pdf). The entry point is documented; the evaluation method is missing.

**3. It keeps the methodological contribution.**
The project still asks: how biased is naive evaluation when the incumbent policy chooses which applications are reviewed/rejected, and labels arrive late? Which estimator recovers the policy value? How large an audit arm is needed? Those are the V3 questions, and they are legitimate research questions. The reframe does not throw away the V3 design; it makes the design's domain honest.

**4. It is feasible in 90 days.**
The data are public, the pipeline exists, and the V3 pilot config exists. The main work is reframing the cost model, the feature audit, and the paper narrative, plus running the pilot and building the estimator suite. This is a 10–12 week project for one person, not a data-access gamble.

**5. It has a clear governance hook.**
BSP Circular 1170 (eKYC), AFASA (account scamming and money muling), and Circular 1213 (FMS calibration, stress testing, independent review) give the project a "why a bank cares" section. The draft MRM guidelines add a forward-looking hook. But the project should not claim Circular 1213 is an MRM rule; it is an FMS rule. The correct framing is: **the regulator requires calibration and independent review of fraud systems; this project provides an evaluation method for the account-opening decision within that system.**

**What this means for V2.** V2's 22.29% fair-baseline result and its six falsification tests remain valid as a cost-sensitive policy study on BAF. But the public README should stop calling BAF transaction data. The honest correction is: "BAF is an account-opening fraud dataset; V2 is an account-opening cost-sensitive policy study; V3 generalizes the evaluation to selective and delayed labels." This is a wording correction, not a retraction of the result. Make the correction part of the V2 research note rather than leaving it for a reviewer to find.

#### Why not the alternatives

- **B+A (scam/APP intervention evaluation)** is the most important problem and the most novel paper. It fails the public-data test. There is no Philippine intervention log, and the comparable-market data are aggregate. A 90-day project would be a simulation with assumed effect sizes. That is a design paper, not an empirical evaluation. Keep B as the opening motivation and as the future extension if a bank/e-wallet partner provides warn/delay/step-up/hold data.
- **A alone** is methodologically strong but domain-mismatched. It uses account-opening data to study transaction authorization, and its Philippine evidence is indirect. A reviewer can dismiss it as "a methods exercise with a borrowed dataset." Reframing to F fixes the borrowed-dataset problem.
- **C+A** is the safest fallback. It is feasible and uses FiFAR, but it is less locally distinctive and more crowded than A+F. Use it if the A+F pilot shows the selective-label premise is weak.
- **E** is not ML research. It is a compliance checklist. The premise is also partly wrong: Circular 1213 is FMS, not MRM; the MRM guidelines are a draft. Use it as a hook, not the flagship.
- **A+E** is a tempting combination because both concern model governance, but E adds compliance language, not a research question, and it risks repeating the Circular 1213 error. Use E as the governance section of A+F; do not make it a co-primary.
- **D** is crowded and data-poor. The 2026 literature already reports production mule detection at 89% yield and 83% precision. A public-data project without Philippine graph data would be a reimplementation.
- **F alone** is strong but incomplete. The interesting research question is not "can we detect fraudulent applications?" — that is a standard classifier. It is "can we evaluate a new onboarding policy when the incumbent policy chooses its own labels?" That is A+F.
- **G** is a cost parameter, not a framing. It belongs inside the cost matrix and the review-capacity model.

#### Solution shape

**1. Problem formalization.**
Define the account-opening decision: action `a ∈ {approve, review, reject}`; outcome `Y` = account-opening fraud; cost `C(a, Y)` includes fraud loss, review cost, and legitimate-applicant rejection cost. Define the observation mechanism: the incumbent policy's action determines whether `Y` is observed; labels arrive with delay; some labels are censored at the evaluation cutoff. State the identification assumptions explicitly (positivity, no unmeasured confounding of observation, consistency, measurable delay).

**2. Simulation benchmark on BAF.**
Use BAF as ground truth. Simulate:
- a logging policy (incumbent score + capacity + cost matrix) that approves/reviews/rejects;
- action-dependent label observation (reviewed/rejected applications have different observation probabilities);
- delay (e.g., 1, 2, 3 months) and censoring at the cutoff;
- a small random audit arm (0.5%, 1%, 2%) that labels a random sample regardless of action;
- candidate policies (better model, different threshold, stricter review, looser review).

**3. Estimator comparison.**
Naive labeled-subset estimate, IPW, doubly robust, IPCW/delay-aware, and audit-only. Report bias, RMSE, 95% CI coverage, rank correlation, and the cost of rank flips. The headline is not "our estimator wins"; it is "here is when naive evaluation misleads, and here is the cheapest design that fixes it."

**4. Review-capacity layer (C).**
Add a capacity constraint: only `k%` of applications can be reviewed. Compare capacity-aware triage policies (score-ranked, cost-ranked, learning-to-defer) under the same selective/delayed labels. Use FiFAR's 50 synthetic analysts and 30K alerts to test whether analyst heterogeneity changes the conclusion — [FiFAR](https://arxiv.org/abs/2312.13218). This is where the project connects to GCash's fraud-alert/SLA operations.

**5. Tool and protocol.**
A `fraudlab`-style CLI/report that takes a logged decision table (decision, score, label, decision time, label time, propensity/audit flag, amount) and returns a policy-value estimate with uncertainty, overlap diagnostics, and a warning when positivity fails. A one-page logging protocol: what to record so the evaluation is possible. A decision memo for a risk committee/auditor.

**6. Paper.**
Working title: *When the onboarding policy chooses its own labels: selective-label bias in account-opening fraud evaluation.* Sections: problem, data-generating process, estimators, simulation results, capacity extension, logging protocol, limitations. Include a claim ledger with measured / pre-registered / post-hoc / non-finding / limitation labels.

#### 90-day plan

| Period | Work | Output |
|---|---|---|
| **Days 1–14** | Reframe V3 from transactions to account opening; audit BAF features and labels; define actions and costs; pre-register hypotheses; write the PH evidence brief | Reframed proposal + pre-registration |
| **Days 15–30** | Run the V3 pilot on BAF: logging policy, action-dependent observation, 1-month delay, 1% audit; naive vs IPW vs DR; bias and rank flips | Pilot report + go/no-go |
| **Days 31–45** | Add delay/IPCW and review capacity; FiFAR analyst layer; estimator comparison | Estimator/capacity report |
| **Days 46–60** | Build `fraudlab` CLI/report; tests; logging schema; overlap diagnostics; two external readers | Tool v0.1 |
| **Days 61–75** | Replication on a second public dataset (IEEE-CIS or PaySim) if time; or a FiFAR-only capacity study; sensitivity analysis | Replication or capacity note |
| **Days 76–90** | Paper, claim ledger, decision memo, release, interview walkthrough | Paper v1 + public repo |

#### Kill criteria

| Trigger | Action |
|---|---|
| **Day 14:** the account-opening reframing cannot be defended (e.g., BAF labels are not selective enough, or the cost model is arbitrary) | Pivot to C+A with FiFAR; keep the estimator work |
| **Day 30:** naive relative bias ≤5% and no policy-rank inversion in the pilot | The A premise is weak; pivot to a descriptive decision-value benchmark or C+A |
| **Day 45:** no corrected estimator achieves ≤5% relative bias and ≥80% CI coverage even with a 2% audit | Narrow to a diagnostic/checklist paper; do not force a method |
| **Day 60:** two external readers cannot use the CLI/report | Drop the tool; keep the paper and protocol |
| **Day 75:** replication is not feasible | State it as a limitation; do not add scope |
| **Any time:** the project is asked to claim PH production data, GCash data, or a causal deployment effect | Stop; rewrite the claim |
| **Any time:** the only way to get data is to scrape or use PII | Stop; the project is public-data only |

#### What is measured vs assumed

| Claim | Status | Evidence |
|---|---|---|
| BAF is account-opening fraud, not transaction authorization | **Verified** | [BAF paper](https://arxiv.org/html/2211.13358v2) |
| BAF has selective labels because pre-screened/rejected applicants are left out | **Verified as a property of the setting; the project simulates policy-driven selection on top of it** | [BAF paper](https://arxiv.org/html/2211.13358v2) |
| PH identity theft/social engineering/ATO are 76% of reported cyber-fraud losses | **Verified (BSP H1 2025, secondary reporting)** | [BusinessWorld](https://bworldonline.com/banking-finance/2026/02/05/728538/social-engineering-is-top-cyberthreat-for-phl-banks/) |
| PH mule STRs are 821,279 / PHP 510.17B | **Verified (AMLC, 2016–Q1 2022; secondary reporting)** | [Newsbytes](https://newsbytes.ph/2025/01/08/blog-scams-and-money-mules-fighting-financial-fraud-through-afasa/) |
| GCash blocked 4M accounts in 2023 | **Verified (company statement, secondary reporting)** | [Inquirer](https://business.inquirer.net/419530/gcash-deactivates-4-million-suspicious-accounts) |
| A 1% audit arm is enough to correct the bias | **To be measured** | V3 pilot |
| The naive estimate is materially biased in a realistic PH-like regime | **To be measured** | V3 pilot |
| The corrected estimator generalizes to PH production | **Not claimed** | Simulation + public data only |
| Circular 1213 is an MRM rule | **False** | [BSP Circular 1213](https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf) |
| The MRM guidelines are final | **Not verified; draft as of June 2025** | [BSP draft](https://bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf) |
| GASA's PHP 460B is a precise loss estimate | **No; survey-based and conflicting with other GASA figures** | [GASA](https://gasa.org/knowledge-base/reports/state-of-scams-in-the-philippines-report-2024); [GASA later figure](https://gasa.org/knowledge-base/blog/building-a-more-trusted-digital-philippines-new-report-underscores-the-need-for-collective-action-as-scam-exposure-continues-to-rise) |

#### What would change the recommendation

1. **A bank/e-wallet partner provides intervention-level scam data.** Then B+A becomes the best framing: warn/delay/step-up/hold/block outcomes with a real counterfactual. Re-rank immediately.
2. **A bank/e-wallet partner provides account-opening logs with actions and label timestamps.** Then A+F becomes an empirical study, not a simulation. This is the ideal outcome.
3. **The A+F pilot shows negligible bias or no rank flips.** Then A's premise is weak; pivot to C+A or to a descriptive decision-value benchmark.
4. **The reviewer/audience values local salience over empirical rigor.** Then B+A or B alone, framed as a design study, may be more compelling — but the data limitation must be stated in the first paragraph.
5. **The MRM guidelines are finalized with fraud-model-specific requirements.** Then E becomes more relevant as a compliance hook, but still not as the ML research core.

#### One-sentence positioning

> "I study whether a bank can trust its own fraud-policy evaluation when the onboarding policy chooses which applicants get labelled, labels arrive late, and review capacity is finite — with a public benchmark on account-opening fraud and a logging protocol a Philippine fintech can actually use."

---

### Source quality notes

**Primary / high confidence**
- BSP Circular 1213, 1215, 1170; RA 12010; BSP e-payments reports; BAF paper; FiFAR paper; academic papers on selective labels and OPE.
- BSP loss/complaint figures are primary data reported through credible news outlets; I could not fetch the BSP source pages directly (403/PDF fetch limits), so the citations are to the reporting.

**Secondary / medium confidence**
- BPI's 39%/36% figures (company newsroom + Newsbytes).
- CICC's 18,633 complaints and PHP 418.187M reported losses (GMA/ABS-CBN citing CICC).
- AMLC's 821,279 STRs / PHP 510.17B (Newsbytes citing AMLC; date range 2016–Q1 2022).
- GCash's 4M blocked accounts (Inquirer/GMA citing GCash).

**Vendor / low confidence**
- Clari5, Tookitaki, Sumsub, JPM, Flagright, FluxForce, Fraud Signals. Use for context and benchmarks, not as proof of a Philippine rate.
- GASA's survey estimates. Use as evidence of scale/victimization, not as a precise calibration target.

**Corrections to the existing project notes**
- The existing `notes.md` says "BSP Circular No. 1213 (10 June 2025) ... amends IT risk management regulations to implement Section 6 of AFASA" — correct. But the framing option E in the assignment calls it "model-risk validation ... (BSP Circular 1213)" — incorrect. The MRM guidelines are a separate June 2025 draft.
- The existing `STRATEGIC_TODO.md` says BAF is CC BY 4.0; the data card says CC BY-NC-SA 4.0. Use the data card / BAF repository as the source of truth.
- The existing notes treat BAF as transaction data in the problem framing. The BAF paper is explicit that it is account-opening data. This is the most important correction in this memo.
