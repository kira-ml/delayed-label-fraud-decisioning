# Philippine financial-regulation evidence bearing on fraud model/policy evaluation, calibration, audit, logging, and label timelines

**Scope:** Philippines, 2023–2026. Primary law and regulation first; reputable news used only to
locate primary documents or to report regulator-supplied statistics that are not published in
machine-readable form. Every figure below is attributed. Where a number could not be confirmed,
it is listed in **Open questions** rather than estimated.

**Method note / known limitation:** `bsp.gov.ph` returns HTTP 403 to direct programmatic
downloads (verified 19 Nov 2026), and the PDF fetcher rejects `application/pdf`. Primary BSP
text below was therefore obtained through search-engine extraction of the BSP PDFs themselves
(the extraction returns verbatim circular text, not summaries) and through `lawphil.net` for
statutes. Where I quote a BSP provision, the quote is from the BSP PDF; where I could not
retrieve a provision, I say so. One draft-vs-final distinction matters and is flagged
explicitly (the ADTR weekly reporting draft vs the final monthly THF report).

---

## 1. BSP Circular No. 1213 (2025) — Fraud Management Systems, calibration, audit, holds, logging

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| Circular 1213 implements the IT-risk portion of AFASA s.6 | Subject: "Amendments to Regulations on Information Technology Risk Management to Implement Section 6 of the Anti-Financial Account Scamming Act (AFASA)". Approved by Monetary Board Resolution No. 521 dated 22 May 2025; amends MORB s.148 and App. 126, MORNBFI ss.147-Q/145-S/142-P/126-N and Apps. Q-79/S-11/P-9/N-15, and MORPS s.201, Glossary, and App. 201-1. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | MB res. 22 May 2025; published 10 Jun 2025; effective 25 Jun 2025 | Primary | The FMS obligation is statutory-rooted, not supervisory preference. A research project about FMS evaluation sits inside a legal mandate. |
| "FMS" has a binding legal definition tied to real time and blocking | "Fraud Management Systems (FMS) shall refer to a comprehensive set of automated and real-time monitoring and detection systems to identify and block disputed, suspicious, or other similar online transactions." Also inserted verbatim into the MORPS Glossary (s.3 of the Circular) and defined in RA 12010 s.3(e). | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | "Real-time" and "block" are in the definition. A policy that only scores offline does not satisfy the defined object. Evaluation must therefore respect online latency and the block/hold action set. |
| 1213 creates a **two-tier** obligation, with a bright-line size threshold | All BSFIs must "Implement automated and real-time fraud monitoring and detection systems to identify and block disputed, suspicious, or fraudulent online transactions." Separately: "BSFIs engaged in complex electronic products and services and handling high aggregate values of online transactions must adopt a robust Fraud Management System (FMS)…". "complex electronic products and services" = advanced EPFS under ss.701/701-Q/401-S/114-P/401-N/404-T; "high aggregate values" = "average monthly network value of transactions of at least Seventy Five Million Pesos (Php 75,000,000.00) for the last six (6) months." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | The PHP 75M/month test is the only published, citable scoping number for "who must have a serious FMS". Note: the text says "and", so whether both conditions must be met is not resolved on the face of the circular — flag, do not assert. |
| Five **mandatory** FMS rule families are enumerated | "covered BSFIs shall implement all of the following essential fraud rules and mechanisms: (i) Transaction velocity checks or thresholds… (ii) Mobile device and account information changes… (iii) Geolocation monitoring… (iv) Blacklist screening… and (v) Behavioral Anomalies. Detecting deviations from a user's typical behavior… This also includes deviations in collective transactional behavior such as the execution of multiple fund transfers with few or same recipients, or patterns of numerous transactions indicating concentration to very few recipients with no business purpose." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | The regulator already names collective/network behaviour (many-to-few) as a required signal — i.e. mule-network detection is mandated, not speculative. Good local hook for graph/aggregate features. |
| ML is explicitly endorsed as one of the required technology families | "BSFIs shall leverage a combination of rule-based approaches, machine learning algorithms, and other technologies to adapt to evolving fraud tactics." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Using ML in the FMS is regulator-sanctioned. The project is not fighting the supervisor's model risk appetite. |
| **Calibration, stress testing, and independent review/audit are mandatory, and named** | "constant calibration of the FMS shall be enforced through continuous data analysis, risk assessments, adaptive rule adjustments, machine learning refinements, regular stress testing, independent review and audits, and proactive monitoring of fraud patterns, among others." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | This is the single strongest regulatory hook for the project: "constant calibration" and "independent review and audits" *require* an evaluation method, and the circular does not prescribe one. |
| Detection is a **legal ground** for holding funds, and the hold workflow must be documented | "Detection through FMS is one of the grounds for BSFIs to temporarily hold funds subject of a disputed transaction and initiate a coordinated verification process." Policies must cover "(i) Thresholds, parameters, and workflow in the FMS that would trigger the temporary holding of funds; (ii) Actions to be taken when funds are temporarily held, including additional verification and/or authorization protocols, confirmation procedures, and other investigation procedures to assess veracity of the FMS trigger; and (iii) Temporary holding of funds… as required under Sections 7 and 8 of the AFASA, Industry Protocol, and Bangko Sentral issuances…" | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | The action space is legally `approve / hold+verify / block / step-up / notify`, not `approve / reject`. And the FMS threshold *is* the policy parameter that a calibration exercise is supposed to tune. This is the operational object of the research. |
| FMS alert investigation is mandated — creating a label stream | Policies must include "investigation procedures to assess veracity of the FMS trigger". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Every FMS trigger generates an investigated outcome ⇒ a (selectively sampled, delayed) label. This is exactly the "labels exist only for audited cases" structure the project assumes. |
| Logging is mandated with 11 minimum fields and ≥5-year retention | "BSFIs must collect relevant transaction logs, protect them against unauthorized manipulation, and retain them with adequate back-up for a period of at least five (5) years…" Minimum fields: "(i) Name and account number of sender/s; (ii) Date and time of transaction/s; (iii) Transaction amount and currency; (iv) Name of receiving financial institution/s; (v) Name and account number of recipient/s; (vi) Unique transaction reference…; (vii) Mode of payment instruction…; (viii) Mode of transaction authentication…; (ix) Non-financial information…; (x) Transaction channel…; and (xi) Network, hardware, and software information (e.g. device fingerprint, device details, IP address, and/or browser information)." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | A logging schema has a **regulatory floor**. Note what is *absent*: no requirement to log the decision taken, the score, the propensity, or the label/review outcome. That absence is the gap a "policy evaluation logging protocol" fills. |
| 24-hour Transaction Pause Period after key account changes | "(i) Implementation of a 24-hour Transaction Pause Period (TPP) after applying key account changes… updates to mobile number, email address, and registered/authenticated device… BSFIs may opt to shorten the TPP or implement transaction restrictions/limits during the TPP, provided that strong authentication mechanisms are in place…" | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | A mandated, time-boxed restriction creates a clean natural experiment / regression-discontinuity and a genuine label delay of ≥24h for affected accounts. |
| OTP-by-SMS is to be limited; strong authentication enumerated | "Limitation on the use of interceptable authentication mechanism (e.g. One-Time Pins [OTPs] via SMS and email)… BSFIs should limit the use of authentication mechanisms that can be shared to, or intercepted by, third parties unrelated to the transaction." Strong options: biometric, behavioural biometrics, passwordless/FIDO, adaptive authentication. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Shifts fraud loss toward social-engineering/authorised-push-payment types where the *customer report*, not the authentication log, is the label. Reinforces the delayed/selective-label premise. |
| Customer-facing controls: kill switch, money lock, customisable limits, notifications | Requires a "kill switch", permission revocation, a "money lock" feature, and "Customizable transaction limits"; "Real-time notification should be sent through secure channels"; notifications must include recipient identity, amount and currency, date/time, type, reference, device/browser info. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | These are *interventions* whose value is unmeasured. Notification/kill-switch efficacy is an evaluation question the regulation creates but does not answer. |
| Clearing Switch Operators must also run an FMS | "CSOs of ACHs shall implement an FMS for monitoring and flagging suspicious and fraudulent transactions… for retail ACH operations". Repeated in MORB App. 126 and MORPS App. 201-1. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Industry-level (InstaPay/PESONet) monitoring exists, so cross-institution label sharing is at least architecturally contemplated. |
| Compliance deadline was 25 June 2026 | "BSFIs shall comply with the standards provided in this Circular within one (1) year from its effective date." Effective 15 calendar days after publication; BSP/industry sources place effectivity at 25 June 2025, i.e. compliance by 25 June 2026. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf ; https://baiphil.org/product/intricacies-of-afasa-and-its-implementing-circulars-explained/ ; https://www.gmanetwork.com/news/money/economy/949128/financial-institutions-given-until-june-2026-to-boost-fraud-management-systems/story/ | 10 Jun 2025 / 11 Jun 2025 | Primary + secondary | As of Nov 2026 the deadline has passed. FMS calibration/audit is now a live compliance obligation, not a forthcoming one. This strengthens the "why now" argument. |
| 1213 **supersedes but does not originate** the FMS requirement | Circular 1140 (14 March 2022) already required BSFIs to "Implement automated and real-time fraud monitoring and detection systems…" and that "As fraud and cyber threats evolve, the FMS should be constantly calibrated…". 1213 makes it AFASA-linked and adds the enumerated rule families, the hold workflow, logging retention, and the 5-year/11-field data floor. | https://www.bsp.gov.ph/Regulations/Issuances/2022/1140.pdf | 14 Mar 2022 | Primary | Calibration is a ~4-year-old expectation. The project is not inventing a requirement, and there is a plausible "expectation existed, method did not" gap. |

