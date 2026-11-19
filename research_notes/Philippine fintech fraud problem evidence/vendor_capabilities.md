# Vendor, tool, and open-source capabilities for fraud policy evaluation

**Scope:** What existing fraud platforms and libraries actually support for offline backtesting, champion-challenger/shadow, randomized audit arms, monitoring/calibration, alert triage, and audit reporting — and what remains missing for policy evaluation under selective and delayed labels.

**Method and evidence rules.** All URLs accessed **19 November 2026** unless a publication date is shown. I distinguish four evidence tiers:

| Tier | Meaning |
|---|---|
| **D** | Documented: product documentation, release notes, API/docs pages, or a technical post that describes mechanics (not just benefits). |
| **M** | Marketing: a product page or press release claims the capability, but no public documentation shows how it works or whether it is statistically valid. |
| **A** | Analyst/secondary: a third-party report or a vendor-hosted analyst PDF asserts the capability; not independently verified. |
| **—** | No public evidence found. This is **not** proof the capability is absent; vendor docs are often gated. |

**Important caveat.** Most enterprise fraud vendors (Feedzai, Featurespace, NICE, FICO, ACI) keep administrator and modeling documentation behind customer logins. Public evidence therefore skews toward marketing for exactly the vendors with the largest installed bases. IBM Safer Payments is the exception: its administration manual and release notes are public, which lets us verify mechanics. Absence of public documentation is recorded as a gap, not as a product defect.

**Headline for the report writer**

1. **Replay backtesting is commoditized; causal policy evaluation is not.** Sardine, Unit21, Alloy, IBM and (claimed) Feedzai/SAS can replay historical events through a candidate rule. None publicly documents propensity weighting, label-delay correction, or selection correction.
2. **No vendor publicly productizes randomized audit arms.** The only detailed public implementation is Stripe's bespoke system (randomly allow a fraction of would-be-blocked transactions, log propensity, weight by 1/propensity). Sardine discusses 1% control groups as an advanced practice requiring scale and loss budget.
3. **The gap is the measurement layer, not the decision engine.** Existing tools answer "what would this rule have done to logged events?" They do not answer "what is the value of a policy that would have changed which events were logged, reviewed, and labeled?" That requires a logging schema, delay/selection-aware estimators, overlap diagnostics, an audit-arm designer, and capacity-aware triage.

---

## 1. Capability matrix

Legend: **●** documented · **◐** partial/adjacent · **○** marketing only · **—** no public evidence.

