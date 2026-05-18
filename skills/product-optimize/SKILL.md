---
name: product-optimize
description: Run a persistent metric-driven Productocracy optimization loop for a product experience, onboarding flow, pricing offer, prompt, agent behavior, content system, acquisition funnel, retention mechanism, or other measurable product outcome. Use when the user wants iterative experiments, baseline measurement, hypothesis backlogs, scored variants, resumable experiment logs, or systematic improvement rather than a one-time brainstorm.
---

# Product Optimization Loop

Improve a measurable product outcome through explicit hypotheses, persistent experiment state, and precommitted stopping rules.

Read the core Productocracy skill, then load:

- `references/experimentation-execution.md`
- `references/risk-quality-governance.md`
- `references/decision-provenance.md`
- `references/compounding-memory.md`

## Persistence Rule

Conversation context is not the experiment database. Store durable state under:

```text
docs/productocracy/experiments/<optimization-name>/
```

Required files:

- `spec.yaml` — optimization objective and constraints
- `experiment-log.md` — append-only results and decisions
- `strategy-digest.md` — current learnings and untested frontier

Write and verify every result before presenting it.

## Phase 0: Define the Optimization Contract

Resolve:

- Product and opportunity
- Target outcome
- Primary metric and direction
- Guardrail metrics
- Evaluation method
- Baseline cohort or sample
- Mutable product surface
- Immutable constraints
- Experiment budget
- Stopping rules
- Human approval requirements

Use objective metrics when they accurately represent quality. Use a rubric or human/LLM judgment when proxy metrics can reward degenerate outcomes.

## Phase 1: Establish Baseline

1. Confirm measurement can be repeated.
2. Measure the baseline.
3. Record sample, date, method, metric values, and variance.
4. Write and read back the baseline.
5. Do not proceed when the metric is obviously unreliable or manipulable.

## Phase 2: Generate Hypotheses

Generate distinct mechanisms, not cosmetic variants. For each hypothesis record:

- Description
- Product mechanism
- Expected effect
- Evidence or rationale
- Required changes
- Risk
- Cost
- Priority
- Dependencies

Include options across elimination, simplification, value enhancement, trust, pricing, distribution, automation, and retention when relevant.

## Phase 3: Run Experiments

For each experiment:

1. Re-read current best and constraints from disk.
2. Change only the intended variable when feasible.
3. Apply guardrail checks first.
4. Measure the primary outcome.
5. Write the raw result immediately.
6. Compare against baseline and current best.
7. Classify as kept, reverted, inconclusive, degenerate, blocked, or failed.
8. Record alternative explanations and sample limitations.
9. Update the strategy digest.

Parallelize only experiments with independent product surfaces, cohorts, and data. Avoid exposing the same user cohort to conflicting tests without a valid design.

## Decision Rules

A result is a win only when:

- It passes all guardrails.
- It exceeds the minimum meaningful improvement.
- The measurement is sufficiently reliable.
- It does not damage a more important customer outcome.
- The mechanism is operationally and economically acceptable.

## Stopping Rules

Stop when any applies:

- Target reached
- Budget reached
- Maximum iterations reached
- Repeated plateau
- Evidence invalidates the product premise
- Guardrail harm
- No testable hypotheses remain
- User stops the loop

## Wrap-Up

Report:

- Baseline to final outcome
- Experiments run
- Kept and rejected mechanisms
- Guardrail effects
- Current best
- Remaining hypotheses
- Product and strategic implications
- Whether strategy or opportunity records should be updated

Offer to compound the winning or failure lesson into Productocracy memory.