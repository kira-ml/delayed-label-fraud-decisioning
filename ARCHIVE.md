# Archive — V1/V2 Origin

**Status:** Archived as `v2.1.0` on 2026-11-19.
**Replacement:** `onboarding-audit` — audit-ready evaluation of account-opening
fraud policies under selective and delayed labels.

---

## What this repository is

This is the V1/V2 origin of the project:

- **V1:** a cost-sensitive approve/review/block decision policy on the Bank
  Account Fraud (BAF) dataset, with a one-month delayed and censored label
  regime.
- **V2:** six pre-registered falsification tests (review capacity, two-month
  delay, rolling retraining, feature drift, group disparity, stratified
  calibration).
- **V2.1:** a fair-baseline ablation. The defensible result is **22.29% lower
  cost per application than the best cost-optimal threshold**, 95% CI
  **[19.71%, 24.95%]**. The 57.91% figure versus a 0.5 cut-off is disclosed as
  inflated.

The code, tests, reports, and paper are preserved. Nothing is deleted or
rewritten.

## The correction that motivated the archive

BAF is **not transaction authorization data**. It is one million online
**bank account-opening applications**, built around identity-theft and
fictional-identity fraud. The V1/V2 narrative describes the rows as
transactions and uses `proposed_credit_limit` as a transaction-amount proxy.

The 22.29% result remains a valid **account-opening cost-sensitive policy
study** on BAF. It should be described that way. The transaction wording in the
V1 README and paper is superseded by this note.

## Why the new direction

The measurement question is stronger than the policy result:

> When the onboarding policy chooses which applications are reviewed, approved,
> or rejected, the labels are selective and delayed. The "expected impact" of a
> new policy is estimated on the subset the incumbent policy produced. Can a
> team trust that number, and what would make it defensible?

This is documented in Philippine regulation and the regulator's own review:

- **BSP Circular 1170 (2023)** governs eKYC and digital identity proofing.
- **BSP Circular 1213 (2025)** requires FMS calibration, stress testing,
  independent review, and audit — but its 11 mandated log fields contain no
  decision, score, or outcome.
- **RA 12010 (AFASA) s.6** ties inadequate controls to restitution without
  conviction.
- **BSP Project Sapiens (2024)** names sampling bias and labelling bias, finds
  only 6/10 deep-dive institutions validate models during development and
  ongoing, and notes fraud may be outside the internal-audit perimeter.

The full evidence and decision memo:
[`reports/Philippine fintech fraud problem evidence.md`](reports/Philippine%20fintech%20fraud%20problem%20evidence.md).

## What to use from this repository

- The **temporal validation and leakage discipline**.
- The **cost-sensitive decision framing**.
- The **fair-baseline correction** and the 22.29% result, described as
  account-opening.
- The **pre-registered falsification discipline**.
- The **review-capacity analysis**, which becomes onboarding review capacity.
- The **tests and reproducibility patterns**.

## What not to use

- Do not evaluate a transaction policy on BAF.
- Do not describe BAF as transaction authorization data.
- Do not lead with the 57.91% figure.
- Do not treat the assumed cost matrix as a production estimate.

## New repository

`D:\onboarding-audit` (to be published). The new project keeps the measurement
method but moves the decision unit to the account application:
**approve / review / reject**, with selective labels, delayed fraud outcomes,
capacity-constrained review, and an audit-ready policy change memo.