### Inferences (Section 1)
- The regulator mandates the *behaviour* of a fraud system (real-time, calibrated, stress-tested,
  independently reviewed, logged for 5 years) but says nothing about *how* to estimate whether a
  changed policy is better. That is the empty slot the project can occupy without competing with
  the regulator.
- `hold + coordinated verification` is a first-class, legally recognised action. Any policy
  evaluation that models only approve/block is mis-specified relative to the regulation.
- The 11 mandated log fields contain no decision, score, threshold, or outcome field. A team that
  satisfies 1213's logging rule still cannot evaluate its own policy. This is a concrete,
  citable, and non-obvious gap.

---

## 2. BSP Circulars 1214 and 1215, and other 2024–2026 AFASA issuances

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| 1214 exists: BSP's power to inquire into accounts | "Rules of Procedure on the Conduct of Inquiry into Financial Accounts and Sharing of Financial Account Information by the Bangko Sentral ng Pilipinas pursuant to Sections 12, 13, and 14 of Republic Act No. 12010". Approved by MB Resolution No. 522 dated 22 May 2025. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1214.pdf | 22 May 2025 (MB); effective 25 Jun 2025 | Primary | Establishes the state-side investigation track that runs parallel to the institution's FMS. |
| 1214 suspends bank secrecy and the Data Privacy Act for accounts under inquiry | "SECTION 3. INAPPLICABILITY OF LAWS ON SECRECY OF DEPOSITS AND DATA PRIVACY. … The provisions of Republic Act No. 1405…; Republic Act No. 6426…; Republic Act No. 8367…; and Republic Act No. 10173, or the Data Privacy Act of 2012, shall not apply to any Financial Account subject of BSP's investigation and inquiry." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1214.pdf | 25 Jun 2025 | Primary | Privacy is not an absolute bar to using fraud case data for investigation or research-adjacent analysis *within* a BSP inquiry. But this carve-out is for BSP, not for the institution's model development. Do not over-read it. |
| 1214 requires audit trails in any information-sharing arrangement | Information Sharing Agreement must contain the Competent Authority's policies on "…v. Access controls and authorization; vi. Audit trails; vii. Data integrity and validation; viii. Data transfer and transmission security…" | https://www.bsp.gov.ph/Regulations/Issuances/2025/1214.pdf | 25 Jun 2025 | Primary | Audit-trail expectations are consistent across BSP instruments; useful supporting citation for a logging/lineage component. |
| 1214 requires an under-oath, documented request and a Return | Request "must be in writing, under oath" with purpose, account description, prohibited act, scope of transactions, whether the victim reported to the institution "and the actions taken by such Institution"; the institution submits a "Return on the Inquiry Order". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1214.pdf | 25 Jun 2025 | Primary | Institutions must be able to reconstruct, per case, what they did and when. Case-level auditability is a legal requirement, not a nicety. |
| 1215 exists: temporary holding + coordinated verification | "Regulations on the Temporary Holding of Funds Subject of Disputed Transactions and Coordinated Verification Process to implement Sections 7 to 11 of Republic Act (R.A.) No. 12010". MB Resolution No. 523 dated 22 May 2025. Creates MORB/MORNBFI/MORPS s.1006/1006-Q/1105 and Apps. 160/Q-104/1105-1, 161/Q-105/1105-2, 162/Q-106/1105-3. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 22 May 2025 (MB); signed 30 May 2025; effective 25 Jun 2025 | Primary | The hold power is now operationalised with hard clocks — this is the source of the label delay. |
| Hold is capped at 30 calendar days, court can extend | "BSIs shall have the authority to temporarily hold disputed funds for a period of not more than thirty (30) calendar days, inclusive of the initial and extended holding periods… may be further extended only by a court of competent jurisdiction." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | A held transaction's true label can be unresolved for up to a month. Delayed labels are structural, not incidental. |
| Initial hold is 5 calendar days; verification runs 30, or 60 if no funds were held | "If the disputed funds were transferred to a beneficiary account owner within the same BSI, initially hold the disputed funds for not more than five (5) calendar days." Cross-institution: transmit an initial holding request "to hold the disputed funds for not more than five (5) calendar days from receipt thereof." Verification: "(1) If funds were successfully held: Within the thirty (30) calendar day temporary holding period… (2) If no funds were held: Within thirty (30) calendar days… may be extended, provided that the total period does not exceed sixty (60) calendar days." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | Gives a *citable* label-lag distribution: 5 days → 30 days → 60 days. This is the concrete parameterisation the simulation needs, instead of an invented delay. |
| Only three triggers are lawful | "a. Complaint-initiated holding… b. FMS-initiated holding – an OFI or RFI's FMS finding… c. Request-initiated holding – an initial holding request from an OFI to an RFI or subsequent-RFI." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | **Critical for the audit-arm question.** A hold with no complaint, no FMS finding, and no inter-bank request has no lawful trigger. Random *holds* are therefore constrained (see §7). |
| Timeliness is measured from logged trigger receipt | "BSIs shall keep logs of the actual date and time of receipt of any of the foregoing triggers. These logs shall be used as basis to determine timely compliance by BSIs of their obligations under this Section and liabilities for failure to temporarily hold disputed funds or improper holding of disputed funds, among others." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | Timestamped trigger→action→release logs are legally required. An evaluation dataset keyed on those timestamps is buildable from mandated data. |
| Holding without following procedure is itself a violation | "A fund shall be considered improperly held if the BSI holding the disputed funds fails to comply with the procedures and requirements prescribed under this Section." Plus "Liability for Failure to Temporarily Hold Funds… shall be liable for loss or damage arising from such failure, including the restitution of the disputed funds". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | Both false negatives (failure to hold) and false positives (improper holding) carry liability. This is a genuine asymmetric-cost decision problem, which is what a policy-value framework should model. |
| Safe harbour for holding in good faith | "Safe Harbor Provision. No administrative, criminal, or civil liability shall be imposed against a BSI or its directors, trustees, officers, and employees for holding funds subject of a disputed transaction when done in accordance with this Section." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | Reduces the downside of a hold made under policy. Supports treating `hold` as a legitimate experimental action — *within* the three triggers. |
| Institutions must file a monthly held-funds report | "Report on Temporarily Held Funds (THF) | Monthly | Every 15th of the month, covering data from the previous reference month", submitted to `AFASAReport@bsp.gov.ph`; plus an "Annual Notarized Certification (Temporary Holding)" within 30 calendar days from year-end. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | A regulator-collected, standardised, per-case hold dataset now exists (case reference, trigger type, hold/release timestamps, amount, status). Nobody outside BSP sees it — but its existence proves the operational data model. |
| The *final* THF report is monthly; a *draft* had proposed weekly ADTR | Exposure draft: "The notification shall be called AFASA Disputed Transaction Report (ADTR)… submit the ADTR on or before 06:00 P.M. every Monday… cover all funds subject of a Disputed Transaction from the last seven (7) days". Final Circular 1215 instead specifies a monthly "Report on Temporarily Held Funds". | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Exposure-Draft_Regulations-on-the-Temporary-Holding-of-Funds-Subject-of-a-Disputed-Transaction-and-Coordinated-Verification-Process.pdf ; https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | Draft 2025; final 25 Jun 2025 | Primary | **Do not cite the ADTR/weekly reporting as current law.** It was a draft. This is a trap for a literature review that quotes the exposure draft. |
| Industry protocol must be operational within one year | "The industry protocol must be fully operational within one (1) year from the effectivity of this Circular." Protocol must include "a secure, real-time or near-real-time, automated system for tracing disputed transactions, with capability to generate and record a visible disputed transaction chain, trigger the temporary holding of disputed funds, and induce timely alerts for involved BSIs". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | By ~25 Jun 2026 there should be a cross-bank disputed-transaction chain in production. That is a large, concrete change in the label-generating process. Worth an open question on whether it actually launched. |
| Three circulars, not two, implement AFASA; plus a memorandum | Industry summary lists 1213 (IT risk/FMS), 1214 (inquiry and information sharing), 1215 (temporary holding), all effective 25 June 2025. Separately, BSP Memorandum M-2024-030 (24 Sep 2024) re-issued the Circular 1160 fraud provisions and reminded BSIs that RA 12010 "took effect on 13 August 2024". | https://baiphil.org/product/intricacies-of-afasa-and-its-implementing-circulars-explained/ ; https://www.bsp.gov.ph/Regulations/Issuances/2024/M-2024-030.pdf ; https://www.mb.com.ph/2024/10/7/article-2747 | 24 Sep 2024 | Primary (M-2024-030) + secondary (BAIPHIL) | Confirms the AFASA implementing set is exactly 1213/1214/1215. No 1216+ AFASA circular surfaced in searches. |

