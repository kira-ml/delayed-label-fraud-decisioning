# V3 — Direction and Status

> **Historical note (2026-12-05).** This document predates the flagship
> reposition. The current flagship is this repository
> (`delayed-label-fraud-decisioning`); `onboarding-audit` is a separate applied
> product. The text below is preserved for history; do not implement it as
> written.

**Status (2026-11-19; historical):** The original V3 transaction-policy proposal
is **superseded**. The direction below moved to the separate applied product
`onboarding-audit`. The current flagship research project is this repository.

**Historical direction (moved to `onboarding-audit`):**

> **Who Gets Onboarded? Audit-Ready Evaluation of Account-Opening Fraud
> Policies under Selective and Delayed Labels.**

## Read first

1. [`reports/Philippine fintech fraud problem evidence.md`](../../reports/Philippine%20fintech%20fraud%20problem%20evidence.md)
   — the evidence-backed decision memo: problem, alternatives, recommended
   framing, solution shape, 90-day plan, kill criteria, claim ledger.
2. `research_notes/Philippine fintech fraud problem evidence/` — the six
   evidence reviews and the framing comparison.

## What changed

The original V3 proposal evaluates a **transaction** approve/review/block
policy on the Bank Account Fraud (BAF) dataset. BAF is **account-opening**
data — one million online bank-account applications — not transaction
authorization data. The domain does not match the decision, and a reviewer who
knows BAF would reject the framing.

The corrected framing keeps the same measurement-layer method but moves the
decision unit to the one the data measures: **whether to approve, review, or
reject a new account**, under selective labels, delayed fraud outcomes, and
finite review capacity.

## Why this direction

- **Data match:** BAF is account-opening fraud; FiFAR adds 50 synthetic
  analysts and capacity constraints.
- **Documented problem:** BSP Circular 1170 (eKYC), BSP Circular 1213 (FMS
  calibration, stress testing, independent review/audit), AFASA s.6
  (restitution for inadequate controls), and BSP's Project Sapiens thematic
  review (sampling/labelling bias; 6/10 institutions validate models).
- **Market gap:** vendors sell replay backtesting and champion–challenger, but
  not selection/delay-aware policy evaluation, propensity logging, audit-arm
  design, or an audit-ready memo. No fraud-specific OPE library exists.
- **Research gap:** Pombal et al. (2022) used account-opening fraud for
  selective labels/performative prediction, but no policy-evaluation toolkit,
  delay-aware comparison, capacity layer, audit design, or benchmark.
- **Feasibility:** public BAF + FiFAR; existing OPE primitives; 90-day MVP.

## Archived artifacts (kept for history, not for implementation)

- [`PROPOSAL.md`](PROPOSAL.md) — the original transaction-policy proposal.
- [`PILOT_SPEC.md`](PILOT_SPEC.md) — the original transaction-policy pilot.
- [`../../configs/v3_pilot.yaml`](../../configs/v3_pilot.yaml) — the original
  pilot config.
- [`../../src/v3/`](../../src/v3/) — the partial config/policy/observation
  scaffolding from the transaction pilot.

Do not implement these as written. They are the origin of the method, not the
current direction.

## Historical next step (superseded)

The decision memo requires approval before implementation. If approved:

1. Tag the existing repo `v2.1.0` and add `ARCHIVE.md`.
2. Start a new repo (`onboarding-audit`).
3. Write the account-opening pilot spec, logging schema, and audit-design note.
4. Run the BAF pilot; add the FiFAR capacity layer.
5. Build the CLI/report and the claim ledger.
