# Compounding Product Memory

Productocracy OS should make each product cycle improve future product decisions.

## Knowledge Stores

### Product Strategy

`PRODUCT_STRATEGY.md` is the current strategic anchor.

### Opportunity Records

`docs/productocracy/opportunities/` holds active and historical product theses, evidence, decisions, and gates.

### Experiment Logs

`docs/productocracy/experiments/` holds validation and optimization results.

### Product Pulses

`docs/productocracy/pulses/` forms a time series of product evidence, adoption, quality, economics, and risk.

### Product Learnings

`docs/productocracy/learnings/` stores reusable lessons.

### Product Vocabulary

`PRODUCT_CONCEPTS.md` stores project-specific product entities, stages, metrics, workflows, and named mechanisms. It is a glossary, not a strategy or specification.

## Learning Categories

Use the narrowest useful category:

- `customer-discovery`
- `problem-validation`
- `positioning`
- `product-design`
- `ai-native-design`
- `pricing`
- `distribution`
- `retention`
- `growth`
- `moats`
- `control-risk`
- `experimentation`
- `product-operations`
- `platform-strategy`
- `failure-patterns`

## One Learning Per Run

A learning should capture one reusable lesson. Do not combine unrelated discoveries merely because they occurred in the same session.

## Learning Contract

Recommended frontmatter:

```yaml
---
artifact_contract: "productocracy-learning/v1"
title: "Specific reusable lesson"
category: "customer-discovery"
created_at: "YYYY-MM-DD"
product: "Product name"
opportunity_ids: ["OPP-20260722-001"]
tags: ["interviews", "beachhead"]
evidence_ids: ["E4", "E9"]
confidence: 0.75
---
```

Body:

```text
# <Title>

## Context
## What We Believed
## What Happened
## Durable Learning
## When to Apply
## When Not to Apply
## Evidence
## Related Decisions and Artifacts
```

## Capture Test

A lesson is worth preserving when it changes one or more of:

- Which customer to target
- How the problem should be framed
- Which evidence is trustworthy
- How the product should work
- Which value attribute matters
- How the product should be priced or sold
- Which channel is viable
- What creates retention
- What creates control or defensibility
- How experiments should be designed
- What should not be repeated

Do not capture generic startup advice or facts already documented elsewhere.

## Overlap Discipline

Before creating a learning:

1. Search existing learning titles, tags, product, category, and evidence IDs.
2. If the same lesson exists, update it with fresher evidence and `last_updated`.
3. If related but distinct, create a new learning and cross-link it.
4. If several learnings now imply a broader rule, create or update a pattern document.

## Pattern Documents

Store generalized rules under:

```text
docs/productocracy/learnings/patterns/<topic>.md
```

Patterns require evidence from multiple cases. State where the pattern does not apply. Broad guidance becomes dangerous when it outlives the conditions that made it true.

## Discoverability

When product memory folders exist, project instructions should make them discoverable to future agents. Prefer a small informational entry in an existing repository map or documentation section.

## Retrieval Before Work

Before material strategy, validation, pricing, distribution, moat, or product-design work:

- Search opportunity records for the product and customer.
- Search learnings by category, tags, and problem.
- Read only the most relevant records.
- Cite which prior learning influenced the new decision.

## Reflection Cycle

At the end of a material workflow, ask internally:

- What assumption changed?
- What evidence proved misleading or useful?
- What mechanism worked?
- What would another product team benefit from knowing?
- Is this a product-specific fact, a reusable learning, or a broader pattern?

Capture only when the answer is durable and supported.