### Inferences (Section 2)
- 1214 and 1215 are real, and they matter more to the *label* problem than 1213 does: 1215 sets
  the clocks (5/30/60 days) and the trigger taxonomy that determine when a fraud outcome becomes
  observable.
- 1215's three-trigger rule is the sharpest regulatory constraint on experimental design found in
  this research (see §7).

---

## 3. RA 12010 (AFASA) and its IRR

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| AFASA is in force | "REPUBLIC ACT NO. 12010, July 20, 2024 — AN ACT DEFINING AND PENALIZING FINANCIAL ACCOUNT SCAMMING AND OTHER OFFENSES…" Approved 20 July 2024; per BSP, "took effect on 13 August 2024". | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html ; https://www.bsp.gov.ph/Regulations/Issuances/2024/M-2024-030.pdf | 20 Jul 2024 / 13 Aug 2024 | Primary | Legal basis for everything above. |
| AFASA defines FMS in statute | "s.3(e) Fraud Management Systems (FMS) refer to a comprehensive set of automated and real-time monitoring and detection systems to identify and block disputed, suspicious, or other online transactions". | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Real-time + block are statutory, not just regulatory. |
| Money muling is criminalised with an enumerated act list | "s.4(a) Money Muling Activities. — A person performing any of the followings acts for the purpose of obtaining, receiving, depositing, transferring, or withdrawing proceeds that are known to be derived from crimes, offenses, or social engineering schemes shall be considered as a money mule: (1) Using, borrowing or allowing the use of a Financial Account; (2) Opening a Financial Account under a fictitious name or using the identity or identification documents of another; (3) Buying or renting a Financial Account; (4) Selling or lending a Financial Account; or (5) Recruiting, enlisting, contracting, hiring, utilizing, or inducing any person…" | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Gives a precise, citable definition of the positive class for any mule-detection framing. Note the mental element is "known to be derived from" — which is *not* directly observable in logs. |
| Social engineering schemes defined | "s.4(b) … a person who obtains sensitive identifying information of another person, through deception or fraud, resulting in unauthorized access and control over the person's Financial Account, by… (1) Misrepresenting oneself as acting on behalf of an Institution… or (2) Using electronic communications to obtain another person's sensitive identifying information." | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | The scam class is defined by *pre-transaction deception*, which the payment log never observes. This is a hard, structural label-identification problem — good material for a problem statement. |
| Economic sabotage escalator | "s.4(c) … when committed… (1) By a group of three (3) or more persons conspiring…; (2) Against three (3) or more persons…; (3) Using a mass mailer; or (4) Through human trafficking." "Mass mailer" = sending to "fifty (50) or more recipients". | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Group/scale thresholds again imply network-level, not transaction-level, detection. |
| Institutional duty, and a compliance-based liability shield | "s.6 … Institutions shall ensure that access to their clients' Financial Account is protected by adequate risk management systems and controls such as MFAs, FMS, and other Account Owner enrollment and verification processes: Provided, That such risk management systems and controls are proportionate… Institutions that are determined by the BSP to be compliant… shall not be liable for any loss or damage arising from the offenses under Sections 4 and 5… Institutions shall be liable for restitution of funds… for failure to employ adequate risk management systems and controls, or failure to exercise the highest degree of diligence… Conviction shall not be a prerequisite to the restitution of funds." | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | **The economic engine of the whole problem.** Liability attaches to *inadequate controls*, and restitution needs no conviction. That is a direct financial incentive to be able to demonstrate, with evidence, that a control is adequate — i.e. to evaluate it. |
| Disputed-transaction definition, and hold authority | "s.7 … within the period prescribed by the BSP, which shall not exceed thirty (30) calendar days… Provided, That Institutions shall promptly notify the BSP whenever it temporarily holds the funds… A transaction shall be considered disputed if the Institution… has reasonable ground to believe that such transaction appears to be: (a) Unusual; (b) Without clear economic purpose; (c) From an unknown or illegal source, or unlawful activity; or (d) Facilitated through social engineering schemes. Where such belief arises from a finding under its own FMS, the Institution shall perform acts as may be legally warranted to preserve the integrity of the Financial Account." | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Four substantive grounds, all judgement-laden. "Reasonable ground" is the legal standard the FMS threshold is implicitly setting. |
| Coordinated verification overrides secrecy and privacy laws | "s.8 … the Institutions and Account Owners involved shall initiate a coordinated verification process… regardless of whether the funds remain in the banking system or not. The provisions of Republic Act No. 1405…; R.A. No. 6426…; R.A. No. 8367…; and R.A. No. 10173, or the Data Privacy Act of 2012, shall not apply during the coordinated verification process of a disputed transaction." | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Data sharing across banks for verification is lawful. This is an *enabler* for cross-institution label reconciliation. |
| Both failure-to-hold and improper-hold are sanctioned | "s.9 … An Institution that fails to temporarily hold funds… shall be liable for loss or damage arising from such failure, including the restitution of the disputed funds… s.10 … An Institution that holds funds… beyond the allowable period, or improperly holds funds… shall be subjected to administrative action under Republic Act No. 7653". | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Two-sided liability. Justifies an explicit cost model rather than accuracy/F1. |
| Malicious/false reporting that triggers a hold is itself a crime | "s.11 Malicious Reporting. — Any person who, with malice or in bad faith, reports or files completely unwarranted or false information that results in the temporary holding of funds shall be punished under Section 16(e)…" Penalty: 1–5 years and/or PHP 50,000–200,000. | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Constrains *fabricated* complaints as a label source; argues for weighting or auditing complainant reliability. |
| Penalty scale | s.16(a) money muling: 6–8 years and/or PHP 100,000–500,000, plus account closure and forfeiture. s.16(b) social engineering: 10–12 years and/or PHP 500,000–1,000,000; 12–14 years / PHP 1–2M if victim is a senior citizen. s.16(c) economic sabotage: life imprisonment and/or PHP 1–5M. s.16(h) juridical person: double the fine, max PHP 10M. | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Severe, salient penalties. Explains institutional risk appetite for aggressive holds and for mule-account closure. |
| BSP investigation powers, cybercrime warrants, information sharing, non-disclosure | s.12 (investigate/inquire; no court below the Court of Appeals may enjoin); s.13 (BSP may apply for cybercrime warrants under RA 10175 Ch. IV); s.14 (BSP rules on sharing with law enforcement, use limited to ss.4–5 and RA 11765); s.15 (non-disclosure duty). | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Defines the legal boundary on what may be shared and for what purpose — relevant to any data-sharing or external-validation design. |
| IRR was issued by BSP, with DOJ/DICT/NBI/PNP/CICC/AMLC coordination | "s.23 … Within one (1) year from the effectivity of this Act, the BSP, in coordination with the DOJ, the Department of Information and Communications Technology (DICT), the NBI, the PNP, the Cybercrime Investigation and Coordination Center (CICC), and the Anti-Money Laundering Council (AMLC)… shall promulgate the rules and regulations…" The IRR is published as part of the BSP "AFASA Booklet with IRRs". | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html ; https://www.bsp.gov.ph/Regulations/Banking%20Laws/AFASA-Booklet-with-IRRs.pdf | 20 Jul 2024; booklet 2025 | Primary | IRR text is in the booklet. I could retrieve only fragments of the IRR itself (see Gaps). |
| IRR adds a "Return on the Inquiry Order" reportable step | IRR/1214 process: "the Institution concerned shall submit to CAPO a Return on the Inquiry Order… PDF copy of the Return and its supporting documents shall be submitted electronically…" | https://www.bsp.gov.ph/Regulations/Banking%20Laws/AFASA-Booklet-with-IRRs.pdf | 2025 | Primary | Case-level reporting obligations create structured case records — a potential label source inside institutions. |

