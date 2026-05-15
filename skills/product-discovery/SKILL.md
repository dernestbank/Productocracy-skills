---
name: product-discovery
description: Explore an idea, complaint, technology, service, research result, or market signal and turn it into a durable Productocracy opportunity record. Use when the user wants to brainstorm what to build, identify unmet needs, map customers and alternatives, choose a beachhead, pressure-test an idea before evaluation, or resume discovery from an existing opportunity artifact.
---

# Product Discovery

Transform a raw signal into a specific, evidence-aware opportunity record without prematurely claiming validation.

Read the core Productocracy skill, then load:

- `references/workflow-lifecycle.md`
- `references/artifact-contract.md`
- `references/decision-provenance.md`
- `references/opportunity-discovery.md`
- `references/customer-need-validation.md`
- `references/research-dossiers.md` for Deep work
- `assets/templates/opportunity-record.md`

## Source Resolution

1. Read `PRODUCT_STRATEGY.md` when it exists.
2. Search `docs/productocracy/opportunities/` for a clearly matching active record.
3. When a matching record exists, continue it rather than creating a duplicate.
4. When several records could match, present a short shortlist.
5. Otherwise create a new record with `stage: discovery`.

## Scope

Classify the run:

- **Quick:** narrow problem or improvement with clear customer.
- **Standard:** normal product or venture discovery.
- **Deep:** new venture, product pivot, broad ecosystem, high-risk market, or weakly understood domain.

## Discovery Flow

### 1. Frame the Signal

Capture source, intensity, affected group, consequence, current action, and durability.

### 2. Define the Problem

Resolve:

- Person or organization
- Current reality
- Desired outcome
- Barrier
- Loss or consequence
- Frequency and trigger
- Existing workaround

Do not accept solution-shaped problem statements without examining the underlying job.

### 3. Map the Customer System

Identify user, buyer, beneficiary, approver, administrator, influencer, and blocker where relevant.

### 4. Pressure-Test the Opening

Probe only real gaps:

- Is this observed or imagined?
- What concrete behavior shows the problem matters?
- Why now?
- What would make the proposed solution unnecessary?
- Is the customer accessible?
- Is the pain tied to a budget, risk, revenue, or strong desire?

Ask one question at a time in interactive mode. In headless mode, record unresolved points as assumptions.

### 5. Generate Distinct Opportunity Shapes

When multiple paths remain, provide 2-3 options that differ in product shape or market entry, such as:

- Narrow workflow wedge
- High-magnitude enterprise solution
- Productized service
- Self-service software
- Developer infrastructure
- Marketplace or ecosystem

Include at least one non-obvious option based on inversion, cross-domain transfer, or constraint removal.

### 6. Converge

Recommend one opportunity shape and define:

- Beachhead
- Desired outcome
- Reason to switch
- Initial value skew
- Critical assumptions
- Explicit non-goals

### 7. Write the Record

Write or update the canonical opportunity record. Populate only sections supported by current evidence. Use stable IDs for Standard and Deep work.

Set:

- `stage: discovery`
- `decision_status: research` or `validate`
- honest `evidence_confidence`

## Readiness Check

Discovery is complete when:

- A specific customer and problem are named.
- Desired progress and current alternative are clear.
- Scope and non-goals are explicit.
- Assumptions are separated from evidence.
- The next decision gate is defined.

## Handoff

Offer only valid next steps:

- Evaluate the opportunity
- Pressure-test the opportunity record
- Create validation experiments
- Continue clarifying discovery
- Archive or reject the opportunity

Pass the opportunity record path to the selected workflow.