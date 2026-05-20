---
name: product-pulse
description: Generate a time-windowed Productocracy product pulse from strategy, opportunity records, experiments, customer feedback, analytics, revenue, quality, and risk signals. Use when the user wants a weekly or monthly product review, evidence update, founder dashboard, launch readout, traction assessment, strategy drift check, or a concise decision-focused report on what changed.
---

# Product Pulse

Produce a compact report that reads product evidence like a founder and preserves a timeline of decisions.

Read the core Productocracy skill, then load:

- `references/workflow-lifecycle.md`
- `references/artifact-contract.md`
- `references/risk-quality-governance.md`
- `references/business-model-economics.md`
- `assets/templates/product-pulse.md`

## Sources

Read when available:

- `PRODUCT_STRATEGY.md`
- Active opportunity records
- Recent experiment logs
- Previous pulse reports
- Product analytics
- Customer feedback
- CRM and sales evidence
- Revenue or payment data
- Support and reliability signals

Use connected tools read-only unless the user explicitly requests a separate action.

## Time Window

Use the requested window. Otherwise prefer project config, then default to `30d`. State exact start and end dates.

## First Run

When pulse configuration is absent, infer seeds from strategy and ask only for missing decision-critical signals:

- Product name
- Primary customer-outcome metric
- Activation or value-realization metric
- Retention or repeated-use metric
- Revenue or willingness-to-pay metric
- Quality or trust metric
- Available data sources

Store optional machine-local preferences in `.productocracy/config.local.yaml`.

## Report Flow

### 1. Compare With Strategy

Identify whether evidence supports, weakens, or fails to address the target problem, customer, guiding approach, and active tracks.

### 2. Review Customer and Need

Surface repeated language, new behaviors, objections, urgency changes, and contradictions.

### 3. Review Product Outcomes

Report activation, value realization, retention, quality, trust, and major failure modes. Do not substitute usage volume for customer outcome.

### 4. Review Business and Distribution

Report willingness to pay, revenue, acquisition, channel performance, cost to serve, expansion, and sales-cycle evidence.

### 5. Review CENTS and Moats

Identify changes in control risk, copyability, founder-time dependence, scale constraints, switching value, data accumulation, network effects, distribution ownership, and trust.

### 6. Review Experiments

For each active experiment, show evidence, threshold, status, and decision. Flag experiments with no precommitted decision rule.

### 7. Recommend One Decision

Select the most important decision now. Avoid a dashboard with no conclusion.

## Write

Save to:

```text
docs/productocracy/pulses/YYYY-MM-DD_HH-MM.md
```

Keep the report compact. Link to source artifacts instead of duplicating them. Never persist customer PII, secret data, or raw private conversations.

## Handoff

Offer only actions implied by the pulse:

- Investigate a signal
- Run or revise an experiment
- Improve the product
- Review strategy
- Engineer a moat or control response
- Compound a durable learning

Do not automatically alter strategy or active opportunities from a pulse; route those changes through their owning workflows.