### Inferences (Section 3)
- AFASA supplies the *liability* logic: restitution without conviction for inadequate controls.
  That converts "we cannot prove the new policy is better" from a modelling inconvenience into a
  balance-sheet exposure.
- The statutory definitions of muling and social engineering are *mental-state* and
  *pre-transaction* concepts. Neither is directly observable in a payment log. This is a genuine,
  law-grounded reason why fraud labels are proxies, not ground truth.

### Gaps (Section 3)
- I could not retrieve the full IRR text (BSP PDF blocked; search extraction returned only
  fragments). Specific IRR provisions on institutional reporting duties, investigation SLAs, and
  consumer redress are therefore **not quoted here**. Do not attribute IRR section numbers
  without opening the booklet.

---

## 4. BSP consumer-complaint and cyber-fraud statistics, 2023–2025

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| 2023 complaint volume | BSP recorded 43,115 complaints in 2023. | https://bworldonline.com/banking-finance/2025/06/12/678679/central-bank-reports-62-increase-in-consumer-complaints-in-2024/ | 12 Jun 2025 | Secondary (BSP official quoted) | Baseline for growth. |
| 2024 complaint volume and growth | "we received around 70,000 complaints" in 2024; "62.4% more" than 2023; the article gives 70,112 as the exact figure. | https://bworldonline.com/banking-finance/2025/06/12/678679/central-bank-reports-62-increase-in-consumer-complaints-in-2024/ | 12 Jun 2025 | Secondary (BSP CCRO Director Janice Ayson-Zales quoted) | Confirms 2024 = 70,112. |
| Unauthorized-transaction share of complaints — **conflicting** | BusinessMirror/BSP CAM: unauthorized transactions "make up only 13 percent of complaints". BusinessWorld, quoting the BSP Consumer Complaints Resolution Office Director: "out of those 70,000 complaints, we only have around 30% which are on unauthorized transactions." GMA also reports 13%. | https://businessmirror.com.ph/2025/06/17/bsp-cases-cover-%E2%82%B13-37-b-transactions/ ; https://bworldonline.com/banking-finance/2025/06/12/678679/central-bank-reports-62-increase-in-consumer-complaints-in-2024/ ; https://www.gmanetwork.com/news/money/economy/949128/financial-institutions-given-until-june-2026-to-boost-fraud-management-systems/story/ | 12–17 Jun 2025 | Secondary | **Flag the conflict. Do not use either percentage as a hard parameter.** 13% is the more repeated figure; 30% is a direct quote from a named BSP official. Possibly different denominators (all complaints vs complaints processed vs 2024-only). |
| Amounts involved in unauthorized-transaction complaints, 2022–2024 | "the total amount involved in unauthorized transaction complaints escalated to the BSP is P3.37 billion from 2022-2024. This covers only cases received by the BSP and with the voluntary disclosure of complainants, as some did not divulge amounts… amounts involved… range from one peso to millions of pesos." | https://www.abs-cbn.com/news/business/2025/6/18/bsp-revives-protect-your-money-campaign-vs-scams-1239 ; https://businessmirror.com.ph/2025/06/17/bsp-cases-cover-%E2%82%B13-37-b-transactions/ | 17–18 Jun 2025 | Secondary (BSP CAM data) | PHP 3.37bn is a **floor**, explicitly under-reported. Useful as an order-of-magnitude anchor for the cost of mis-decisions. |
| Three-year complaint total | "The complaints received by BSP have reached a total of 135,369 complaints between 2022 and 2024. The highest was 70,112 total complaints recorded in 2024." | https://businessmirror.com.ph/2025/06/17/bsp-cases-cover-%E2%82%B13-37-b-transactions/ | 17 Jun 2025 | Secondary (BSP CAM) | Consistent with 43,115 (2023) + 70,112 (2024) + ~22,142 (2022). Internal arithmetic checks out. |
| Resolution outcomes favouring complainants | "50 percent of the total CY 2022 and CY 2023 complaints were resolved in favor of complainants; 41.2 percent of the total CY 2024 complaints were resolved in favor of complainants… These percentages increase to 76 percent for each year, if we include resolutions that are partially favorable." | https://businessmirror.com.ph/2025/06/17/bsp-cases-cover-%E2%82%B13-37-b-transactions/ | 17 Jun 2025 | Secondary (BSP CAM) | **Very important.** Roughly 6 in 10 escalated complaints are *not* resolved fully in the complainant's favour. Complaints are therefore a noisy, adversarial label source — not ground truth. Directly supports a selective-label framing. |
| Mediation caseload and success | "For mediation cases, in 2023, we had 322 cases with a 69% success rate. For 2024, we had 703 at an 83% success rate. As of May 2025, we already have 400 mediation cases". | https://bworldonline.com/banking-finance/2025/06/12/678679/central-bank-reports-62-increase-in-consumer-complaints-in-2024/ | 12 Jun 2025 | Secondary (BSP Managing Director Charina De Vera-Yap quoted) | Escalation and mediation volumes are small relative to complaints — most disputes terminate below the regulator. |
| 2025 complaint volume | "the BSP said it received and processed more than 120,000 new complaints through its consumer assistance mechanism (CAM), up by 72.6 percent from 70,112 complaints in 2024." | https://www.philstar.com/business/2026/08/10/2548140/consumer-complaints-flood-central-bank-2025 ; https://businessmirror.com.ph/2026/09/14/consumer-complaints-handled-by-bsp-exceeded-full-year-2025-tally-says-official/ | 9–10 Aug 2026; 14 Sep 2026 | Secondary (BSP 2025 Annual Report) | Complaint volume roughly doubled in two years. Strengthens "growing, unresolved operational problem". |
| Cyber losses at BSP-supervised institutions | "Gross cyber losses amounted to P5.82 billion in 2024, a slight increase from the recorded P5.67 billion of losses in 2023." Phishing ≈ PHP 1.8bn and card-not-present ≈ PHP 1.5bn were "the most financially prominent attacks in 2024". | https://bworldonline.com/top-stories/2025/03/26/661798/cyber-losses-hit-p5-82-billion-in-2024-bsp/ | 26 Mar 2025 | Secondary (BSP Deputy Governor Chuchi Fonacier, direct quotes) | The cost base. Two named categories account for ~PHP 3.3bn of PHP 5.82bn. |
| Reported cyber-crime/loss cases tripled then plateaued | "the number of reports on crimes and losses submitted by our supervised institutions has surged by 150% from around 16,246 reports in 2022 to 40,572 in 2023, with a slight increase to 40,780 in 2024." | https://bworldonline.com/top-stories/2025/03/26/661798/cyber-losses-hit-p5-82-billion-in-2024-bsp/ | 26 Mar 2025 | Secondary (BSP Deputy Governor) | ~40k institution-level incident reports/yr against ~70k consumer complaints/yr. Both are *reported* populations, not incidence. |
| BSP's own named top risks | "Top cybersecurity risks faced by BSP-supervised institutions last year include phishing, 'card-not-present' fraud, account takeover or identity fraud, and hacking". | https://bworldonline.com/top-stories/2025/03/26/661798/cyber-losses-hit-p5-82-billion-in-2024-bsp/ | 26 Mar 2025 | Secondary (BSP Deputy Governor) | Confirms the dominant classes are the ones whose labels arrive via complaint, not via chargeback. |
| 2-hour cyber-incident reporting clock (existing rule) | MORB s.148 / Circular 1019: BSFIs must "notify the appropriate supervising department of the Bangko Sentral within two (2) hours from discovery" of a reportable major cyber-related incident, with a follow-up report "within twenty-four (24) hours". | https://www.bsp.gov.ph/Regulations/MORB/2023_MORB/2023_MORB_Appendices/2023%20App%20075.pdf (see App. 75 s.3.5.4) ; https://mb.com.ph/2018/11/25/bsp-requires-quick-reporting-of-cyber-related-atm-attacks/ | 31 Oct 2018 (Circular 1019); MORB as of 2023 | Primary (MORB App. 75) + secondary | A *fast* administrative signal exists at institution level, but it is aggregate, not per-transaction. It cannot substitute for transaction-level labels. |

