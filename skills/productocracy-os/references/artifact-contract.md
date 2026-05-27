# Productocracy Artifact Contract

Productocracy workflows should preserve decisions and evidence in durable, stage-aware artifacts rather than relying on chat history.

## Canonical Opportunity Record

Path:

```text
docs/productocracy/opportunities/YYYY-MM-DD-NNN-<topic>.md
```

Required frontmatter:

```yaml
---
artifact_contract: "productocracy-opportunity/v1"
opportunity_id: "OPP-YYYYMMDD-NNN"
title: "Short opportunity title"
stage: "discovery"
decision_status: "research"
created_at: "YYYY-MM-DD"
updated_at: "YYYY-MM-DD"
strategy_source: "PRODUCT_STRATEGY.md"
evidence_confidence: 0.0
---
```

Allowed `stage` values:

- `discovery`
- `evaluating`
- `validating`
- `designed`
- `launch-ready`
- `launched`
- `scaling`
- `archived`

Allowed `decision_status` values:

- `observe`
- `research`
- `validate`
- `prototype`
- `build`
- `productize`
- `launch`
- `scale`
- `pause`
- `reject`
- `archive`

Progress belongs in experiment logs, pulse reports, and operating systems. Do not use progress words such as `in-progress` or `completed` as product stages.

## Required Sections

A mature opportunity record may contain all sections below. Early-stage records include only what is known.

```text
# <Title>

## Goal Capsule
## Problem Contract
## Customer Contract
## Evidence Ledger
## Opportunity Evaluation
## Product Contract
## Business Contract
## Strategic Defense Contract
## Experiment Contract
## Risk Register
## Decision Log
## Next Gate
## Sources
```

### Goal Capsule

- Decision currently being made
- Product stage
- Active constraint
- Product authority or owner
- Open blocker

### Problem Contract

Define the customer's current reality, desired outcome, barrier, consequence, frequency, and trigger.

### Customer Contract

Define users, buyers, beneficiaries, approvers, blockers, and the beachhead segment.

### Evidence Ledger

Use append-only evidence entries:

```text
E1. [Date] [Evidence type] [Finding] [Source] [Confidence]
```

Do not rewrite old evidence to make the current thesis appear inevitable. Mark contradictions explicitly.

### Opportunity Evaluation

Record qualitative analysis and confidence-adjusted scores. Scores summarize the judgment; they do not replace evidence.

### Product Contract

Define the product promise, wedge, workflow, primitives, requirements, non-goals, time to value, and reason to switch.

### Business Contract

Define payer, value capture, pricing metric, packaging, unit economics, distribution, retention, and expansion.

### Strategic Defense Contract

Define control risks, dependency resilience, moat mechanisms, accumulation loops, counter-positioning, and clone responses.

### Experiment Contract

List high-risk assumptions, experiments, thresholds, and decision rules.

### Decision Log

Use stable decision entries:

```text
D1. [Date] [Provenance] Decision — rationale; rejected alternative
```

### Next Gate

Name the next decision gate, evidence required, owner, and review or kill condition.

## Stable IDs

Use these IDs when the artifact is Standard or Deep:

- `P<N>` — problem claim
- `C<N>` — customer or stakeholder
- `E<N>` — evidence
- `A<N>` — assumption
- `H<N>` — falsifiable hypothesis
- `X<N>` — experiment
- `D<N>` — decision
- `R<N>` — risk
- `M<N>` — moat mechanism
- `REQ<N>` — product requirement

Once assigned, IDs are never renumbered. Deletion leaves gaps. Splits preserve the original ID on the original concept and assign a new ID to the added concept.

## Readiness Rules

### Discovery Ready

- A specific problem and customer are named.
- Unknowns and assumptions are explicit.

### Evaluation Ready

- Current alternatives and desired outcome are documented.
- The dominant constraint is identified.

### Validation Ready

- The riskiest assumptions are falsifiable.
- Each active experiment has a threshold and decision rule.

### Design Ready

- Behavioral or payment evidence supports the need.
- Product promise, wedge, and success criteria are coherent.

### Launch Ready

- Product, business, distribution, trust, and operational contracts are sufficiently specified.
- The offer and activation path can be measured.

### Scale Ready

- Retention and economics are demonstrated.
- Acquisition and delivery are repeatable.
- Growth does not depend proportionally on founder labor.
- Use accumulates a defensible asset.

## Preservation Discipline

- Enrich the same opportunity record across stages.
- Preserve user-settled decisions unless new evidence invalidates them.
- Record material changes in the Decision Log.
- Do not silently turn an assumption into a fact.
- Do not overwrite contradicting evidence.
- Link separate PRDs, technical plans, reports, or dashboards from the canonical record instead of copying them wholesale.