| Vendor | Backtesting / policy simulation | Champion–challenger / shadow | Randomized control or audit arm | Monitoring & calibration | Alert triage / review capacity | Explainability & audit reporting | Primary evidence |
|---|---|---|---|---|---|---|---|
| **Feedzai** | ○ "challenger testing and backtesting to validate changes in real time" | ○ challenger testing claimed; no public mechanics | — | ○ "model governance"; no calibration/drift docs public | ○ agentic AI "resolve more cases with less manual review"; case workflow | ○ "built-in explainability, audit trails, and model governance" | [RiskOps product page](https://www.feedzai.com/riskops/) (accessed 19 Nov 2026) — **M** |
| **Featurespace (Visa)** | — no public docs found | ◐ analyst report attributes champion/challenger and model deployment/monitoring to ARIC Risk Hub | — | ◐ same analyst report; no public calibration docs | ◐ case/investigation tooling described at product level | — | [SPARK Matrix: Enterprise Fraud Management 2021](https://www.aciworldwide.com/wp-content/uploads/2021/09/SPARK-Matrix-Enterprise-Fraud-Management-Report-2021.pdf?gated) (gated) — **A** |
| **NICE Actimize** | — no public docs found | — | — | ○ "self-learning" / AI-led detection claimed | ◐ case management and investigation are core products | ○ model governance/audit claims in AML marketing | [niceactimize.com](https://www.niceactimize.com/) (accessed 19 Nov 2026) — **M/—** |
| **SAS Fraud Management** | ◐ "fraud strategy testing & optimization" | ○ "champion-challenger testing, A/B testing and impact analysis" listed as a product capability; no public mechanics | — | ◐ strategy impact analysis; no public calibration diagnostics | ◐ case management/investigation (not verified on reviewed page) | ○ model governance and audit-trail claims (secondary summary) | [SAS Fraud Decisioning](https://www.sas.com/en_us/software/fraud-decisioning.html) (accessed 19 Nov 2026) — **M** (feature wording is specific) |
| **FICO (Falcon)** | — no fraud-specific public backtesting docs | ◐ FICO publishes champion/challenger method for decision management generally; Falcon uses "adaptive analytics" that learn from case dispositions | — | ◐ adaptive/self-calibrating model claimed; no public calibration report | — not verified in reviewed pages | — | [FICO champion/challenger explainer](https://www.fico.com/blogs/benefits-championchallenger-testing-decision-management); [Falcon Intelligence Network](https://www.fico.com/en/fico-falcon-intelligence-network) — **M** |
| **IBM Safer Payments** | ● model **Simulation** runs on selected production/historical transactions; challenger revisions are simulated before golive | ● champion and challenger revisions, promotion during golive | — | ◐ KPI dashboards, fraud-marking reports, audit reports; no public calibration curves | ● case search, working queue, investigation, case actions | ● audit reports, revision comparison, change journal | [IBM Safer Payments 6.8.0 change log](https://www.ibm.com/docs/en/safer-payments/6.8.0?topic=notes-change-log) — **D** |
| **ACI Worldwide** | ◐ analyst report attributes champion/challenger functionality | ◐ same | — | ◐ "deploy and monitor models" per analyst report | ◐ case management assumed, not verified | — | [SPARK Matrix 2021](https://www.aciworldwide.com/wp-content/uploads/2021/09/SPARK-Matrix-Enterprise-Fraud-Management-Report-2021.pdf?gated); [ACI fraud management](https://www.aciworldwide.com/solutions/fraud-management) — **A** |
| **Sardine** | ● backtest rules on historical data before saving as Live or Shadow | ● shadow mode on live traffic; A/B test strategies | — (discusses 1% control groups as a *practice*, not a product feature) | ◐ shadow-hit monitoring and safety thresholds; no calibration diagnostics | ◐ case management/alert history | ◐ rule-level explainability; audit history | [Rules engine](https://www.sardine.ai/rules-engine); [Sept 2023 release notes](https://www.sardine.ai/blog/sardine-risk-platform-updates-september-2023); [safe rule release guide](https://www.sardine.ai/blog/fraud-rules) — **D** |
| **Unit21** | ● "Validating Models" perform historical backtesting of rule configurations | ● "Shadow Models" produce hypothetical flags | — | ◐ shadow-model validation; no calibration docs | ● case management, alert review, L2 queue | ◐ audit trail/case records | [Unit21 AML detection model guide](https://www.unit21.ai/blog/aml-101-how-to-use-our-advanced-fraud-detection-model) (15 Nov 2024) — **D** |
| **Hawk AI** | — no public docs found | — | — | ○ explainable AI claimed | ◐ alert/case workflow at product level | ○ explainability claimed | [hawk.ai](https://hawk.ai/) — **M/—** |
| **DataVisor** | — no public docs found | — | — | ○ real-time decisioning; no monitoring/calibration docs | ◐ case management | ○ explainable decision flow claimed | [Real-time decisioning](https://www.datavisor.com/platform/real-time-decisioning) — **M/—** |
| **BioCatch** | — | — | — | ◐ continuous model improvement from labeled data; no calibration docs | — (behavioral signal, not triage) | ○ | [Data-labeling datasheet](https://www.biocatch.com/data-sheet-data-labeling-labeled-data-for-model-training-and-improvement) — **M** |
| **Alloy** | ● **Backtesting Suite** (GA June 2026): replay historical events through a draft workflow, compare against a control version, cached third-party responses, results excluded from live queues/analytics/billing | ● A/B testing of policy versions; versioning and rollback | — | ◐ model/version comparison; no calibration diagnostics | ◐ **Workforce Analytics** (queue depth, throughput, agent performance); not optimization | ● per-evaluation rule explainability; reviewable backtest record for model risk/change governance | [June 2026 release](https://www.alloy.com/blog/june-2026-product-release-backtesting-workforce-analytics) (8 Jul 2026); [Testing Suite](https://www.alloy.com/blog/introducing-alloy-testing-suite) — **D** |
| **Socure** | — | — | — | ○ "responsible AI" / model performance claims; no calibration docs | — | ○ | [Responsible AI](https://www.socure.com/responsible-ai-at-socure) — **M/—** |
| **Sift** | — no public docs found | — | — | — | ◐ case/workflow tooling | — | [sift.com](https://sift.com/) — **—** |
| **Forter** | — | ◐ **Listening Mode** during onboarding: decisions returned but merchant keeps its existing policy | — | — | — | — | [Forter test cases / Listening Mode](https://docs.forter.com/test-cases) — **D** (shadow only) |
| **Riskified** | ○ platform page says "simulate, test, and deploy rules and workflows"; engineering blog argues historical replay cannot recreate the production decision system | ◐ A/B testing with power analysis described by engineering | — | — | — | — | [Riskified platform](https://www.riskified.com/platform-riskified/); [A/B testing & power analysis](https://medium.com/riskified-technology/uncovering-the-importance-of-a-b-testing-and-power-analysis-in-fraud-detection-a7e1454f68a7) — **M** |
| **Ravelin** | ◐ rule **Test Mode**: assess a rule's impact without enabling it live | ◐ test mode is parallel evaluation, not traffic-split champion-challenger | — | — | ◐ case management | — | [AI fraud rules](https://www.ravelin.com/blog/ai-fraud-prevention-rules); [why rules still matter](https://www.ravelin.com/blog/why-rules-are-still-relevant-to-fraud-detection) — **M/D** |

### What the matrix actually shows

1. **Backtesting is now table stakes at the mid-market, and it means "replay."** Sardine, Unit21, Alloy, IBM, and (claimed) Feedzai/SAS all replay historical events through a candidate rule or workflow. None of the public descriptions mention propensity weighting, censoring, or label-arrival models. Alloy's release note is unusually precise and still describes only *outcome distributions side by side* for a control version vs a draft version ([Alloy, 8 Jul 2026](https://www.alloy.com/blog/june-2026-product-release-backtesting-workforce-analytics)).
2. **Champion–challenger is live traffic splitting, not causal estimation.** IBM's implementation is the most thoroughly documented: champion and challenger model *revisions*, simulation before golive, promotion during golive ([IBM Docs 6.8.0](https://www.ibm.com/docs/en/safer-payments/6.8.0?topic=notes-change-log)). But nothing public shows randomization probabilities being logged or used in estimation.
3. **Randomized audit arms are essentially absent as a product feature.** Not one vendor in this set publicly documents a facility to randomly approve/escalate a sample of would-be-blocked events *for measurement*, with a loss budget and propensity logging. Sardine's own fraud-strategy podcast describes 1% control groups as an advanced practice that requires scale and budget ([Sardine, 6 Jun 2026](https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection)) — but the product page does not claim to automate it.
4. **"Monitoring" mostly means dashboards and model refresh, not calibration under delay.** No vendor publicly documents reliability curves, PSI thresholds tied to retraining, label-maturity windows, or calibration corrections for late labels. IBM documents fraud-marking reports and KPIs; Alloy documents queue/workforce analytics; Unit21 documents shadow-model flag comparison.
5. **Alert triage is queue management, not capacity-constrained policy optimization.** Alloy's Workforce Analytics is the clearest example: it measures open cases, throughput, time-to-close and agent output ([Alloy, 8 Jul 2026](https://www.alloy.com/blog/june-2026-product-release-backtesting-workforce-analytics)). That is measurement of the queue, not choosing which policy maximizes fraud value subject to analyst hours.
6. **Explainability/audit is the most mature adjacent capability.** Feedzai, IBM, Alloy, Sardine and Unit21 all expose rule-level reasons or reviewable records. This matters because a new evaluation tool can consume these logs rather than replace the platform.

### Vendor-specific notes (nuance the table cannot hold)

- **IBM Safer Payments** is the only vendor where public release notes reveal both the *existence* and the *fragility* of simulation: several listed defects are simulation correctness bugs (rules that depend on each other, attributes affected by multiple rules, partial overlap with production caches). That is useful evidence that replay simulation is a real, maintained feature — and that it is hard to get right ([IBM Docs 6.8.0](https://www.ibm.com/docs/en/safer-payments/6.8.0?topic=notes-change-log)).
- **SAS** lists "champion-challenger testing, A/B testing and impact analysis" as part of "fraud strategy testing & optimization" on the product page ([SAS](https://www.sas.com/en_us/software/fraud-decisioning.html)). This is a specific capability statement, but the page does not explain the estimator or whether randomization is at decision level.
- **Feedzai** claims "challenger testing and backtesting ... in real time" and "built-in explainability, audit trails, and model governance" ([Feedzai](https://www.feedzai.com/riskops/)). No public document describes the backtest population, label construction, or statistical method.
- **Featurespace** has the weakest public evidence in the set. The claim that ARIC supports champion/challenger and model deployment/monitoring comes from a 2021 analyst report hosted by a competitor (ACI). I could not find a Featurespace-authored page describing backtesting or randomization.
- **NICE Actimize, Hawk AI, DataVisor, Socure, Sift** market AI/self-learning and explainability but publish no mechanics for offline evaluation. Treat "AI" as a claim, not a capability.
- **Merchant-side vendors** (Forter, Riskified, Ravelin) are architecturally different: they decide per merchant and often carry chargeback liability. Forter documents only a "Listening Mode" during onboarding; Ravelin documents a rule "Test Mode"; Riskified's engineering blog is candid that historical replay cannot recreate the production system and advocates A/B tests with power analysis. None publishes a policy-value estimator.
- **Alloy** is the most direct commercial competitor to a "backtesting" tool, but its scope is workflow/policy replay for onboarding and monitoring, not counterfactual estimation under selective labels.

---

## 2. What vendors and practitioners publicly say about label delay, label bias, feedback loops, and evaluating from logs

### Takeaway
A small number of practitioners say the quiet part out loud: blocked events vanish from the label set, chargebacks mature over weeks, and a backtest scored against case outcomes only measures whether the new rule finds what the old rule already caught. The large vendors' public material almost never discusses this; their "adaptive" and "self-learning" language implicitly assumes labels arrive.

### Cited findings

- **Blocked events are structurally unlabeled.** "When you block someone, the signal disappears... The event never becomes a label." The same source notes chargeback data is precise while the count of wrongly blocked legitimate users is usually unknown ([Sardine / Chen Zamir, 6 Jun 2026](https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection)).
- **Label maturation requires a buffer.** "Recent data is effectively unlabeled. A 30-day buffer is the minimum, and a 90-day window ensures your clean users are actually clean" ([Sardine, 6 Jun 2026](https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection)). Stripe's earlier account used a 60-day buffer because disputes "might take a week or two weeks or two months" ([InfoQ / Michael Manapat, Stripe](https://www.infoq.com/presentations/stripe-ml-models-fraud/)).
- **Backtest labels encode the incumbent policy.** "Historical labels exist only for activity the incumbent rules caught, so a backtest scored against SAR outcomes measures whether the new rule finds what the old rules found, never whether it finds what they missed. A challenger designed to widen coverage always looks worse on precision than it deserves." The proposed remedy is "below-the-line sampling" of activity that never alerted, dispositioned by analysts ([Sphinx, last updated 5 Oct 2026](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Label leakage from investigation artifacts.** Risk ratings raised after a SAR, escalation flags, and counterparty tags added during a lookback "encode the outcome the rule is supposed to predict"; fields must be reconstructed as of the transaction date ([Sphinx, 5 Oct 2026](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Rules that pass backtest can fail in shadow because the data feed differs.** A velocity rule produced several times the backtested volume in shadow because the warehouse used settled transactions while production included pending and later-reversed transfers; a new payroll product also changed the covered population ([Sphinx, 5 Oct 2026](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Historical replay cannot reproduce the production decision system.** Riskified's engineering blog: the ML model "does not stand alone"; recreating the full system on historical data to mimic real-life performance is "very challenging," which is why they use A/B tests and power analysis ([Riskified Technology, Medium](https://medium.com/riskified-technology/uncovering-the-importance-of-a-b-testing-and-power-analysis-in-fraud-detection-a7e1454f68a7)).
- **Delayed labels and investigator feedback must be handled separately.** Dal Pozzolo et al. show that in credit-card fraud the investigator's feedback and the delayed label are distinct information sources, and that naive inclusion of feedback degrades adaptation ([Dal Pozzolo et al., 2015, PDF](https://boracchi.faculty.polimi.it/docs/2015_04_Credit_Card_Fraud_Detection_DalPozzolo_Boracchi_Caelen_Alippi_Bontempi.pdf)).
- **Some teams do run randomized audit arms.** Stripe describes allowing a random fraction of would-be-blocked transactions (first 5% uniformly, later a score-dependent propensity curve) and logging score, propensity, original action, and selected action, then weighting observed outcomes by 1/propensity to estimate precision and recall ([InfoQ / Stripe](https://www.infoq.com/presentations/stripe-ml-models-fraud/)).
- **Control groups are discussed as an operational practice, not a product.** "You take a randomized sample of traffic, typically around 1%, and whitelist it completely... You also need the budget to absorb the loss" ([Sardine, 6 Jun 2026](https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection)).
- **Regulators now expect pre-deployment test evidence.** SR 26-2 (17 Apr 2026) supersedes SR 11-7 and SR 21-8 and emphasizes model validation, including outcomes analyses, generally before first use; practitioner analysis notes that it treats back-testing as a form of outcomes analysis and that third-party/proprietary models create validation challenges ([Federal Reserve SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm); [Sphinx](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode); [OCC Bulletin 2026-13](https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-13.html)).
- **Functional testing of monitoring systems finds data-mapping errors that dashboards miss.** The HKMA's 2024 thematic review found that comparing a scenario's simulated output with the deployed system surfaced data-mapping and configuration errors ([HKMA, 17 Apr 2024, PDF](https://www.hkma.gov.hk/media/eng/doc/key-information/guidelines-and-circular/2024/20240417e2a1.pdf), as characterized by [Sphinx](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).

### Inferences

- The industry has a shared vocabulary for *replay* and *shadow*, but almost none for *selection* and *censoring*. The vendors that discuss the problem (Sardine, Sphinx, Riskified) stop at "triangulate with control groups and manual review"; none offers an estimator.
- The dominant evaluation practice revealed by these sources is: backtest on labeled history → shadow for 4–8 weeks → pre-registered sign-off criteria → compare first 30 days live. That is a governance workflow, not a causal identification strategy.
- The existence of a 30/60/90-day maturation buffer is direct evidence that any policy comparison using recent data is biased toward whatever the incumbent already catches.

### Gaps

- No vendor publishes a label-delay distribution (time from transaction to chargeback/report/disposition), so the size of the censoring bias is unknown outside individual firms.
- No public evidence quantifies how often fraud teams use randomized audit arms. Sardine says control groups are "only practical at scale"; Stripe is a sophisticated outlier, not a base rate.
- The large vendors' public docs are silent on feedback loops. Whether their products correct for selection internally is unknowable from public material.

---

## 3. Open-source tools

### Takeaway
The estimation primitives exist and are mature, but they are general-purpose: contextual-bandit OPE, causal inference, and uplift modeling. There is **no fraud-specific policy-evaluation library**, and the closest domain analogue — credit reject inference — has a new package whose own benchmark shows the methods often fail under outcome-dependent selection.

### Cited findings

| Library | What it actually provides | Fit to fraud policy evaluation | Evidence |
|---|---|---|---|
| **Open Bandit Pipeline (OBP)** | Offline bandit datasets, bandit algorithms, and OPE estimators: IPW, direct method, doubly robust, Switch, SLOPE; includes the Open Bandit Dataset and synthetic logged-bandit simulators | Closest general OPE toolkit. Assumes logged propensities and immediate rewards; no delayed labels, no fraud action space, no PU/selection correction | [github.com/st-tech/zr-obp](https://github.com/st-tech/zr-obp) |
| **SCOPE-RL** | Offline RL, OPE, and OPE *selection*, with risk–return assessment and benchmarking | Useful for estimator selection and risk diagnostics; still assumes logged actions/propensities and observed rewards | [github.com/hakuhodo-technologies/scope-rl](https://github.com/hakuhodo-technologies/scope-rl) |
| **EconML** | Double/debiased ML, DR learner, heterogeneous treatment effects, policy learning trees/forests (`DRPolicyTree`, `DRPolicyForest`) | Can learn a treatment-assignment policy from observational data; requires observed treatment and outcome, no label delay or censoring | [github.com/py-why/EconML](https://github.com/py-why/EconML) |
| **DoWhy** | Causal graph specification, identification, estimation, and refutation tests (placebo, random cause, subset) | Best used to state and falsify assumptions, not to estimate policy value from logs; no bandit/OPE layer | [github.com/py-why/dowhy](https://github.com/py-why/dowhy) |
| **CausalML** | Meta-learners (S/T/X/DR), uplift modeling, causal effect estimation | Segment-level effect estimation; not policy value under a logging policy with delayed labels | [github.com/uber/causalml](https://github.com/uber/causalml) |
| **scikit-uplift** | Uplift models and metrics (Qini, uplift curves) | Marketing-style uplift; no fraud-specific actions, costs, or delayed outcomes | [scikit-uplift.org](https://www.scikit-uplift.org/) |
| **Pyro** | Probabilistic programming (Pyro PPL on PyTorch) | Could model label-arrival times and censoring hierarchically; provides no policy estimator or fraud semantics | [github.com/pyro-ppl/pyro](https://github.com/pyro-ppl/pyro) |
| **Vowpal Wabbit** | Contextual-bandit learning and exploration (`--cb`, `--cb_explore`, logged-data formats), importance weighting | Strong for *learning* an exploration policy; not an OPE report for a fixed fraud policy, and delay-unaware | [github.com/VowpalWabbit/vowpal_wabbit](https://github.com/VowpalWabbit/vowpal_wabbit) |
| **MABWiser** | Bandit policies (epsilon-greedy, UCB, Thompson, LinUCB) with simulation utilities | Online allocation/simulation; not offline policy evaluation | [github.com/fidelity/mabwiser](https://github.com/fidelity/mabwiser) |
| **BanditML offline-policy-evaluation** | Example implementations of common OPE methods in Python | Educational reference; no maintenance guarantee, no fraud features | [github.com/banditml/offline-policy-evaluation](https://github.com/banditml/offline-policy-evaluation) |
| **rejectkit** | Eight credit reject-inference methods behind a scikit-learn-style API, plus `MaskedRejectBenchmark` that hides labels of a synthetic rejected subset and measures recovery vs an oracle | The closest domain analogue for selective labels. Its own README reports that under MNAR selection the naive model is badly biased (AUC 0.749 vs 0.820 oracle) and "several [methods] hurt"; only Heckman nearly holds the naive line | [github.com/HangilKim11/rejectkit](https://github.com/HangilKim11/rejectkit) |
| **scoringTools (R)** | Classical reject-inference methods (augmentation, fuzzy augmentation, parcelling, reclassification, twins) | Credit-specific, R-only; no policy value or fraud actions | [github.com/adimajo/scoringTools](https://github.com/adimajo/scoringTools) |

### Inferences

- A new tool does not need to reinvent OPE math. It needs to wrap existing estimators with fraud-specific logging, delay/censoring handling, and decision semantics (approve / hold / step-up / block / review), then produce an audit artifact.
- The reject-inference evidence is a warning, not a template: correcting selection is not automatically beneficial. Under outcome-dependent selection (MNAR), augmentation methods can make things worse ([rejectkit](https://github.com/HangilKim11/rejectkit)). A credible fraud tool must therefore include a *negative control* and an honesty check, not just an estimator.
- No library found combines: logged propensities + delayed labels + PU/selection correction + capacity constraints + cost-sensitive actions. That combination is the open space.

### Gaps

- **No fraud-specific OPE or policy-evaluation library was found.** Searches of GitHub and the web surfaced general OPE libraries and credit reject-inference code, but nothing with fraud actions, chargeback delay, or review-capacity constraints. Absence of evidence, not proof of absence.
- OBP and SCOPE-RL assume immediate rewards; neither models label arrival. Adapting them requires a custom reward-timing layer.
- EconML's policy learners require a defined treatment and observed outcome; they do not natively handle "the outcome is unobservable because the policy blocked the event."
- No open-source library implements the Stripe-style propensity logging schema (score, propensity, original action, selected action) as a reusable component.

---

## 4. How teams currently justify a fraud policy change

### Takeaway
The documented practice is a ladder: offline backtest → shadow/parallel run → controlled live test → post-launch comparison. Maturity varies enormously. The most sophisticated public example (Stripe) uses randomized propensity-based holdouts and importance weighting; the more common pattern (vendor and consultant write-ups) is backtest plus shadow plus pre-registered sign-off criteria, with no formal correction for selection.

### Cited findings

- **Backtest → shadow → sign-off criteria → live reconciliation.** Sphinx describes writing acceptance criteria *before* shadow starts (maximum volume change, minimum precision, minimum unique coverage, no typology loss), then comparing the first 30 days of live output with the shadow projection ([Sphinx, 5 Oct 2026](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Shadow comparisons require dispositions from three populations**: challenger-only, champion-only, and both, to measure what the challenger adds, what it would lose, and where they agree ([Sphinx, 5 Oct 2026](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Prevalence of formal experiments is unknown.** No public survey found that quantifies what share of fraud teams use backtests, shadow mode, A/B tests, or randomized audits. The evidence is case-based and vendor-authored.
- **Stripe's approach is the clearest public causal design.** Randomly allow a fraction of would-be-blocked transactions; log propensity; estimate precision from the allowed sample and recall by scaling the blocked population by 1/propensity; retrain with weights of 1/propensity on reversed decisions ([InfoQ / Stripe](https://www.infoq.com/presentations/stripe-ml-models-fraud/)).
- **Stripe also documents why naive validation fails.** A model validated on October data, deployed in January, looked good offline but produced complaints; retraining a year later on the same features produced markedly worse validation, which they attribute to the policy having changed the world, not merely fraudster adaptation ([InfoQ / Stripe](https://www.infoq.com/presentations/stripe-ml-models-fraud/)).
- **Riskified argues for A/B tests over historical replay** because the production decision system includes many components that cannot be recreated faithfully on historical data ([Riskified Technology](https://medium.com/riskified-technology/uncovering-the-importance-of-a-b-testing-and-power-analysis-in-fraud-detection-a7e1454f68a7)).
- **Sardine documents a rule-release ladder**: simulate over historical data, validate rule syntax, review configuration, shadow mode, review shadow hits, define safety-net thresholds, then go live ([Sardine, "How to release fraud rules safely"](https://www.sardine.ai/blog/fraud-rules)).
- **Regulatory expectation is converging on documented pre-deployment testing.** SR 26-2 (17 Apr 2026) emphasizes outcomes analyses and validation before first use; Sphinx's reading is that it names back-testing as a form of outcomes analysis and flags third-party/proprietary models as a validation challenge ([SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm); [Sphinx](https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode)).
- **Supervisors test the monitoring system itself.** The HKMA's 2024 review found functional testing (simulated vs deployed output) surfaced data-mapping and configuration errors that dashboards had not ([HKMA, 17 Apr 2024](https://www.hkma.gov.hk/media/eng/doc/key-information/guidelines-and-circular/2024/20240417e2a1.pdf)).

### Inferences

- The modal justification is *comparative replay on labeled history plus a shadow period*. This is enough to catch implementation errors and gross volume changes; it is not enough to estimate the value of a policy that changes *which events get labeled*.
- Organizations that run true randomized audits (Stripe) treat the audit as a budgeted loss, not as a free experiment. That is an organizational and financial commitment, not a tool purchase.
- "Gut feel" is likely common but undocumented; no credible public base rate exists. Do not assert a percentage.

### Gaps

- No public benchmark dataset or leaderboard for fraud policy evaluation exists (unlike OBP for bandits). There is no standard task where teams can compare estimators on delayed, selectively labeled fraud logs.
- No public evidence on how Philippine or Southeast Asian fintechs evaluate fraud policies specifically. Vendor presence (Feedzai publishes Philippines-specific scam content and an APAC scam report with Chartis) is not evidence of local evaluation practice ([Feedzai Philippines blog](https://www.feedzai.com/blog/combating-emerging-scams-in-the-philippines/); [Feedzai/Chartis APAC report](https://www.feedzai.com/resource/unlock-cutting-edge-scam-prevention-strategies-in-asia-pacific-exclusive-insights-from-industry-leaders/)).
- Which vendors GCash, Maya, SeaMoney, UnionBank, CIMB, or Tonik actually use is not publicly documented in the sources reviewed.

---

## 5. Where is the gap?

### Takeaway
The gap is **all three** — methodology, logging/data infrastructure, and organizational incentives — but they bind at different layers. Methodology exists in pieces (OPE, PU learning, reject inference) and has not been assembled for fraud's action space and label process. Logging infrastructure captures decisions and outcomes but rarely captures *propensities, audit flags, label-arrival times, and censoring reasons* in a form an estimator can use. Organizational incentives make randomized audit arms expensive and politically hard, so even a perfect estimator would lack the data it needs unless the audit is designed first.

### What existing tools do well (do not rebuild)

- Rule/model **replay** against historical events, with side-by-side outcome distributions (Alloy, Sardine, Unit21, IBM, Feedzai/SAS claimed).
- **Shadow/parallel** traffic with alerts suppressed from the analyst queue (Sardine, Unit21, Ravelin Test Mode, Forter Listening Mode, IBM challenger revisions).
- **Version control, rollback, and reviewable change records** (Alloy, IBM, Sardine).
- **Case management, queues, and workforce dashboards** (Alloy, Unit21, IBM, Feedzai, NICE).
- **Rule-level explainability** (Alloy, Sardine, IBM audit reports).

### What no reviewed vendor or library publicly does

1. **Estimate the value of a policy that would change the label-generating process.** Every backtest conditions on the events that were logged and the outcomes that were observed under the incumbent. None corrects for the fact that a more aggressive policy would have generated different labels.
2. **Model label arrival explicitly.** No vendor documents a time-to-label distribution, maturity curves, or an estimator that handles right-censoring ("not yet fraudulent" vs "not fraudulent").
3. **Log propensities as a first-class field.** Stripe built this bespoke; no vendor documents exposing propensity, audit flag, and selected-vs-original action in its standard decision log.
4. **Design randomized audit arms with a loss budget and power calculation.** Sardine discusses control groups; Stripe implements them; neither is a product feature with sample-size and loss-budget tooling.
5. **Optimize triage under a hard capacity constraint with delayed labels.** Workforce analytics measure throughput; they do not choose the alert threshold that maximizes expected fraud value per analyst-hour.
6. **Report overlap/positivity diagnostics for fraud policies.** No vendor publishes effective sample size, propensity overlap, or sensitivity analysis for unobserved confounding in a fraud backtest.
7. **Produce an audit-ready evaluation memo that separates measured, assumed, and unverifiable claims.** Alloy creates a reviewable backtest record; that is an audit trail of *what was run*, not a statement of *what can be inferred*.

### The precise gap statement

> Existing fraud platforms answer: **"What would this rule or model have done to the events we already logged?"** (replay/backtest) and **"Which version gets better outcomes on live traffic?"** (champion–challenger/A/B). They do not answer: **"What is the value of a policy that would have changed which events were logged, reviewed, and labeled — when labels arrive late and only for a selected subset?"**
>
> A new tool is justified only if it supplies the missing layer: a **decision-log schema** (action, propensity, audit flag, label timestamp, label source, censoring reason), **estimators** that combine importance weighting / doubly robust estimation with delay and selection corrections, **diagnostics** (overlap, effective sample size, label maturity, MAR/MNAR sensitivity), an **audit-arm designer** with loss-budget and power calculations, a **capacity-aware triage layer**, and a **governance output** that states what is measured, assumed, and unverifiable.

### What would make the new tool redundant

- A vendor shipping propensity logging plus delay-aware estimators plus audit-arm design as documented, usable features. Alloy's Backtesting Suite and IBM's simulation are the closest, but neither publicly claims causal correction.
- Evidence that target institutions already run randomized audit arms at sufficient scale and have mature OPE. The public evidence suggests this is rare and concentrated in sophisticated firms (Stripe), not a market norm.
- A finding that the binding constraint is not evaluation at all — e.g., that Philippine fintechs cannot act on better estimates because of review capacity, data access, or regulatory constraints. That would make the tool a solution to a second-order problem.

### Why the gap persists (three mechanisms)

- **Methodology:** OPE assumes logged propensities and immediate rewards; fraud has delayed, censored, and selectively observed rewards. Credit reject inference is the nearest analogue, and its own benchmark shows corrections can hurt under MNAR ([rejectkit](https://github.com/HangilKim11/rejectkit)).
- **Infrastructure:** decision logs are built for operations and audit, not estimation. Scores and actions are stored; propensities and label-arrival times usually are not. Without them, no estimator can recover the counterfactual.
- **Incentives:** a randomized audit arm deliberately incurs fraud loss. It must be budgeted, approved, and defended to auditors and product teams. Vendors optimize for detection uplift and false-positive reduction, not for measurement infrastructure that makes their own claims falsifiable.

### Philippine / Southeast Asia note

- Feedzai maintains Philippines-specific scam content and co-published an APAC scam-prevention report with Chartis ([Feedzai PH blog](https://www.feedzai.com/blog/combating-emerging-scams-in-the-philippines/); [APAC report](https://www.feedzai.com/resource/unlock-cutting-edge-scam-prevention-strategies-in-asia-pacific-exclusive-insights-from-industry-leaders/)). This is market presence, not evidence of local backtesting or audit practice.
- No public source reviewed identifies the fraud stack at GCash, Maya, SeaMoney, UnionBank, CIMB, or Tonik, or describes their policy-evaluation workflow. Treat this as a field-research question, not something inferable from vendor pages.
- The mid-market tools with real backtesting (Sardine, Unit21, Alloy, Ravelin) are plausible fits for SEA fintechs on cost and speed, but their backtesting is replay-based and inherits the selective-label problem described above.

---

## 6. Source log and unresolved items

### Primary/documented sources used
- IBM Safer Payments 6.8.0 documentation, change log (simulation, challenger revisions, audit reports): https://www.ibm.com/docs/en/safer-payments/6.8.0?topic=notes-change-log
- Alloy June 2026 release notes (Backtesting Suite, Workforce Analytics), 8 Jul 2026: https://www.alloy.com/blog/june-2026-product-release-backtesting-workforce-analytics
- Unit21 detection-model guide, 15 Nov 2024: https://www.unit21.ai/blog/aml-101-how-to-use-our-advanced-fraud-detection-model
- Sardine rules engine and release notes (Sept 2023): https://www.sardine.ai/rules-engine; https://www.sardine.ai/blog/sardine-risk-platform-updates-september-2023
- Sardine fraud-strategy podcast transcript, 6 Jun 2026: https://www.sardine.ai/media/the-saturday-fraud-strategist/episodes/false-positive-fraud-detection
- Forter docs, Listening Mode: https://docs.forter.com/test-cases
- SR 26-2, 17 Apr 2026: https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm
- OCC Bulletin 2026-13: https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-13.html
- HKMA thematic review, 17 Apr 2024: https://www.hkma.gov.hk/media/eng/doc/key-information/guidelines-and-circular/2024/20240417e2a1.pdf
- rejectkit repository: https://github.com/HangilKim11/rejectkit

### Marketing-only sources (use with caution)
- Feedzai RiskOps: https://www.feedzai.com/riskops/
- SAS Fraud Decisioning: https://www.sas.com/en_us/software/fraud-decisioning.html
- FICO champion/challenger explainer: https://www.fico.com/blogs/benefits-championchallenger-testing-decision-management
- Riskified platform: https://www.riskified.com/platform-riskified/
- Ravelin rules/test mode: https://www.ravelin.com/blog/ai-fraud-prevention-rules
- NICE Actimize: https://www.niceactimize.com/
- DataVisor: https://www.datavisor.com/platform/real-time-decisioning
- Hawk AI: https://hawk.ai/
- Socure Responsible AI: https://www.socure.com/responsible-ai-at-socure
- BioCatch data labeling: https://www.biocatch.com/data-sheet-data-labeling-labeled-data-for-model-training-and-improvement

### Analyst/secondary
- SPARK Matrix: Enterprise Fraud Management 2021 (gated, ACI-hosted): https://www.aciworldwide.com/wp-content/uploads/2021/09/SPARK-Matrix-Enterprise-Fraud-Management-Report-2021.pdf?gated
- Sphinx, "AML Rule Backtesting and Shadow Mode", last updated 5 Oct 2026: https://sphinxhq.com/blog-posts/aml-rule-backtesting-shadow-mode
- Stripe / Michael Manapat, InfoQ QCon.ai transcript (undated on page): https://www.infoq.com/presentations/stripe-ml-models-fraud/
- Riskified Technology, A/B testing and power analysis (undated): https://medium.com/riskified-technology/uncovering-the-importance-of-a-b-testing-and-power-analysis-in-fraud-detection-a7e1454f68a7

### Not found / not verified
- No public pricing, contract terms, or deployment counts for any vendor.
- No vendor-published label-delay distributions or calibration reports.
- No public documentation of randomized audit arms at Feedzai, Featurespace, NICE, SAS, FICO, IBM, ACI, DataVisor, Hawk, Socure, Sift, Forter, Riskified, or BioCatch.
- No fraud-specific OPE library; searches returned general OPE/causal libraries only.
- No public survey quantifying how fraud teams justify policy changes.
- Featurespace's champion/challenger capability rests on a single gated 2021 analyst report; treat as unconfirmed.
- The exact publication date of the InfoQ Stripe talk is not shown on the fetched page; the transcript references Stripe Radar's 2016 launch and a "year and a half" since launch, implying 2017–2018.