### Inferences (Section 4)
- The volume story is solid and primary-adjacent: ~43k → ~70k → ~120k complaints, PHP 5.67bn →
  PHP 5.82bn gross cyber losses.
- The most decision-relevant statistic is the **41.2% full-favour resolution rate for 2024**.
  It means a complaint is a weak, contested label: the majority of escalated disputes are at least
  partly rejected. Any evaluation that treats "complaint received" as the positive label will
  inherit a large, non-random error.

### Gaps (Section 4)
- No published 2025 figure for *amounts* involved in unauthorized-transaction complaints, and no
  published 2025 breakdown by institution type.
- No BSP-published false-positive rate, alert volume, or analyst-capacity figure was found in any
  primary source. This is the largest hole in the operational case and should not be papered over.

---

## 5. Dispute, chargeback and refund timelines — and the label delays they create

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| RA 11127 gives BSP payment-system rulemaking and consumer-protection authority | "s.5(d)(6) The mechanism for the protection of the rights of the end-users and participants to the designated payment systems". | https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html | 2018 | Primary | The legal root of the NRPS consumer-redress rules (Circular 1195). |
| **Settlement is final and irrevocable** | "s.15 Finality of Settlement. — Notwithstanding the provisions of existing laws to the contrary, settlement effected in accordance with the agreed procedures of a payment system shall be final and irrevocable and shall not be subject to reversal for any reason whatsoever: Provided, That, if it is shown and established that any such fund so paid and transferred was not legally due, the settlement shall remain and such amount shall constitute a new monetary obligation owed by the payee to the person who caused the payment." | https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html | 2018 | Primary | **Architectural constraint.** You cannot "undo" a settled transfer; you can only create a new obligation or use the AFASA hold. This is *why* the hold power had to be legislated separately, and it bounds what a "reversal" action can mean in the policy's action space. |
| BSP administrative fines under RA 11127 | Up to PHP 1,000,000 per transactional violation or PHP 100,000/day per continuing violation; plus up to 3× profit gained or loss avoided. | https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html | 2018 | Primary | Penalty scale for payments-rule breaches. |
| Circular 1160 (2022) is the operative consumer-protection rule — **not** a 2024 "Circular 1160" | "CIRCULAR NO.1160 Series of 2022 … Regulations on Financial Consumer Protection to Implement Republic Act No. 11765 … The Monetary Board, in its Resolution No. 1683 dated 17 November 2022…" Dated 28 November 2022. | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | **Correct the brief.** The 2024 instrument is Circular **1195**, not 1160. Circular 1160 is 2022. |
| 24/7 fraud reporting channel and immediate acknowledgement | "Reporting Channels. BSIs should provide its Clients with a free and active reporting channel/s… available on a 24/7 basis. Any Financial Consumer who contacts the reporting channel should receive an immediate written acknowledgement through the same channel." | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | Complaint timestamps are mandated ⇒ a defensible `report_time` field. |
| OFI is the single point of redress | "Concerns or disputes about fund transfers or alleged unauthorized transactions shall be filed with the Originating Financial Institution (OFI). The OFI is primarily responsible for providing assistance and redress to its Clients. Upon receipt… the OFI shall immediately inform and provide relevant details to the Receiving Financial Institution (RFI)." | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | Labels concentrate at the OFI; the RFI's view is partial. Cross-institution label leakage is a real data-engineering issue. |
| Pending investigation: suspend charges, hold funds if intact, provisional credit, block | "Suspend the imposition of interest, fees or charges…; Hold the disputed funds, if still intact…; Provide reasonable accommodations… such as a non-withdrawable provisional credit of the disputed amount or temporary hold of the disputed amount within a given period as determined by the BSI; and Perform such other necessary actions… such as… account blocking or freezing of funds." | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | Establishes that the *interim* state is itself a decision with financial consequences — a provisional credit is a real cost, and its reversal is a real consumer harm. |
| Result must be communicated within 3 banking days of conclusion | "Within three (3) banking days from the conclusion of the investigation, the BSI must inform the Client formally of the result… including… a notification of debiting the provisionally-credited amount if there is sufficient proof that no unauthorized or erroneous transaction occurred. If after the investigation, the disputed transaction is found to be an unauthorized or fraudulent transaction, the BSI should immediately: a. Correct or reverse the transaction…; and/or b. Make permanent the provisionally-credited amount." | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | The **conclusion date** is the label date. Note the chain: report → investigate (unspecified duration) → conclude → +3 banking days notification. Total lag is bounded only by the AFASA 30/60-day clock in practice. |
| No statutory investigation deadline in 1160 itself | 1160 says fraud concerns "should be resolved within a reasonable time commensurate to the complexity of the circumstances" and sets no maximum investigation period. | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | **This is the gap that 1215 fills** for EFT disputes (30/60 days). For non-EFT or card disputes, the lag remains open-ended. Useful nuance: label delay is heterogeneous by product. |
| Liability factors for unauthorized transactions | "a. Actions of the accountholder before, during and after the unauthorized transaction; b. Acts or omissions of the BSI, its employees, third-party agent, outsourced entity or service provider…; c. Non-compliance by the BSI… with any requirement under the FCP Framework…" | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | 28 Nov 2022 | Primary | The label is a *liability allocation*, not a fact. Two institutions can label the same transaction differently. Strong argument against treating institutional labels as a common ground truth. |
| M-2024-030 re-issued these duties and tied them to AFASA | Memorandum dated 24 September 2024, signed by Deputy Governor Bernadette Romulo-Puyat; reproduces the 1160 fraud provisions and reminds BSIs that AFASA "took effect on 13 August 2024" and that s.7 permits holds up to 30 days. | https://www.bsp.gov.ph/Regulations/Issuances/2024/M-2024-030.pdf | 24 Sep 2024 | Primary | Confirms supervisory emphasis in the 2024 window between AFASA effectivity and the 2025 circulars. |
| Circular 1195 (2024): NRPS consumer redress standards | "Consumer Redress Mechanism Standards for Account-to-Account Electronic Fund Transfers under the National Retail Payment System Framework", MB Resolution No. 616 dated 30 May 2024. | https://www.bsp.gov.ph/Regulations/Issuances/2024/1195.pdf | 30 May 2024 | Primary | This is the actual 2024 consumer-redress circular. |
| Circular 1195 sets hard payment-clock SLAs (but excludes unauthorized/erroneous) | Immediate credit "within 2 to 3 seconds from receipt of clearing advice"; batched EFT credit "shall not exceed two (2) hours"; "the amount debited from the sender's account shall be returned to the sender's account within one (1) hour from receipt of sender instruction" (instant) and "within two (2) hours from receipt of settlement report" (batch) for rejected/returned/timed-out transactions. "The provisions of this section shall not apply to unauthorized or erroneous transactions." | https://www.bsp.gov.ph/Regulations/Issuances/2024/1195.pdf | 30 May 2024 | Primary | Sub-hour refund clocks exist only for *mechanical* failures. Fraud disputes are deliberately excluded and run on the slow track. This contrast is a strong, citable point: the system resolves "did the rail work" in seconds and "was this fraud" in weeks. |
| 1169 (2023) governs escalation, mediation, adjudication | Disputed-transaction complaints escalated to BSP CAM/BOB "shall be processed in accordance with the rules of procedure under Rule III of Circular No. 1169, Series of 2023." Adjudication covers "purely civil money claims not exceeding Ten Million Pesos (PHP 10,000,000.00)". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf (cross-reference) ; https://www.bsp.gov.ph/Media_and_Research/Primers%20Faqs/FAQ_on_Circular_No._1169.pdf | 2023 | Primary | The terminal label for a contested case can arrive months later, through adjudication. Long-tail delay. |
| The dispute timeline chain, assembled | Report (24/7, immediate written acknowledgement) → OFI informs RFI immediately → provisional credit/hold at BSI discretion → AFASA initial hold ≤5 days → total hold ≤30 days (≤60 days verification if nothing held) → conclusion → formal notice ≤3 banking days → possible CAM → mediation → adjudication ≤PHP 10M. | Composite of 1160, 1215, 1169 (URLs above) | 2022–2025 | Primary (composite) | **This is the label-delay model to simulate against.** Realistic tiers: ~0–3 days (blocked, customer confirms), ~5 days, ~30 days, ~60 days, and a long tail (>90 days) for contested/adjudicated cases. |

