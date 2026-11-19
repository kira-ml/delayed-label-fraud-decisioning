# Literature Review: Selective Labels, Delayed Feedback, PU Learning, Reject Inference, Feedback Loops, and Off-Policy Evaluation for Fraud Policy Evaluation

- **Prepared:** 19 November 2026
- **Scope:** 25 primary sources across selective labels, reject inference, positive-unlabeled (PU) learning, delayed feedback, feedback loops, off-policy evaluation (OPE), and fraud-specific decisioning. Each entry is tagged peer-reviewed, peer-reviewed workshop, or preprint.
- **Method:** OpenAlex, arXiv API, Semantic Scholar, Crossref, PMLR and NeurIPS proceedings, publisher pages, and web search. Bibliographic metadata was checked against at least one primary record (DOI, arXiv, or proceedings page). Where the full text was paywalled, the summary relies on the abstract and is flagged.

> **Epistemic status.** This is a targeted, not systematic, review. "No fraud-specific paper found" means the searches below did not surface one; it is not proof of nonexistence. Numbers are quoted from abstracts or primary pages, not reconstructed from memory. The Dhama (2026) citation supplied in the brief was checked and is real (arXiv:2605.27557), but it is a theory-first preprint with no empirical validation.

---

## Bottom line

1. **The selective-label problem is real and well established, but the literature offers identification strategies, not a free lunch.** Lakkaraju et al. (2017) avoid counterfactual inference by exploiting heterogeneity across human decision-makers; Kleinberg et al. (2018) use quasi-random assignment of cases to judges. Neither solves the general problem of evaluating a *new* policy that changes which cases are labeled.
2. **Reject inference in credit scoring has a weak empirical track record.** Crook and Banasik (2004) find "very small" scope for improvement and show augmentation can hurt; Ehrhardt et al. (2021) find no uniformly dominant method and hidden assumptions that are mostly incomplete. Recent work (Kozodoi et al., 2025; Scarone and Baeza-Yates, 2026) shifts the value from training correction to *evaluation* correction and *controlled exploration*.
3. **PU learning is identifiable under SCAR with a known or estimable class prior, but calibration is fragile.** Bourazas et al. (2026) show that, in an audit setting, a common nondetection rate affects calibration but not ranking. Fraud labels are not SCAR: investigators target suspicious cases.
4. **Delayed feedback is modelable, but fraud feedback is worse than "late."** It is delayed, censored, corrupted, and counterfactually missing. Dhama (2026) formalizes this and argues the impairments enter multiplicatively into the achievable learning rate; better reporting can matter more than a bigger model.
5. **OPE is mature but its core assumptions are exactly the ones fraud violates.** Positivity fails for high-risk cases the current policy never approves; unobserved confounding is likely because human reviewers use unlogged information. Namkoong et al. (2020) show even small per-decision confounding can heavily bias OPE, and explicitly use human fraud screening as the motivating example.
6. **The strongest case against the project as stated:** the binding constraint may be *identification*, not modeling. If the target policy has no overlap with the logging policy and no audit/exploration data exist, no estimator can recover its value without strong assumptions. A credible project must either (a) prove bounds under explicitly stated assumptions, (b) design and cost an audit arm, or (c) restrict claims to ranking/relative performance. It should not claim calibrated policy value from logged data alone.
7. **The novelty is in the joint problem, not in any one component.** No source found jointly handles policy-induced selection, delayed/censored labels, and feedback loops for fraud, and no peer-reviewed fraud-specific OPE application was found. That is a genuine gap, but it also means the project has little direct empirical precedent to lean on.

---

## Key-question map

| Brief question | Where answered |
|---|---|
| 1. Selective labels: foundations, assumptions, remedies | Theme 1; Gap analysis |
| 2. Reject inference in credit scoring | Theme 2 |
| 3. PU learning: assumptions, identifiability, calibration | Theme 3 |
| 4. Delayed feedback: conversion, bandits, fraud, censoring | Theme 4 |
| 5. Feedback loops and exploration/audit arms | Theme 1 (Ensign, Perdomo), Theme 2 (Scarone), Gap analysis |
| 6. OPE: IPW, DR, SNIPS, cross-fitting, positivity | Theme 5 |
| 7. Fraud-specific policy/intervention evaluation | Theme 6; Gap analysis |
| 8. Gaps and novelty | Gap analysis |

**Evidence tier summary:** 21 peer-reviewed journal/conference papers, 2 peer-reviewed workshop papers (entries 13 and 25), and 2 preprints (entries 14 and 18). The preprints are flagged in their entries and in the search limitations.

---

# Annotated bibliography

## Theme 1 — Selective labels, policy-induced missingness, and feedback

**Theme takeaway.** The observed label is a function of the decision policy. This biases both training and evaluation, and standard supervised learning does not fix it. The best-established remedies either exploit variation across decision-makers (contraction, quasi-random assignment) or require an explicit model of the selection mechanism. Neither is a general solution for a new fraud policy with no overlapping decisions.

### 1. Lakkaraju, Kleinberg, Leskovec, Ludwig, and Mullainathan (2017) — *The Selective Labels Problem*

**Citation:** Lakkaraju, H., Kleinberg, J., Leskovec, J., Ludwig, J., & Mullainathan, S. (2017). The Selective Labels Problem: Evaluating Algorithmic Predictions in the Presence of Unobservables. *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '17)*, 275–284. DOI: [10.1145/3097983.3098066](https://doi.org/10.1145/3097983.3098066). `[Peer-reviewed — KDD]`

**Problem/method.** Outcomes are observed only when a human decision-maker chooses to act (e.g., a judge releases a defendant), so the labeled sample is selected by the human policy. The paper proposes "contraction," which compares predictive models and human decision-makers by exploiting heterogeneity in human decisions, without counterfactual inference and without assuming away unmeasured confounders.

**Finding.** The framework can rank models and humans on selectively labeled data across health care, insurance, and criminal justice, where naive comparisons are biased by selection.

**Limitation.** It identifies *relative* performance among observed decision-makers, not the value of a new policy that changes the selection rule; it requires multiple decision-makers and overlapping cases; no fraud application.

### 2. Kleinberg, Lakkaraju, Leskovec, Ludwig, and Mullainathan (2018) — *Human Decisions and Machine Predictions*

