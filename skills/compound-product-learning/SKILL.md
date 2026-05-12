---
name: compound-product-learning
description: Capture a recently discovered product, customer, validation, pricing, distribution, retention, moat, or product-operations lesson as durable Productocracy memory. Use when an experiment completed, an assumption was invalidated, a customer insight changed direction, a launch taught something reusable, a product decision worked or failed, or the user says to document what was learned.
---

# Compound Product Learning

Capture one reusable product lesson while the evidence and context are fresh.

Read the core Productocracy skill, then load:

- `references/compounding-memory.md`
- `references/artifact-contract.md`
- `references/decision-provenance.md`
- `assets/templates/product-learning.md`

## Preconditions

The learning should be:

- Based on observed evidence or a completed decision cycle
- Specific enough to guide future work
- Durable beyond the current conversation
- Distinct from generic startup advice

If the issue is still unresolved, update the active opportunity or experiment instead of manufacturing a lesson.

## One Learning Per Run

When several lessons exist, select the highest-leverage one and note the others as candidates. Run separately for each additional learning.

## Procedure

1. Identify the exact belief, decision, or mechanism being examined.
2. Resolve the supporting evidence and relevant opportunity IDs.
3. Search `docs/productocracy/learnings/` for semantic overlap.
4. If the same lesson already exists, update it with fresher evidence and `last_updated`.
5. Otherwise select the narrowest category and create a new learning.
6. State where the lesson applies and where it does not.
7. Link related strategy, opportunity, experiment, pulse, and decision artifacts.
8. Validate factual claims against available evidence.
9. Update `PRODUCT_CONCEPTS.md` only when a project-specific product term acquired a settled meaning.

## Confidence

Confidence reflects the evidence supporting the lesson:

- `0.2-0.4`: plausible observation from a small sample
- `0.5-0.7`: repeated evidence or a meaningful experiment
- `0.8-1.0`: repeated across cohorts, products, or time with few contradictions

Do not confuse importance with confidence.

## Categories

Use one of the categories defined in `references/compounding-memory.md`. Create a new category only when existing ones would materially misclassify the lesson.

## Write

Path:

```text
docs/productocracy/learnings/<category>/<slug>.md
```

The final document must explain:

- Context
- Prior belief
- What happened
- Durable learning
- Application boundaries
- Evidence
- Related artifacts

## Pattern Promotion

When multiple learnings support a broader rule, recommend or update a pattern document. Do not generalize from one incident.

## Completion

Report:

- Created or updated learning path
- Category
- Evidence and confidence
- Related opportunity or strategy
- Whether a pattern or stale-learning review is recommended

Do not add a generic next-step menu. The learning is a memory side effect; return control to the product workflow that produced it.