### Inferences (Section 5)
- Label delay is not one number. It is a mixture with at least four regimes, and the mixture
  weights differ by fraud type: card chargebacks vs e-wallet unauthorized transfers vs
  social-engineering "authorised" transfers (which may never be labelled at all).
- The 3-banking-day notification rule means the *observable* label date and the *decision* date
  are separated by a known, bounded interval only at the end of an unbounded investigation. That
  is the precise structure that a delay-aware estimator must model.
- RA 11127 s.15 means "reversal" is legally a new obligation, not an undo. Any policy that claims
  to "reverse" fraud must be expressed as hold-then-release or hold-then-transfer.

---

## 6. Model risk management, AI governance, explainability, fairness, privacy, audit trails

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication for the project |
|---|---|---|---|---|---|
| BSP has proposed a full MRM framework whose model definition expressly includes AI/ML | "Model refers to a quantitative method, system, or approach that applies statistical, economic, financial, or mathematical theories, techniques, and assumptions, including artificial intelligence and machine learning, to process input data into output." | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — **DRAFT, not confirmed final** | If finalised, this is the strongest mandate for the project. **Status must be verified before citing as binding.** |
| MRM draft requires independent validation and bars use before endorsement | "All models, whether developed in-house or acquired from a vendor or third party, should undergo validation… Models should not be used without formal recommendation or endorsement by the validation team." "Qualified professionals, independent of model development and use, should conduct validation activities… When complete independence is not feasible… an independent party must review this validation". | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — DRAFT | Independent validation of a fraud model is exactly what the project's "decision memo / audit report" artefact would produce. |
| MRM draft requires outcomes analysis / back-testing and recalibration | "Model outputs should be compared with actual outcomes (back-testing) to evaluate model performance against expected ranges and to assess the reasons for observed variances. Models with outcomes that reveal significant errors or results consistently outside predetermined acceptability thresholds should be adjusted, recalibrated, or redeveloped." | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — DRAFT | "Compare outputs with actual outcomes" is precisely what selective labels frustrate: for approved-and-not-reviewed transactions there is no outcome. The draft assumes an outcome that the data may not contain. |
| MRM draft requires override analysis | "This stage should include analysis of overrides, which indicate model limitations or unintended performance. BSFIs should evaluate, track, and analyze the reasons for overrides. A high override rate or consistent performance improvement through overrides often indicates the need for model revision". | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — DRAFT | Override analysis is a *partial* identification strategy — human overrides are the closest thing to a counterfactual already recorded. A project could build on this rather than invent an arm. |
| MRM draft sets annual validation for high-risk models and 2-year transition | "High-risk models should be validated at least annually". Transitory: "BSFIs shall comply… within two (2) years from the effectivity of this Circular. The BSFIs are expected to develop an implementation program… within one (1) year". | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — DRAFT | Sets the cadence a calibration/reporting tool would need to fit (annual full validation, continuous monitoring). |
| MRM draft is proportionate and tiered | Model tiering by "Materiality… Significance of impact… Sophistication", explicitly including "interpretability, explainability, and transparency" as a complexity factor. | https://www.bsp.gov.ph/Regulations/Issuances%20of%20Policy%20Exposure%20Drafts/Draft-Circular-on-Model-Risk-Management-Guidelines.pdf | Jun 2025 (draft) | Primary — DRAFT | A fraud FMS would likely be Tier I (material, high impact, sophisticated). High bar. |
| BSP's AI governance principles are **voluntary** | "The principles presented in this document are non-binding and compliance is voluntary in nature." Issued as Memorandum No. M-2026-031, "Governance Principles for Artificial Intelligence (AI) in Financial Services", June 2026. | https://www.bsp.gov.ph/Regulations/Issuances/2026/M-2026-031.pdf | Jun 2026 | Primary | **Do not describe BSP AI rules as mandatory.** Distinguish: AI principles = encouraged/voluntary; FMS calibration + audit under 1213 = mandatory; MRM = draft. |
| As of June 2026 the MRM framework was still described by BSP as "forthcoming" | M-2026-031 scope section: "Emerging technologies are covered by the existing IT Risk Management (ITRM) framework… The forthcoming Model Risk Management (MRM) framework will tackle algorithmic fairness and model risks throughout the entire model lifecycle using a proportionate and risk-based approach." | https://www.bsp.gov.ph/Regulations/Issuances/2026/M-2026-031.pdf | Jun 2026 | Primary | **Strong evidence the MRM circular had not been issued by June 2026**, a year after the draft. The project must therefore rest its mandate on Circular 1213, not on MRM. |
| BSP's stated AI risk concerns | BSP cites "attendant risks of AI adoption, such as data privacy concerns, bias leading to unfair and discriminatory practices, and misuse of technology". | https://www.bsp.gov.ph/Regulations/Issuances/2026/M-2026-031.pdf | Jun 2026 | Primary | Fairness is a named supervisory concern, but only via voluntary principles (plus NPC's binding advisory, below). |
| NPC AI advisory is binding guidance on DPA application to AI | NPC Advisory No. 2024-04, "Guidelines on the Application of Republic Act No. 10173… to Artificial Intelligence Systems Processing Personal Data", 19 December 2024. | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | The binding fairness/explainability regime for PH fraud models comes from the privacy regulator, not BSP. |
| Transparency duty covers "factors and inputs considered" | "PICs must be able to explain the purpose for such processing, the factors and inputs considered by such AI systems, the risks associated with the processing, the expected output of the AI systems, the impact of the AI systems on data subjects, and any applicable dispute mechanisms available to their data subjects." | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | Explainability is a legal duty, not a nice-to-have. A policy-evaluation artefact that reports feature attributions / reason codes aligns with this. |
| Human intervention and right to contest automated decisions | "PICs shall implement mechanisms to allow for meaningful human intervention carried out by persons with the necessary competence and authority. PICs shall also implement mechanisms to allow their data subjects to question and contest automated decisions when the effect of such decisions poses a significant risk to the rights and freedoms of data subjects." | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | **Constrains fully-automated blocking.** A block must have a contest path. That is itself a source of labels (contests reveal errors). |
| Bias monitoring and auditing duty | "PICs shall implement mechanisms to identify and monitor biases in the AI systems and to limit such biases… PICs must consider systemic bias, human bias, and statistical bias when assessing or auditing their AI systems." Prohibits "AI Washing". | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | Fairness auditing is mandated by NPC for AI processing. A subgroup/robustness panel in the evaluation is compliance-relevant. |
| Automated decision-making must be registered, with methods and logic disclosed | NPC Circular No. 2022-04, s.5(A): "A Data Processing System processing personal or sensitive personal information involving automated decision-making or profiling shall, in all instances, be registered with the Commission." s.26 requires "C. methods and logic utilized for automated processing; and D. possible decisions relating to the data subject". | https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04.pdf | 5 Dec 2022 | Primary | A fraud model is a registrable ADP. "Methods and logic" must be documented — another argument for a structured model card / evaluation report. |
| Data minimisation | "PICs shall exclude, by default, any personal data that is unlikely to improve the development or deployment of AI systems". | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | Constrains feature engineering. A "more features = better AUC" framing is legally exposed. |
| 1213 already mandates independent review and audit of the FMS | See §1: "constant calibration… regular stress testing, independent review and audits". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Combine with MRM draft: audit is mandatory now (1213), and the validation methodology is being formalised (MRM). |
| 1213 mandates tamper-protected 5-year logs | See §1: "protect them against unauthorized manipulation, and retain them with adequate back-up for a period of at least five (5) years". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Immutable, 5-year, per-transaction logs are already required. The marginal cost of adding decision/label fields is low; the marginal value is high. That is the practical pitch. |