**Citation:** Kleinberg, J., Lakkaraju, H., Leskovec, J., Ludwig, J., & Mullainathan, S. (2018). Human Decisions and Machine Predictions. *The Quarterly Journal of Economics*, 133(1), 237–293. DOI: [10.1093/qje/qjx032](https://doi.org/10.1093/qje/qjx032). `[Peer-reviewed — QJE]`

**Problem/method.** Bail decisions hinge on predicting failure-to-appear or crime, but outcomes are observed only for released defendants, and judges may have preferences beyond the algorithm's target. The authors use machine learning plus econometric strategies, including quasi-random assignment of cases to judges, to construct decision counterfactuals.

**Finding.** The policy simulations imply crime reductions up to 24.7% at unchanged jailing rates, or jailing-rate reductions up to 41.9% at unchanged crime rates; gains appear across crime categories, including violent crime, and can coincide with reduced racial disparities.

**Limitation.** This is a simulation, not a deployment; the selective-label problem is addressed with setting-specific econometric assumptions; judge preferences are broader than the predicted variable; not a fraud setting.

### 3. Ensign, Friedler, Neville, Scheidegger, and Venkatasubramanian (2018) — *Runaway Feedback Loops in Predictive Policing*

**Citation:** Ensign, D., Friedler, S. A., Neville, S., Scheidegger, C., & Venkatasubramanian, S. (2018). Runaway Feedback Loops in Predictive Policing. *Proceedings of the 1st Conference on Fairness, Accountability and Transparency (FAT*)*, PMLR 81:160–171. [https://proceedings.mlr.press/v81/ensign18a.html](https://proceedings.mlr.press/v81/ensign18a.html); arXiv: [1706.09847](https://arxiv.org/abs/1706.09847). `[Peer-reviewed — FAT*]`

**Problem/method.** Predictive policing allocates patrols using discovered crime data, then retrains on the data generated by those patrols. The authors build a mathematical model of this loop and simulate it empirically, including a black-box modification to the model inputs.

**Finding.** Runaway feedback occurs because enforcement generates the data that justifies further enforcement; police can be sent repeatedly to the same neighborhoods regardless of the true crime rate. Reported incidents attenuate but do not eliminate the loop; changing the inputs can allow the true rate to be learned.

**Limitation.** Stylized model and predictive-policing setting, not fraud; no welfare or optimal-exploration analysis; the "true crime rate" is a modeling construct.

### 4. Perdomo, Zrnic, Mendler-Dünner, and Hardt (2020) — *Performative Prediction*

**Citation:** Perdomo, J. C., Zrnic, T., Mendler-Dünner, C., & Hardt, M. (2020). Performative Prediction. *Proceedings of the 37th International Conference on Machine Learning (ICML)*, PMLR 119. arXiv: [2002.06673](https://arxiv.org/abs/2002.06673). `[Peer-reviewed — ICML]`

**Problem/method.** When predictions support decisions, they change the outcomes they predict. The paper develops a risk-minimization framework with a distribution map from deployed models to induced distributions, and defines "performative stability" as the equilibrium of retraining.

**Finding.** Retraining converges to a performatively stable point under stated conditions; at stability, predictions are calibrated against the future outcomes induced by acting on them, not against historical outcomes. Performative prediction subsumes strategic classification.

**Limitation.** Theory-first; requires a known or estimable distribution map; stability is not social optimality; no empirical fraud application.

---

## Theme 2 — Reject inference in credit scoring

**Theme takeaway.** Reject inference is the closest mature literature to the fraud problem: a policy decides who is observed, and the unobserved counterfactual is missing. The classic result is negative-to-modest: selection bias is real, but correcting it rarely improves out-of-sample performance unless the selection model is well specified and the evaluation is designed to detect the gain. The modern shift is toward evaluation-side correction and deliberate exploration rather than relabeling rejects.

### 5. Boyes, Hoffman, and Low (1989) — *An econometric analysis of the bank credit scoring problem*

**Citation:** Boyes, W. J., Hoffman, D. L., & Low, S. A. (1989). An econometric analysis of the bank credit scoring problem. *Journal of Econometrics*, 40(1), 3–14. DOI: [10.1016/0304-4076(89)90026-2](https://doi.org/10.1016/0304-4076(89)90026-2). `[Peer-reviewed — Journal of Econometrics]`

**Problem/method.** A bank observes repayment only for approved applicants, so estimating default risk on approved loans confounds borrower risk with the bank's approval rule. The paper models the approval decision and the default outcome jointly, in the selection-model tradition.

**Finding.** Ignoring the endogenous approval decision biases estimated default probabilities; joint estimation can correct the bias under the model's distributional assumptions by modeling the approval rule explicitly.

**Limitation.** Strong parametric assumptions; single-bank data; no out-of-sample policy evaluation; the counterfactual outcomes of rejects are still not observed.

### 6. Crook and Banasik (2004) — *Does reject inference really improve the performance of application scoring models?*

**Citation:** Crook, J., & Banasik, J. (2004). Does reject inference really improve the performance of application scoring models? *Journal of Banking & Finance*, 28(4), 857–874. DOI: [10.1016/j.jbankfin.2003.10.010](https://doi.org/10.1016/j.jbankfin.2003.10.010). `[Peer-reviewed — JBF]`

**Problem/method.** The paper uses a rare dataset in which virtually no applicant was denied credit, so the true repayment outcomes of would-be rejects are observable. It compares accept-only scorecards with reweighting/augmentation and extrapolation.

**Finding.** The scope for improvement from reject inference is "very small"; augmentation can actually undermine predictive performance, while extrapolation is virtually identical to the accept-only model. The exclusion of rejects does not materially damage AUC in this setting.

**Limitation.** One lender's application dataset, logistic/weights-of-evidence models, historical data; predictive accuracy rather than profit or policy value; no fraud.

### 7. Ehrhardt, Biernacki, Vandewalle, Heinrich, and Beben (2021) — *Reject inference methods in credit scoring*

**Citation:** Ehrhardt, A., Biernacki, C., Vandewalle, V., Heinrich, P., & Beben, S. (2021). Reject inference methods in credit scoring. *Journal of Applied Statistics*, 48(13–15), 2734–2754. DOI: [10.1080/02664763.2021.1929090](https://doi.org/10.1080/02664763.2021.1929090). `[Peer-reviewed — Journal of Applied Statistics]`

**Problem/method.** Reject inference methods are mostly empirical and do not state their assumptions. The authors formalize common methods in a general missing-data model and compare them on simulated data and real data from a major European loan issuer.

**Finding.** The hidden assumptions are mostly incomplete, which prevents clean model selection; no method is uniformly dominant, and classical reject inference provides no reliable scope for improving a logistic scorecard. The authors recommend caution and model-based methods rather than routine relabeling.

**Limitation.** Logistic-regression focus; one lender and dataset; no fraud; does not evaluate policy value or delayed labels.

### 8. Kozodoi, Lessmann, Alamgir, Moreira-Matias, and Papakonstantinou (2025) — *Fighting sampling bias*

**Citation:** Kozodoi, N., Lessmann, S., Alamgir, M., Moreira-Matias, L., & Papakonstantinou, K. (2025). Fighting sampling bias: A framework for training and evaluating credit scoring models. *European Journal of Operational Research*, 324(2), 616–628. DOI: [10.1016/j.ejor.2025.01.040](https://doi.org/10.1016/j.ejor.2025.01.040). `[Peer-reviewed — EJOR]`

**Problem/method.** Scorecards are trained and evaluated on accepted clients only. The paper proposes a bias-aware self-labeling algorithm for training and a Bayesian evaluation framework that includes rejected clients with random pseudo-labels and integrates over label realizations by Monte Carlo.

**Finding.** Both methods outperform established benchmarks in accuracy and profitability, but evaluation-side correction has the larger business impact: expected return per dollar issued rises by up to 5.76 percentage points versus 2.07 points for training-side correction.

**Limitation.** Requires an unbiased sample of applicants accepted without scoring to validate; pseudo-labels are not true outcomes; micro-lending context; no fraud and no delayed labels.

### 9. Scarone and Baeza-Yates (2026) — *The Illusion of Improvement*

**Citation:** Scarone, B., & Baeza-Yates, R. (2026). The Illusion of Improvement: Reject Inference Strategies in Credit Scoring. *Lecture Notes in Computer Science* (Springer), 462–479. DOI: [10.1007/978-3-032-37654-1_27](https://doi.org/10.1007/978-3-032-37654-1_27). `[Peer-reviewed — LNCS proceedings]`

**Problem/method.** The paper evaluates reject inference over a natural retraining cycle on three real datasets and two machine-learning methods, and proposes a controlled exploration strategy: deliberately approve a small fraction of rejected applicants and observe their true outcomes.

**Finding.** Models can show improving accuracy while recall and "rejection quality" collapse—an "illusion of improvement" in which the system looks better while screening out defaulters worse. Accuracy and rejection quality give opposite recommendations about exploration; exploration rates of only 2–5% are enough to diagnose the feedback loop at near-zero cost.

**Limitation.** Credit, not fraud; recent (2026) and not yet widely replicated; the direct cost of exploration and the ethics of approving rejected applicants are not fully quantified; the "near-zero cost" claim is dataset-specific.

**What fraud can learn from reject inference.**

- The core problem is identical: the decision policy determines which outcomes are observed. Fraud should borrow the missing-data framing, not necessarily the specific credit estimators.
- Training-side correction has a weak track record; evaluation-side correction and deliberate exploration have better evidence. A fraud project should prioritize evaluation design over relabeling rejects.
- Credit's rare unbiased holdout is the gold standard. Fraud rarely has one; if no unbiased sample exists, report bounds or design an audit arm rather than asserting a point estimate.
- Fraud selection is adversarial and multi-stage (rules, models, investigators, customer reporting), so the selection model is harder to specify than in credit. The credit literature's negative results are a warning against assuming that "debiasing" improves policy value without an unbiased test.

---

## Theme 3 — Positive-unlabeled learning

**Theme takeaway.** PU learning gives a principled way to use unlabeled cases that may contain hidden positives, which is exactly the fraud situation. Identification rests on assumptions about *why* labels are missing. Under SCAR (selected completely at random), the class prior is estimable and risk estimators are consistent; under SAR (selected at random), identification weakens. Calibration is the fragile part: ranking can survive when probability levels do not.

### 10. Elkan and Noto (2008) — *Learning classifiers from only positive and unlabeled data*

**Citation:** Elkan, C., & Noto, K. (2008). Learning classifiers from only positive and unlabeled data. *Proceedings of the 14th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '08)*, 213–220. DOI: [10.1145/1401890.1401920](https://doi.org/10.1145/1401890.1401920). `[Peer-reviewed — KDD]`

**Problem/method.** The training set contains a set of labeled positives and a set of unlabeled examples that mixes positives and negatives. The paper assumes labeled positives are selected completely at random from all positives (SCAR), treats unlabeled examples as negatives with a correction, and estimates the class prior.

**Finding.** A standard classifier can be learned from PU data by reweighting or by estimating the probability that a positive is labeled; the approach works on text and biological data and provides a simple estimator of the class prior.

**Limitation.** SCAR is strong and is violated when labeling depends on features (as in fraud investigations); calibration depends on the prior estimate; no delayed labels or policy evaluation.

### 11. du Plessis, Niu, and Sugiyama (2014) — *Analysis of learning from positive and unlabeled data*

**Citation:** du Plessis, M. C., Niu, G., & Sugiyama, M. (2014). Analysis of Learning from Positive and Unlabeled Data. *Advances in Neural Information Processing Systems 27 (NeurIPS)*, 703–711. [https://proceedings.neurips.cc/paper_files/paper/2014/hash/f032bc3f1eb547f716df87edb523b8f0-Abstract.html](https://proceedings.neurips.cc/paper_files/paper/2014/hash/f032bc3f1eb547f716df87edb523b8f0-Abstract.html). `[Peer-reviewed — NeurIPS]`

**Problem/method.** The paper analyzes PU learning through empirical risk minimization, derives an unbiased estimator of the classification risk from positive and unlabeled data, and studies its consistency and its relation to cost-sensitive learning.

**Finding.** PU learning can be formulated as a cost-sensitive problem with a consistent risk estimator, and the class prior is a key nuisance parameter. The unbiased estimator can behave badly in finite samples (including negative risk), which motivated later non-negative corrections (Kiryo, Niu, du Plessis, & Sugiyama, 2017, NeurIPS).

**Limitation.** Requires SCAR and a known or estimable class prior; no calibration guarantees; no fraud application.

### 12. Bekker and Davis (2020) — *Learning from positive and unlabeled data: a survey*

**Citation:** Bekker, J., & Davis, J. (2020). Learning from positive and unlabeled data: a survey. *Machine Learning*, 109, 719–760. DOI: [10.1007/s10994-020-05877-5](https://doi.org/10.1007/s10994-020-05877-5); arXiv: [1811.04820](https://arxiv.org/abs/1811.04820). `[Peer-reviewed — Machine Learning journal]`

**Problem/method.** The survey organizes PU learning around seven key research questions, including the labeling assumption, class-prior estimation, algorithm families, and evaluation.

**Finding.** Most methods rely on SCAR or the weaker SAR assumption; class-prior estimation is a central bottleneck; no single method dominates; evaluation without negatives is genuinely difficult.

**Limitation.** Survey, not new theory; predates recent deep PU and fraud-specific work; does not address delayed feedback or policy-induced selection.

### 13. Ortega Vázquez, De Weerdt, and vanden Broucke (2022) — *The Hidden Cost of Fraud*

**Citation:** Ortega Vázquez, C., De Weerdt, J., & vanden Broucke, S. (2022). The Hidden Cost of Fraud: An Instance-Dependent Cost-Sensitive Approach for Positive and Unlabeled Learning. *Proceedings of the Fourth International Workshop on Learning with Imbalanced Domains: Theory and Applications (LIDTA)*, PMLR 183:53–67. [https://proceedings.mlr.press/v183/vasquez22a.html](https://proceedings.mlr.press/v183/vasquez22a.html). `[Peer-reviewed workshop — PMLR]`

**Problem/method.** Fraud systems label only a small set of investigated cases as fraud; the rest of the positives and the legitimate cases remain unlabeled. The paper integrates PU learning with instance-dependent cost-sensitive boosting (PU-CSBoost) so that the cost of hidden fraudsters is included in the objective.

**Finding.** PU-CSBoost reduces financial loss relative to cost-sensitive boosting and PU baselines; ignoring hidden fraudsters causes the cost-sensitive performance of the non-PU model to drop sharply.

**Limitation.** Benchmark fraud datasets rather than live policy; SCAR-like labeling assumption; no delayed labels; no OPE or policy-value estimation.

### 14. Bourazas, Alexopoulos, Dellaportas, and Kalogeropoulos (2026) — *Bayesian PU learning for tax fraud*

**Citation:** Bourazas, K., Alexopoulos, A., Dellaportas, P., & Kalogeropoulos, K. (2026). Fraud Detection via Bayesian Positive-Unlabeled Learning with Gaussian Processes and Multilayer Networks. arXiv: [2609.38586](https://arxiv.org/abs/2609.38586). `[Preprint — arXiv]`

**Problem/method.** Confirmed fraud labels exist only for audited firms; the rest are unlabeled rather than verified compliant. The paper develops a Bayesian PU classifier combining firm covariates with multilayer network information through a product of experts, and includes a nondetection probability for missed positives.

**Finding.** It derives identification bounds for the nondetection rate under an anchor condition, and shows that for a fixed latent risk function a common nondetection rate affects calibration but not ranking. Simulations show strong ranking performance while illustrating the difficulty of estimating the nondetection rate; in real audit data, previously reinspected high-risk firms were confirmed noncompliant.

**Limitation.** Preprint; tax fraud, not payments; the anchor condition is strong; no delayed feedback or policy evaluation; calibration is explicitly not identified without additional assumptions.

**Implication for fraud.** PU learning is the right language for "known fraud plus an unlabeled remainder," but fraud violates SCAR because investigators target suspicious cases. Use PU to expand training data and improve ranking, not to claim calibrated probabilities, unless the labeling propensity is modeled or an audit sample exists. Bourazas et al. (2026) is the clearest statement that ranking can survive while calibration does not.

---

## Theme 4 — Delayed feedback and censoring

**Theme takeaway.** "Delayed" is not one problem. In conversion prediction, the delay is modeled with a delay distribution and the key decision is whether an unobserved case is a negative or still-censored. In bandits, delay changes the exploration problem and the regret. In fraud, the label can be delayed, censored (observation window closes), corrupted (disputes and chargebacks are noisy), and counterfactually missing (the case was blocked, so no outcome exists). The standard remedies are (a) an explicit delay/survival model, (b) discarding still-censored cases, (c) inverse-probability-of-observation weighting, and (d) delay-aware bandit or exploration algorithms. Dal Pozzolo et al. is the clearest fraud-specific demonstration that investigator feedback and delayed labels must be handled separately.

### 15. Chapelle (2014) — *Modeling delayed feedback in display advertising*

**Citation:** Chapelle, O. (2014). Modeling delayed feedback in display advertising. *Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '14)*, 1097–1105. DOI: [10.1145/2623330.2623634](https://doi.org/10.1145/2623330.2623634). `[Peer-reviewed — KDD]`

**Problem/method.** Conversions can occur up to a month after an impression, so treating all non-converted users as negatives biases conversion models. The paper adds a probabilistic model of conversion delay that decides whether a non-converted user is a genuine negative (enough elapsed time) or should be discarded as censored (too early).

**Finding.** Modeling the delay improves conversion prediction on real traffic logs relative to ignoring it.

**Limitation.** Display advertising, not fraud; requires a delay model and an observation window; evaluates prediction, not policy value; late conversions beyond the window remain censored.

### 16. Dal Pozzolo, Boracchi, Caelen, Alippi, and Bontempi (2015) — *Credit card fraud detection and concept-drift adaptation with delayed supervised information*

**Citation:** Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C., & Bontempi, G. (2015). Credit card fraud detection and concept-drift adaptation with delayed supervised information. *2015 International Joint Conference on Neural Networks (IJCNN)*. DOI: [10.1109/IJCNN.2015.7280527](https://doi.org/10.1109/IJCNN.2015.7280527). `[Peer-reviewed — IJCNN]`

**Problem/method.** A fraud detection system sees a stream of transactions, but investigators can assess only a small number of alerts quickly; the vast majority of labels arrive days later when customers report unauthorized transactions. The paper designs ensemble and sliding-window systems that treat investigator feedback and delayed labels as separate information sources and aggregate their outputs.

**Finding.** On a large real transaction dataset, training separate classifiers on investigator feedback and delayed labels and aggregating them substantially improves alert precision—the investigators' primary concern—relative to conflating the two.

**Limitation.** One card dataset; concept drift is handled mechanically; no explicit policy-value or cost evaluation; feedback is used as a label source, not modeled as a decision that changes future labels.

### 17. Vernade, Cappé, and Perchet (2017) — *Stochastic bandit models for delayed conversions*

**Citation:** Vernade, C., Cappé, O., & Perchet, V. (2017). Stochastic Bandit Models for Delayed Conversions. *Proceedings of the 33rd Conference on Uncertainty in Artificial Intelligence (UAI)*. arXiv: [1706.09186](https://arxiv.org/abs/1706.09186). `[Peer-reviewed — UAI]`

**Problem/method.** In advertising and recommendation, the immediate reward (click) is a proxy for the delayed outcome (conversion). The paper formalizes a stochastic bandit in which each action triggers a future reward after a random delay, with a known delay distribution, and studies both the uncensored case and the realistic case where late conversions are censored.

**Finding.** Delay-aware UCB and KLUCB algorithms achieve performance guarantees; KLUCB is preferable at low conversion rates, and censoring materially changes the problem.

**Limitation.** The delay distribution is assumed known; arms are stationary; no adversarial or adaptive fraud behavior; theory and simulations rather than a fraud deployment.

### 18. Dhama (2026) — *The Fundamental Limits of Fraud Detection in Card Payment Networks*

**Citation:** Dhama, G. (2026). The Fundamental Limits of Fraud Detection in Card Payment Networks. arXiv: [2605.27557](https://arxiv.org/abs/2605.27557) (v2, 29 May 2026). `[Preprint — arXiv, theory-first]`

**Verification note.** The brief's citation "arXiv 2605.27557, Dhama 2026" is real: the paper is by Gaurav Dhama, titled *The Fundamental Limits of Fraud Detection in Card Payment Networks*, first posted 26 May 2026.

**Problem/method.** The paper argues that card fraud detection improves slowly not mainly because of function approximation, but because of structural information impairments in the payment ecosystem. It formalizes card authorization as a sequential decision problem with delayed, censored, corrupted, and counterfactually missing feedback, and derives a minimax regret lower bound.

**Finding.** The impairments enter multiplicatively in the denominator of the achievable learning rate. The bound implies that improving issuer reporting quality or reducing censorship can reduce the regret floor more than increasing model complexity, and that issuer heterogeneity worsens learnability beyond what average impairment rates suggest.

**Limitation.** Theory-first and explicitly not based on proprietary transaction data; no empirical validation of the bound; stylized model; preprint, not peer-reviewed. It is best used as a framing and hypothesis-generating source, not as evidence about a specific market.

**Implication for fraud.** Model the label-arrival process explicitly; treat "not yet labeled" as censored, not negative; separate investigator feedback from delayed customer labels; and report how the observation window changes the policy ranking. Dhama's bound suggests reporting quality and dispute-process quality are first-order levers, not data-cleaning afterthoughts.

---

## Theme 5 — Off-policy evaluation and its identification conditions

**Theme takeaway.** OPE provides the right formal language for "what would the new policy have cost?" IPS reweights logged outcomes by the ratio of target to logging propensity; self-normalized IPS reduces variance; doubly robust estimators combine a reward model with IPS and are consistent if either is correct; cross-fitting makes inference valid when nuisance functions are learned. Every one of these requires positivity (the logging policy must put non-zero probability on every action the target policy might take) and no unmeasured confounding. Those are precisely the assumptions fraud violates.

### 19. Dudík, Langford, and Li (2011) — *Doubly robust policy evaluation and learning*

**Citation:** Dudík, M., Langford, J., & Li, L. (2011). Doubly Robust Policy Evaluation and Learning. *Proceedings of the 28th International Conference on Machine Learning (ICML)*. arXiv: [1103.4601](https://arxiv.org/abs/1103.4601). Journal version: Dudík, Erhan, Langford, & Li (2014), *Statistical Science*, 29(4), 485–511, DOI: [10.1214/14-STS500](https://doi.org/10.1214/14-STS500). `[Peer-reviewed — ICML; journal version]`

**Problem/method.** Evaluate a target policy from logged bandit feedback without running it. The paper combines an inverse-propensity-weighted estimator with a direct reward model into a doubly robust estimator, and analyzes its bias and variance.

**Finding.** The estimator is unbiased if either the reward model or the propensity model is correct, and typically has lower variance than pure IPS; it can be used for policy optimization as well as evaluation.

**Limitation.** Requires positivity and unconfoundedness; propensities must be known or accurately estimated; no fraud application; the "double robustness" protects against one model being wrong, not against unmeasured confounding.

### 20. Swaminathan and Joachims (2015) — *The self-normalized estimator for counterfactual learning*

**Citation:** Swaminathan, A., & Joachims, T. (2015). The Self-Normalized Estimator for Counterfactual Learning. *Advances in Neural Information Processing Systems 28 (NeurIPS)*, 3231–3239. [https://proceedings.neurips.cc/paper_files/paper/2015/hash/39027dfad5138c9ca0c474d71db915c3-Abstract.html](https://proceedings.neurips.cc/paper_files/paper/2015/hash/39027dfad5138c9ca0c474d71db915c3-Abstract.html). `[Peer-reviewed — NeurIPS]`

**Problem/method.** IPS estimates can have high variance when propensities are small or estimated. The paper proposes the self-normalized IPS (SNIPS) estimator, which divides the weighted sum of rewards by the sum of the weights.

**Finding.** SNIPS is consistent and empirically has lower variance than IPS, and it works with estimated propensities; it is a default choice in practice.

**Limitation.** Still requires overlap; normalization introduces finite-sample bias; no fraud application; does not solve unmeasured confounding.

### 21. Namkoong, Keramati, Yadlowsky, and Brunskill (2020) — *Off-policy policy evaluation under unobserved confounding*

**Citation:** Namkoong, H., Keramati, R., Yadlowsky, S., & Brunskill, E. (2020). Off-policy Policy Evaluation For Sequential Decisions Under Unobserved Confounding. *Advances in Neural Information Processing Systems 33 (NeurIPS)*, 18819–18831. arXiv: [2003.05623](https://arxiv.org/abs/2003.05623). `[Peer-reviewed — NeurIPS]`

**Problem/method.** OPE assumes decisions depend only on observed features, but human decisions often use unrecorded information. The paper develops worst-case bounds on policy value under general per-decision confounding and a more tractable "one-decision" model, with a loss-minimization procedure and consistency proof.

**Finding.** Even small amounts of per-decision confounding can heavily bias OPE. In the one-decision case—explicitly motivated by a human initially screening new clients for fraud before standardized logged decisions—worst-case bounds are computable.

**Limitation.** Bounds can be wide; requires structural assumptions about where confounding enters; no empirical fraud evaluation; methods paper rather than a field application.

### 22. Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey, and Robins (2018) — *Double/debiased machine learning*

**Citation:** Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., & Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1–C68. DOI: [10.1111/ectj.12097](https://doi.org/10.1111/ectj.12097); arXiv: [1608.00060](https://arxiv.org/abs/1608.00060). `[Peer-reviewed — Econometrics Journal]`

**Problem/method.** Machine-learned nuisance functions can overfit and invalidate standard inference. The paper develops double/debiased machine learning, using Neyman-orthogonal moment conditions and cross-fitting to remove first-order bias from nuisance estimation.

**Finding.** Cross-fitting plus orthogonality yields valid confidence intervals under regularity conditions, even when nuisance functions are learned with flexible ML.

**Limitation.** Requires random sampling/stationarity, overlap, and correct moment conditions; not a policy-evaluation method per se; no fraud application; does not address unmeasured confounding.

### 23. Petersen, Porter, Gruber, Wang, and van der Laan (2012) — *Diagnosing and responding to violations in the positivity assumption*

**Citation:** Petersen, M. L., Porter, K. E., Gruber, S., Wang, Y., & van der Laan, M. J. (2012). Diagnosing and responding to violations in the positivity assumption. *Statistical Methods in Medical Research*, 21(1), 31–54. DOI: [10.1177/0962280210386207](https://doi.org/10.1177/0962280210386207). `[Peer-reviewed — SMMR]`

**Problem/method.** Positivity requires that treatment levels vary within confounder strata. The paper defines the assumption, presents the parametric bootstrap as a diagnostic for positivity violations, and reviews responses: restricting the covariate set, changing the projection function, restricting the sample, or modifying the target intervention.

**Finding.** Positivity violations create data sparsity that can increase bias with or without increasing variance; diagnostics are necessary, and there is an explicit trade-off between proximity to the original target and identifiability.

**Limitation.** General causal inference rather than OPE or fraud; diagnostics require modeling; no policy-learning algorithm.

**Implication for fraud.** OPE is the correct target estimand, but the binding question is whether the logging policy has overlap with the target policy. Before estimating, report propensity distributions by action and risk band; if overlap fails, estimate bounds or design exploration. Do not report a point estimate of policy value from data with no support.

---

## Theme 6 — Fraud-specific decisioning and evaluation

**Theme takeaway.** Fraud research is overwhelmingly classifier-centric: AUC, precision@k, recall at a fixed alert budget. The closest work to policy evaluation is cost-sensitive learning and value-based thresholding. The Bank Account Fraud suite provides a realistic tabular stress test with injected bias and temporal dynamics, but it is not a policy-feedback simulator and does not contain counterfactual outcomes for blocked cases.

### 24. Jesus, Pombal, Alves, Cruz, Saleiro, Ribeiro, Gama, and Bizarro (2022) — *Turning the Tables / Bank Account Fraud*

**Citation:** Jesus, S., Pombal, J., Alves, D., Cruz, A., Saleiro, P., Ribeiro, R. P., Gama, J., & Bizarro, P. (2022). Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation. *Advances in Neural Information Processing Systems 35 (NeurIPS), Datasets and Benchmarks Track*, 33563–33575. arXiv: [2211.13358](https://arxiv.org/abs/2211.13358); DOI: [10.52202/068431-2432](https://doi.org/10.52202/068431-2432). `[Peer-reviewed — NeurIPS D&B]`

**Problem/method.** Public tabular benchmarks with realistic bias, imbalance, and temporal dynamics are scarce. The authors generate the Bank Account Fraud (BAF) suite from an anonymized real bank account-opening fraud dataset using state-of-the-art tabular generators, with six variants containing different injected biases.

**Finding.** BAF provides a large-scale, privacy-preserving test bed with temporal dynamics and significant class imbalance, and shows that model performance and fairness vary across bias variants.

**Limitation.** Synthetic/semi-synthetic and privacy-preserving, with injected rather than naturally occurring bias; no policy-induced label selection, delayed labels, or counterfactual outcomes; account-opening fraud rather than transaction fraud.

### 25. Dervovic, Amiri, and Cashmore (2023) — *Value Detection Rate*

**Citation:** Dervovic, D., Amiri, S., & Cashmore, M. (2023). Value Detection Rate: A Performance Metric for Payments Fraud Detection. *FinPlan 2023: 4th Workshop on Planning and Scheduling for Financial Services (ICAPS workshop)*. [https://icaps23.icaps-conference.org/papers/finplan/FinPlan23_paper_2.pdf](https://icaps23.icaps-conference.org/papers/finplan/FinPlan23_paper_2.pdf). `[Peer-reviewed workshop — ICAPS FinPlan]`

**Problem/method.** Academic fraud metrics such as precision@k ignore the monetary value of prevented fraud. The paper formalizes Value Detection Rate (VDR), shows it is a consistent asymptotically unbiased estimator of a probabilistic query for iid transactions, and compares VDR-guided threshold policies with P@k-guided policies on two public fraud datasets.

**Finding.** VDR-guided policies produce smaller financial losses than P@k-guided policies, and the VDR estimate converges with practical sample sizes.

**Limitation.** Workshop paper; assumes iid transactions and observed fraud amounts; ignores delayed, censored, and selectively reported labels; evaluates fixed threshold policies rather than learned or adaptive policies.

**Evidence thinness.** No reviewed fraud paper evaluates a policy or intervention with a counterfactual design. The closest are cost-sensitive PU learning (Ortega Vázquez et al., 2022), value-based thresholding (Dervovic et al., 2023), and delayed-label alerting (Dal Pozzolo et al., 2015). Alert-triage work typically optimizes ranking or queue efficiency, not the value of the intervention; human-in-the-loop review is usually treated as an operational constraint rather than as part of the policy being evaluated.

---

# Gap analysis

## What is established

- **Selective labeling biases both training and evaluation.** The observed outcome is generated by the decision policy; naive held-out evaluation on labeled cases is not an evaluation of the policy (Lakkaraju et al., 2017; Kleinberg et al., 2018).
- **Reject inference is a missing-data problem with assumption-dependent gains.** Joint selection models can correct bias in principle (Boyes et al., 1989), but empirical gains in credit scoring are small and method-dependent (Crook & Banasik, 2004; Ehrhardt et al., 2021). Newer evaluation-side and self-labeling methods report larger gains, but require an unbiased validation sample or strong pseudo-label assumptions (Kozodoi et al., 2025).
- **PU learning is identifiable under SCAR with a known/estimable class prior.** Unbiased risk estimators are consistent (Elkan & Noto, 2008; du Plessis et al., 2014; Bekker & Davis, 2020). Calibration is not robust: under an audit-style nondetection model, a common nondetection rate affects calibration but not ranking (Bourazas et al., 2026).
- **Delay must be modeled, and investigator feedback is not the same as a delayed label.** Treating censored cases as negatives biases learning (Chapelle, 2014); separating immediate investigator feedback from delayed customer-reported labels improves alert precision in card fraud (Dal Pozzolo et al., 2015).
- **Feedback loops can be runaway and can make metrics misleading.** Enforcement generates the data that justifies more enforcement (Ensign et al., 2018); retraining converges to performative stability, not necessarily welfare optimality (Perdomo et al., 2020); accuracy can improve while rejection quality collapses (Scarone & Baeza-Yates, 2026).
- **Small exploration can diagnose selection bias.** Scarone and Baeza-Yates (2026) find 2–5% exploration sufficient in credit; this is the closest empirical evidence for audit arms, but it is not fraud.
- **OPE is consistent under positivity and unconfoundedness.** IPS, SNIPS, DR, and cross-fitted DML are well understood (Dudík et al., 2011; Swaminathan & Joachims, 2015; Chernozhukov et al., 2018), and positivity diagnostics are available (Petersen et al., 2012).
- **Unobserved confounding is a first-order threat.** Even small per-decision confounding can heavily bias OPE; worst-case bounds are available, especially when confounding enters through one human screening decision (Namkoong et al., 2020).
- **Fraud evaluation is mostly classifier-centric.** Cost-sensitive PU learning and value-based thresholding are the closest exceptions (Ortega Vázquez et al., 2022; Dervovic et al., 2023).

## What is contested

- **Whether reject inference improves out-of-sample performance.** Crook and Banasik (2004) and Ehrhardt et al. (2021) find little or no reliable gain; Kozodoi et al. (2025) report gains under a bias-aware training and evaluation framework. The disagreement is partly about the evaluation protocol: without an unbiased holdout, a "gain" may be an artifact of the correction.
- **Whether selective labels can be evaluated without counterfactual assumptions.** Lakkaraju et al. (2017) argue for contraction and relative comparisons; the econometric tradition uses selection models; the OPE tradition uses propensity weighting. These answer different questions and rely on different assumptions. No consensus method exists for a brand-new policy with no overlap.
- **Whether exploration is affordable in fraud.** The credit evidence (Scarone & Baeza-Yates, 2026) suggests 2–5% is enough to diagnose the loop. Fraud exploration has direct losses, customer friction, and regulatory exposure; no fraud-specific cost-benefit estimate was found.
- **Whether PU calibration is achievable in fraud.** Some PU work reports calibrated probabilities under SCAR; Bourazas et al. (2026) show calibration is not identified without an anchor or known nondetection rate. Ranking may be robust while the probability level is not.
- **Whether delayed-label corrections improve decisions or only prediction.** Chapelle (2014), Dal Pozzolo et al. (2015), and Vernade et al. (2017) evaluate prediction or regret, not the realized cost of a deployed fraud policy.

## What is missing for fraud policy evaluation

1. **No peer-reviewed fraud-specific OPE application.** The searches found no study that estimates the value of a counterfactual fraud policy from logged decisions with estimated propensities, overlap diagnostics, and sensitivity analysis. Namkoong et al. (2020) uses fraud screening as a motivating example, not an application. This is an absence-of-evidence claim, not proof of nonexistence.
2. **No joint treatment of selective labels, delayed/censored labels, and feedback loops.** The selective-label literature handles policy-induced missingness; the delayed-feedback literature handles censoring; the feedback-loop literature handles performativity. Fraud needs all three at once.
3. **No empirical characterization of fraud label delay and censoring by channel, issuer, and fraud type.** How long do chargebacks, disputes, and investigation outcomes take? What fraction is never observed? How does the observation window interact with the policy threshold? These are prerequisites for any credible delay model.
4. **No audit-arm/exploration design for fraud operations.** There is no study of how to allocate a limited review/approval budget to exploration so that policy value is identifiable, nor of the cost of doing so. The credit result (2–5%) is a hypothesis, not a fraud estimate.
5. **No benchmark with known counterfactual policy outcomes for fraud.** BAF has injected bias and temporal dynamics, but not policy-induced label selection, delayed labels, or counterfactual outcomes for blocked cases. A simulator would need to model the policy, the label-arrival process, and the fraudster response.
6. **No evaluation of human-in-the-loop review as a policy.** Reviewer capacity, queueing, disagreement, and escalation are usually treated as operations constraints, not as part of the decision policy being evaluated.
7. **No decision-theoretic metric that accounts for delayed realization and censoring.** VDR is a step forward but assumes iid transactions and observed fraud amounts; it does not handle late, missing, or corrupted labels.
8. **No sensitivity analysis for unobserved confounding in fraud OPE.** Generic bounds exist (Namkoong et al., 2020), but no fraud-specific calibration of how much confounding is plausible, or how wide the bounds become at realistic review volumes.

## Which assumptions are unrealistic in industry

| Assumption | Why it fails in fraud | Evidence / source |
|---|---|---|
| **SCAR**: labeled positives are a random sample of all positives | Investigators select alerts using risk scores and suspicion; labeled fraud is enriched for obvious cases. Fraudsters who avoid detection are never labeled. | Elkan & Noto (2008) state the assumption; Ortega Vázquez et al. (2022) model hidden fraud positives; Bourazas et al. (2026) model audit selection. |
| **MAR / ignorability**: missingness depends only on observed features | Approval and review decisions use unlogged signals: device reputation, caller behavior, documents, investigator intuition, watchlists. | Namkoong et al. (2020) explicitly models human fraud screening as a source of unobserved confounding. |
| **Positivity / overlap**: every case has non-zero probability of each action | High-risk cases are almost never approved, so there is no logged outcome for "approve this case." A target policy that approves more cases has no support. | Petersen et al. (2012); Namkoong et al. (2020). This is the binding identification problem, not a modeling detail. |
| **Known delay distribution** | Chargeback and dispute lags vary by issuer, card network, channel, fraud type, and observation window; scams may never be reported. The delay is not a fixed distribution. | Chapelle (2014) and Vernade et al. (2017) assume a delay model; Dhama (2026) treats delay as one of several impairments. |
| **Labels are eventually observed** | Most fraud is unreported; chargebacks are a biased subset; "no complaint" is not "legitimate." Blocked transactions have no outcome at all. | Dhama (2026): delayed, censored, corrupted, and counterfactually missing feedback. |
| **Stable, known cost matrix** | Costs depend on amount, customer lifetime value, regulatory liability, remediation, false-positive friction, and reputation. They are neither stable nor common across cases. | Ortega Vázquez et al. (2022) uses instance-dependent costs; Dervovic et al. (2023) values prevented fraud in monetary terms. |
| **No interference / iid transactions** | Fraud is adversarial and networked; one decision affects attacker behavior and future labels. Transactions are clustered by device, account, and campaign. | Ensign et al. (2018) and Perdomo et al. (2020) on feedback; Dhama (2026) on ecosystem heterogeneity. |
| **Stationarity** | Fraud waves, seasonality, new attack vectors, and policy changes shift the distribution. Cross-fitting and OPE guarantees assume a stable data-generating process. | Chernozhukov et al. (2018) state regularity conditions; Dal Pozzolo et al. (2015) address concept drift. |
| **Human decisions are logged accurately** | Reviewer actions, reasons, and overrides are noisy, incomplete, and sometimes politically constrained. The human policy is not a clean propensity model. | Namkoong et al. (2020); Lakkaraju et al. (2017) on unobservables in human decisions. |
| **Exploration is free or low-cost** | Approving a fraction of high-risk cases to learn their outcomes causes direct fraud losses and customer harm; in some jurisdictions it may conflict with fraud-prevention duties. | Scarone & Baeza-Yates (2026) estimate near-zero cost in credit, but fraud has different cost structure and no equivalent study. |

## Strongest evidence for the premise

1. **Selective labels are a real, measurable problem, not a hypothetical.** Ignoring the decision policy biases both training and evaluation, and the bias can be demonstrated on real data (Lakkaraju et al., 2017; Kleinberg et al., 2018).
2. **The problem is tractable under explicit assumptions.** Joint selection models can correct approval bias in principle (Boyes et al., 1989), and evaluation-side correction can recover business value when an unbiased validation sample exists (Kozodoi et al., 2025).
3. **PU learning provides a principled likelihood/risk framework for hidden positives.** It is identifiable under SCAR, has consistent risk estimators, and can improve ranking even when calibration is hard (Elkan & Noto, 2008; du Plessis et al., 2014; Bourazas et al., 2026).
4. **Delay is modelable and worth modeling.** Explicit delay models improve prediction (Chapelle, 2014), delay-aware bandits have regret guarantees (Vernade et al., 2017), and separating investigator feedback from delayed labels improves fraud alert precision (Dal Pozzolo et al., 2015).
5. **OPE supplies the right estimand and a menu of estimators.** Even when point identification fails, worst-case bounds and positivity diagnostics are available (Dudík et al., 2011; Swaminathan & Joachims, 2015; Namkoong et al., 2020; Petersen et al., 2012).
6. **Small exploration can be cheap.** The credit evidence suggests 2–5% exploration is enough to diagnose a feedback loop (Scarone & Baeza-Yates, 2026), which gives a plausible template for a fraud audit arm if the direct fraud cost can be bounded.
7. **Fraud has a natural value metric.** Prevented fraud has a monetary value, so a decision-theoretic objective is meaningful and measurable in principle (Dervovic et al., 2023; Ortega Vázquez et al., 2022).

## Strongest evidence against the project premise

The premise is that a fraud decision policy can be evaluated from logged data when the current policy selects which cases are labeled and labels arrive late. The evidence against taking this as tractable with existing methods:

1. **Positivity failure is an identification failure, not a modeling inconvenience.** If the logging policy assigns near-zero probability to approving the high-risk cases that the target policy would approve, the target policy's value is not identified from logged data. No amount of IPW, DR, or cross-fitting fixes this. The only remedies are assumptions, bounds, or exploration (Petersen et al., 2012; Namkoong et al., 2020).
2. **PU calibration is not identified under realistic fraud selection.** SCAR is false when investigators target suspicious cases. Under an audit-style nondetection model, ranking may survive while calibration is not identified (Bourazas et al., 2026); under SAR, identification weakens further. A cost-sensitive policy that needs `P(fraud)` at a threshold, especially with amount-dependent costs, cannot rely on ranking alone.
3. **Reject inference's empirical track record is weak.** The classic literature finds little or no out-of-sample gain and warns that augmentation can hurt (Crook & Banasik, 2004; Ehrhardt et al., 2021). A project that assumes "correcting selection improves decisions" is assuming the conclusion.
4. **Delayed/censored/corrupted feedback imposes an information floor.** Dhama (2026) argues the impairments enter multiplicatively into the learning rate; better reporting and less censorship can matter more than a better model. If the data have a low ceiling, the project may measure the ceiling rather than the policy.
5. **The evaluation target is non-stationary.** Feedback loops mean the policy changes the label-generating process (Ensign et al., 2018; Perdomo et al., 2020; Scarone & Baeza-Yates, 2026). An offline estimate of a policy that looks better may degrade the process that produces future labels.
6. **There is no direct fraud precedent.** The closest empirical evidence is credit (reject inference, exploration) and predictive policing (feedback loops). Fraud-specific evidence is thin: no peer-reviewed fraud-specific OPE application, no audit-arm experiment, no benchmark with counterfactual policy outcomes. The project would be a methods contribution validated on semi-synthetic data, not an empirical evaluation of a real fraud policy.

## Where the novelty is

A defensible contribution is not "we correct selective labels and improve fraud detection." It is one or more of:

1. **An identification framework for fraud policy value under joint selective and delayed labeling.** Define the observed-label mechanism as a function of (a) the logging policy's action probabilities, (b) the delay distribution, (c) the censoring window, and (d) the reporting/corruption process. Derive which combinations of assumptions identify the target policy's value, which only bound it, and which are hopeless. This is a genuine gap: no source found treats all four jointly.
2. **A label-arrival-aware OPE estimator.** Combine propensity weights for policy selection with delay/censoring weights (or a survival model) and a doubly robust outcome model; cross-fit for inference; report sensitivity bounds for unobserved confounding. The estimator is new in the fraud setting even if each component is standard.
3. **Audit-arm design under capacity and cost constraints.** Extend the credit exploration result (Scarone & Baeza-Yates, 2026) to fraud: choose which cases to explore, at what rate, and with what decision rule, to maximize identification of policy value per unit of fraud loss and review capacity. This is a decision-theoretic optimization, not a fixed 2–5% rule.
4. **An empirical delay/censoring characterization.** Use BAF or a partner dataset to measure how policy-induced selection shifts calibration and ranking as a function of the observation window. Even a careful simulation with realistic delay distributions would be useful, provided it is labeled as a simulation.
5. **A decision-theoretic metric for delayed, censored fraud costs.** Extend VDR (Dervovic et al., 2023) to expected cost with delayed realization and censoring, and report regret bounds rather than point estimates.
6. **A well-identified negative result.** Show when correction is not worth it, how wide the bounds are, and what minimum exploration would be needed to identify the policy. A credible "you cannot know this from logged data alone" result is more valuable than a fragile point estimate.

## Defensible framing and kill criteria

**Framing.** "We characterize when fraud policy value is identifiable from logged, selectively labeled, delayed data; we propose a label-arrival-aware estimator with sensitivity bounds; we quantify the value of small audit arms; we stress-test on BAF and a semi-synthetic policy-feedback simulator." The policy is the object; the classifier is an input; the backtest is evidence about identification, not just accuracy.

**Kill criteria.**
- If, on the available data, the target policy has no overlap with the logging policy for the cases that drive cost, stop claiming point estimates; report bounds or redesign with exploration.
- If the observation window truncates a large share of labels and the delay distribution is not estimable, do not claim calibration; restrict to ranking or a sensitivity analysis.
- If the audit-arm cost exceeds the expected value of the information it produces, the policy question is not worth answering with exploration; say so.
- If the only available dataset is BAF, label every result as semi-synthetic and do not generalize to a live fraud operation.

## Search limitations

- This is a targeted review, not a systematic review. No PRISMA protocol, no exhaustive snowballing, no meta-analysis.
- Semantic Scholar was rate-limited and Crossref intermittently returned malformed responses; OpenAlex, arXiv, and the proceedings pages were the primary metadata sources. Some publisher pages blocked automated access.
- Boyes et al. (1989), Crook and Banasik (2004), Ehrhardt et al. (2021), and Scarone and Baeza-Yates (2026) were summarized from abstracts and publicly available working-paper versions where the full text was paywalled. The qualitative claims are supported, but page-level details were not independently checked.
- "No fraud-specific OPE application found" is an absence-of-evidence claim based on the searches described. Industry papers, internal bank research, and non-English sources may exist and would not have surfaced.
- The Dhama (2026) paper is a preprint and theory-first; its bound is not empirically validated. It is used here to frame the problem, not to establish a fact about a specific payment network.
- The Scarone and Baeza-Yates (2026) chapter is recent and not yet widely replicated; the 2–5% exploration result should be treated as a hypothesis for fraud, not a transferred finding.
- BAF is synthetic/semi-synthetic; results on it do not establish real-world policy value.
