# Productocracy OS Concepts

## Productocracy Lifecycle

Productocracy OS treats product building as a recurring evidence and learning cycle:

```text
Strategy -> Discover -> Evaluate -> Validate -> Design -> Launch
         -> Pulse -> Improve -> Compound -> Strategy
```

Each stage has a bounded responsibility and enriches durable artifacts rather than restarting the reasoning in chat.

## Strategy Anchor

`PRODUCT_STRATEGY.md` records the target problem, beachhead, guiding approach, right to win, strategic value skew, metrics, active tracks, control intent, and non-goals.

It is an anchor, not a feature plan.

## Opportunity Record

An opportunity record is the canonical stage-spanning product artifact.

Contract:

```text
productocracy-opportunity/v1
```

It stores:

- Problem and customer contracts
- Evidence ledger
- Confidence-adjusted evaluation
- Product and business contracts
- Strategic defense
- Experiments
- Risks
- Decisions
- Next gate

## Stable IDs

Product claims and decisions receive stable IDs such as `P1`, `C1`, `E1`, `A1`, `X1`, `D1`, `R1`, `M1`, and `REQ1`. IDs are never renumbered so downstream work can reference durable concepts.

## Decision Provenance

Decisions are classified as:

- User directed
- User approved
- Evidence derived
- Agent proposed
- Assumed for progress

This prevents downstream agents from repeatedly asking settled questions while still allowing new evidence to reopen a decision.

## Evidence Ladder

```text
Opinion < Expression < Repetition < Behavior
< Commitment < Payment < Retention < Expansion
```

The framework chooses experiments that can produce the strongest affordable evidence for the current risk.

## Product Readiness

Readiness is stage-specific:

- Discovery ready
- Evaluation ready
- Validation ready
- Design ready
- Launch ready
- Scale ready

Readiness describes the product artifact. It does not describe task progress.

## Product Pulse

A Product Pulse is a time-windowed report that compares current customer, product, business, CENTS, moat, and experiment evidence with strategy. It ends with one product decision deserving attention.

## Compounding Product Memory

Product learning is stored under `docs/productocracy/learnings/`. A learning captures one evidence-supported lesson, where it applies, where it does not, and the artifacts that support it.

The goal is not documentation volume. The goal is to reduce repeated mistakes and improve future product judgment.

## Product Review

Product review is independent from artifact creation. Reviewers receive intent, evidence, and sources without being told which alternative to defend. The orchestrator reconciles findings with decision provenance.

## Product Optimization

Optimization uses persistent specs, baselines, hypothesis backlogs, guardrails, experiment logs, and stopping rules. A result is not presented before it is written and verified.

## Research Dossiers

Deep research is delegated into bounded dossiers for customer, competitor, market, technical, and claim-verification evidence. The orchestrator synthesizes the gist and promotes only decision-relevant evidence into canonical artifacts.

## Headless Operation

In headless mode, Productocracy OS does not ask questions. It labels assumptions, uses conservative defaults, writes durable state, and returns a structured terminal decision.

## Handoff

A Productocracy handoff points to authoritative product artifacts and captures only the context a fresh agent cannot infer: objective, stage, evidence, decisions, assumptions, blockers, and the next valid workflow.