### Inferences (Section 6)
- The binding obligations on a PH fraud model are: 1213 (calibration, stress test, independent
  review/audit, 5-year tamper-proof logs), NPC Advisory 2024-04 + Circular 2022-04 (transparency,
  human intervention, contestability, bias monitoring, ADP registration), and RA 10173.
- BSP's AI-specific governance is **voluntary** as of June 2026. An argument that "BSP requires
  explainable AI" would be wrong on the current record; "NPC requires explainability for
  AI-processed personal data" is correct.
- The MRM framework is the natural home for the project's output — *if* it has been finalised.
  This is the single most important verification task left.

### Gaps (Section 6)
- **Could not confirm that the MRM circular has been finalised — and there is positive evidence it has not.** It remains a June 2025 exposure draft (comments due 4 July 2025), and BSP's own June 2026 AI guidance paper still calls it "the forthcoming Model Risk Management (MRM) framework". Searching for a numbered final circular returned nothing. **Treat MRM as draft; do not cite as binding.**
- BSP's 2024 "Thematic Review on the Use of AI and ML in the Philippine Financial Services"
  exists (https://www.bsp.gov.ph/Media_And_Research/Special%20Publications/BSP_Thematic_Review_on_the_Use_of_AI_and_ML_in_Financial_Services.pdf)
  but its contents could not be retrieved. It likely contains the best available evidence on how
  PH institutions actually validate fraud models. **High-value follow-up.**

---

## 7. What these rules imply for a random audit arm or holdout

### Evidence table

| Claim | Exact provision / finding | Source (URL) | Date | Primary / secondary | Implication |
|---|---|---|---|---|---|
| Calibration and audit are **mandated**, so an evaluation mechanism is an enabler, not an experiment | 1213: "constant calibration of the FMS shall be enforced through continuous data analysis… regular stress testing, independent review and audits". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | A champion–challenger, shadow, or audit-sample design is the *implementation* of a legal duty. This is the strongest enabler. |
| Disease: the lawful hold triggers are a closed list | 1215: "The temporary holding… are initiated through any of the following triggers: a. Complaint-initiated… b. FMS-initiated – an OFI or RFI's FMS finding… c. Request-initiated holding…" | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | **A randomly selected hold that is not an FMS finding, a complaint, or an inter-bank request has no lawful basis.** "Randomise the hold" is not available as a design. |
| Improper holding is separately punishable | 1215: "A fund shall be considered improperly held if the BSI… fails to comply with the procedures and requirements prescribed under this Section." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | An exploratory arm that withholds funds for research purposes, outside procedure, is an administrative violation even if the intent is benign. |
| Safe harbour only covers compliant holds | 1215: "No administrative, criminal, or civil liability shall be imposed… for holding funds… when done in accordance with this Section." | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | Safe harbour is conditional on procedure, not on outcome. It does not license experimental holds. |
| **Random review of approved transactions is not restricted** | 1213 requires investigation "to assess veracity of the FMS trigger" and mandates 5-year logs; nothing in 1213/1215/1160 prohibits sampling approved transactions for post-hoc review, nor prohibits shadow scoring. 1215 restricts *holding funds*, not *reviewing cases*. | Composite of 1213, 1215, 1160 | 2025 | Primary (negative inference) | **This is the design that survives legal review**: randomise *review effort* and *shadow-policy scoring*, not the customer-facing hold. Label harvesting via sampled manual review is the feasible audit arm. |
| Shadow-mode scoring is unconstrained | No provision in 1213, 1215, 1160, 1019 or the MRM draft restricts computing a score without acting on it. MRM draft in fact expects model monitoring and outcomes analysis. | Composite; MRM draft at the draft URL above | 2025 | Primary (negative inference) | A challenger policy can be evaluated off-policy on logged data with no customer impact. This is the lowest-risk way to generate the counterfactual evidence the regulator wants. |
| The 24-hour TPP is a lawful, regulator-created natural experiment | 1213: "24-hour Transaction Pause Period (TPP) after applying key account changes". | https://www.bsp.gov.ph/Regulations/Issuances/2025/1213.pdf | 10 Jun 2025 | Primary | Since the TPP applies to everyone (with a documented opt-out for strong auth), pre/post TPP comparisons are quasi-experimental and legally clean. A ready-made identification strategy. |
| Time-stamped trigger→hold→release logs are mandatory | 1215: "BSIs shall keep logs of the actual date and time of receipt of any of the foregoing triggers. These logs shall be used as basis to determine timely compliance…" | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | The dataset needed for delay-aware estimation (action time, trigger time, release time, outcome) is already legally required. The project is asking institutions to *use* data they must already keep. |
| Standardised per-case hold reporting already exists | 1215 App. 162: fields include Reference No., "Trigger to Hold Funds", "Status of Held Funds at the Time of Reporting" (Ongoing / Released to Source / Released to Beneficiary), Date/Time of trigger receipt, Date/Time of hold initiation, Date/Time of release, Amount on Hold, Amount Under Dispute, source and beneficiary account details. | https://www.bsp.gov.ph/Regulations/Issuances/2025/1215.pdf | 25 Jun 2025 | Primary | **This is effectively a published label schema.** The project can adopt it as the canonical logging schema instead of inventing one. Very strong, concrete grounding. |
| Malicious reporting constrains complaint-driven arms | RA 12010 s.11/s.16(e): false reporting that results in a hold is punishable (1–5 years, PHP 50k–200k). | https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html | 20 Jul 2024 | Primary | Complaint labels are partly adversarial. Any estimator treating complaint as ground truth will be biased by strategic and erroneous complainants. |
| Human-in-the-loop is required for significant automated decisions | NPC Advisory 2024-04: "meaningful human intervention… mechanisms to allow their data subjects to question and contest automated decisions". | https://privacy.gov.ph/wp-content/uploads/2025/02/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf | 19 Dec 2024 | Primary | A fully automated "block" policy is legally fragile. The action space must include a human review tier — which is also where labels come from. |
| Settlement finality blocks naive reversal | RA 11127 s.15: settlement "final and irrevocable… not be subject to reversal for any reason whatsoever". | https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html | 2018 | Primary | The policy's action set cannot include "reverse settled transfer". Only pre-settlement block, or post-settlement hold under 1215. |

### Inferences (Section 7)
- **The regulator enables the evaluation and constrains the randomisation.** Precisely: it is
  lawful and indeed required to sample, shadow-score, audit, stress-test, and independently
  review. It is *not* lawful to randomly withhold customer funds outside the three triggers.
- Therefore the correct experimental object is **not** "random hold arm". It is:
  1. a randomised *review-effort* arm (which approved cases get manually audited), which is
     unrestricted and produces unbiased labels on a random subsample; and/or
  2. a randomised *challenger scoring* arm (shadow policy), evaluated off-policy on logged data.
- This is a substantive, defensible finding that should reshape the project's design section. It
  also gives the project a genuine regulatory insight rather than a methods-only contribution.

---

## What this means for the problem framing

**1. The problem is real, and its legal shape is unusually specific.** The strongest version of the
claim is not "Philippine fintechs have bad fraud models." It is: *AFASA s.6 makes an institution
liable for restitution where its risk controls are inadequate, and BSP Circular 1213 requires that
the FMS be continuously calibrated, stress-tested, and independently reviewed — but the same
regulations mandate a log schema (11 fields, 5 years) that contains no decision, score, or outcome
field, and set hold/verification clocks of 5, 30, and 60 days that make the outcome arrive long
after the decision.* The regulator has therefore created an obligation to prove a policy is
adequate, using data that the mandated schema does not capture, on a lag the regulation itself
sets. That is a tighter and more defensible statement than a generic "selective labels" framing.

**2. The label problem is not hypothetical in this jurisdiction; it is legally constructed.**
- Labels only exist where an FMS trigger was investigated (1213), a complaint was filed (1160), or
  a hold was initiated (1215). Everything else is unlabelled by design.
- Complaint labels are weak: only 41.2% of 2024 escalated complaints were resolved fully in the
  complainant's favour (76% including partial).
- Labels are liability allocations between institutions, not facts (1160 liability factors).
- Labels are delayed by a regulator-set mixture: ≤5 days (initial hold), ≤30 days (hold),
  ≤60 days (verification with no funds held), +3 banking days to notify, with a long tail into
  CAM/mediation/adjudication (≤PHP 10M).
- Some fraud types (social engineering where the customer authenticated) may never produce a
  positive label at all, because the institution may classify them as authorised.

**3. The action space must be the regulated one.** `approve / hold + coordinated verification /
block / step-up authentication / notify / limit`. Modelling approve-vs-block is a mis-specification
against 1215. The cost structure is explicitly two-sided (s.9 failure to hold; s.10 improper
holding; s.11 malicious reporting), which justifies a cost-sensitive or constrained objective
rather than AUC/F1.

**4. The evaluation method has a named regulatory home — but check its status.** If the MRM
circular is final, "outcomes analysis / back-testing", "override analysis", "independent
validation", and "annual validation of high-risk models" are the exact hooks. If it is still a
draft, 1213's "constant calibration… independent review and audits" carries the argument on its
own. Do not cite the MRM draft as binding.

**5. The audit-arm design must be reframed.** A "random hold arm" is legally unavailable: 1215
closes the list of hold triggers, makes non-compliant holding an administrative violation, and
conditions its safe harbour on following procedure. What *is* available, and is arguably
compelled by 1213's audit requirement, is (a) randomised post-hoc review of approved transactions
and (b) shadow scoring of a challenger policy. The project should say this explicitly — it is a
finding, not a limitation.

**6. What is only encouraged, and must not be overstated.** BSP's AI governance principles
(M-2026-031, June 2026) are explicitly "non-binding and compliance is voluntary". BSP has not
mandated explainable AI. The binding explainability, fairness-monitoring, human-intervention, and
contestability duties come from the **NPC** (Advisory 2024-04; Circular 2022-04), under RA 10173.

**7. The strongest local hook is not "fraud is big".** It is that the Philippine regime creates a
*legal* demand for a defensible answer to "is this policy better?", supplies the timestamps and
retention to answer it, and does not supply the estimator. Everything else (PHP 5.82bn losses,
120k complaints, PHP 3.37bn disputed) is context that establishes stakes, not the gap.

---

## Primary vs secondary — summary of what can be quoted as law

**Mandatory, quotable as law/regulation:**
- RA 12010 (AFASA), 20 Jul 2024, effective 13 Aug 2024 — ss.3, 4, 5, 6, 7, 8, 9, 10, 11, 16.
- BSP Circular 1213 (2025) — FMS definition, five rule families, ML endorsement, calibration/
  stress-test/independent-review clause, hold workflow, 24h TPP, 11-field 5-year logging.
- BSP Circular 1214 (2025) — inquiry procedure, secrecy/DPA inapplicability, audit trails in ISAs.
- BSP Circular 1215 (2025) — three triggers, 5/30/60-day clocks, improper-holding liability, safe
  harbour, monthly THF report, annual notarized certification.
- BSP Circular 1160 (28 Nov 2022) — FCPAM, 24/7 channel, OFI responsibility, provisional credit,
  3-banking-day notice, liability factors.
- BSP Circular 1195 (30 May 2024) — NRPS consumer redress, 1h/2h return clocks, exclusion of
  unauthorized/erroneous transactions.
- BSP Circular 1169 (2023) — CAM, mediation, adjudication up to PHP 10M.
- BSP Memorandum M-2024-030 (24 Sep 2024) — reiterates 1160 fraud provisions, notes AFASA
  effectivity.
- BSP Circular 1019 (31 Oct 2018) / MORB s.148 — 2-hour and 24-hour cyber-incident reporting.
- RA 11127 (2018) — BSP payment powers; s.15 settlement finality.
- RA 10173 (2012); NPC Circular 2022-04 (5 Dec 2022); NPC Advisory 2024-04 (19 Dec 2024).

**Draft / not confirmed as binding:**
- BSP "Guidelines on Model Risk Management" (June 2025 exposure draft; comments due 4 Jul 2025).
  Still described by BSP as "forthcoming" in June 2026 (M-2026-031), so it should be treated as
  unissued as of this writing.
- Draft AFASA holding rules proposing a weekly "ADTR" — superseded by the final monthly THF report.

**Encouraged / voluntary:**
- BSP Memorandum M-2026-031, "Governance Principles for Artificial Intelligence (AI) in Financial
  Services" (June 2026) — "non-binding and compliance is voluntary in nature".

**Secondary, regulator-sourced statistics (attribute to BSP via the outlet):**
- Complaint volumes 2023/2024/2025; PHP 3.37bn disputed 2022–2024; resolution rates; mediation
  counts; PHP 5.82bn / PHP 5.67bn cyber losses; 16,246 / 40,572 / 40,780 incident reports.

---

## Open questions

1. **Is the BSP Model Risk Management circular final, and what is its number and effectivity?**
   Current evidence says no: BSP's June 2026 AI guidance still calls it "forthcoming". If it is
   later issued, it converts "independent validation" and "outcomes analysis" from good practice
   into a citable mandate — but the project must not depend on that.
2. **What does BSP's 2024 Thematic Review on AI/ML in Financial Services actually say** about how
   institutions validate fraud models, and about model risk in fraud specifically? PDF not
   retrievable here.
3. **Did the AFASA industry protocol go live by 25 June 2026**, and does it in fact produce a
   "visible disputed transaction chain" with shared timestamps? If yes, cross-institution label
   reconciliation is newly feasible; if no, the 60-day verification tail may be longer in practice.
4. **What is the actual alert volume, review capacity, and false-positive rate** at GCash, Maya,
   SeaBank/SeaMoney, UnionBank, CIMB, Tonik? No BSP or company disclosure found. Without this, the
   "review capacity is scarce" premise remains asserted, not evidenced.
5. **Why do the 13% and 30% unauthorized-transaction shares disagree?** Same regulator, same year,
   different denominators. Needs the BSP 2024/2025 Annual Report tables, which were not accessible.
6. **What were the 2025 amounts** involved in unauthorized-transaction complaints, and the 2025
   resolution rate? Only the 120,000+ volume is available.
7. **Do Philippine institutions actually run champion–challenger, shadow, or audit samples today?**
   No public evidence found either way. This is the single fact that could most weaken the
   project's novelty claim (if they already do it well) or most strengthen it (if they do not).
8. **How do institutions classify "authorised-but-scammed" transactions** (customer authenticated,
   deceived into transferring)? AFASA s.4(b) covers it, but 1160's liability factors and practice
   may treat it as authorised. This determines whether the largest scam category produces any
   positive label at all — a potentially fatal measurement gap.
9. **What is the operational cost of a hold** (customer contact, provisional credit funding cost,
   complaint risk, restitution exposure)? No figure found. Needed to make the cost-sensitive
   objective credible.
10. **Does BSP require any specific sampling or back-testing frequency** for FMS beyond "constant"
    and "regular"? 1213 is qualitative; the MRM draft says annual for high-risk models. No
    fraud-specific quantitative standard was found.

---

## Source-reliability notes (read before quoting)

- **`bsp.gov.ph` blocks automated retrieval (HTTP 403).** Verbatim BSP text in this document came
  from search-engine extraction of the BSP PDFs. Quotes should be re-verified against the PDF in a
  browser before publication. URLs are given as the canonical `bsp.gov.ph` paths.
- **`Circular_1213.pdf` vs `1213.pdf`:** BSP hosts both a "Published Issuances/Images" copy and an
  "Issuances/2025" copy, plus a "1213(corrected copy).pdf". Use the corrected copy for quotation;
  pagination differs between copies.
- **Two numbers in this file conflict** (13% vs 30% unauthorized share). Both are reported; neither
  is adopted.
- **The ADTR weekly reporting regime is from an exposure draft**, not the final circular. It has
  been seen quoted as current in secondary commentary; it is not.
- **"BSP Circular 1160 (2024)" in the task brief is a mis-dating.** Circular 1160 is Series of
  2022 (28 Nov 2022). The 2024 consumer-redress circular is 1195.
- **"BSP Circular No. 1213 (10 June 2025)"** is defensible as a publication date, but the
  instrument was approved 22 May 2025, signed 30 May 2025, and took effect 25 June 2025. Cite the
  effectivity date when the argument depends on when obligations began.
