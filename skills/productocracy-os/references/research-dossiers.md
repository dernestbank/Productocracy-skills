# Product Research Dossiers

Use evidence dossiers for Deep work or whenever current external facts materially shape the decision.

## Purpose

A dossier keeps raw evidence separate from strategic synthesis. Research workers gather quotes, observations, prices, dates, and source pointers. The orchestrator carries a short gist and reads the detailed dossier only when needed.

This reduces context bloat and prevents unsupported market claims from being repeated as fact.

## Dossier Types

### Customer Dossier

- Verbatim customer language
- Problem frequency
- Workarounds
- Trigger events
- Buying roles
- Commitments
- Contradictions

### Competitor Dossier

- Product promise
- Target segment
- Workflow
- Pricing and packaging
- Distribution
- Integrations
- Switching mechanisms
- Customer complaints
- Update date

### Market Dossier

- Category definitions
- Spending signals
- Regulation
- Demand drivers
- Adoption barriers
- Source dates

### Technical Dossier

- Current architecture
- Existing tools and APIs
- Model or platform constraints
- Build-versus-buy facts
- Reliability and cost evidence

## Storage

Use a temporary private run directory when available:

```text
<scratch>/productocracy/<run-id>/
```

Suggested files:

- `customer-evidence.md`
- `competitor-evidence.md`
- `market-evidence.md`
- `technical-evidence.md`
- `claim-verification.md`

Do not treat scratch files as canonical product records. Promote only distilled evidence entries and source links into the opportunity record.

## Evidence Entry Format

```text
E7. Claim or observation
- Type: interview / behavior / transaction / market / competitor / technical
- Source: precise source pointer
- Date observed: YYYY-MM-DD
- Exact evidence: short quote, measurement, or observation
- Interpretation: what it may mean
- Confidence: 0.0-1.0
- Contradictions: E2, E5, or none
```

## Research Roles

Use specialist scouts only when warranted:

- Customer evidence scout
- Competitor and alternative scout
- Market timing scout
- Technical feasibility scout
- Claim verifier

Scouts extract and organize. They do not make the final venture decision.

## Claim Verification

Before writing a durable artifact, verify claims that are both checkable and decision-bearing:

- Current competitor pricing
- Product availability
- Regulations
- Market growth
- Vendor limitations
- Existing system behavior
- Customer counts or revenue
- Technical compatibility

Classify each claim:

- `confirmed`
- `refuted`
- `unverifiable`
- `stale`

Correct refuted claims. Label unverifiable claims as assumptions. Attach dates to time-sensitive evidence.

## Research Budget

Match depth to decision value:

- Quick: use provided evidence; no broad research.
- Standard: verify the few claims that could change the recommendation.
- Deep: use multiple dossiers and an independent claim-verification pass.

Do not conduct research for decoration. External evidence should change a decision, risk, score, or experiment.

## Synthesis Rule

The final artifact should contain:

- Distilled evidence
- Source pointer
- Confidence
- Strategic implication

It should not contain a raw dump of research notes.