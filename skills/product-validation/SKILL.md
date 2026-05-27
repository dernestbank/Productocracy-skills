---
name: product-validation
description: Design, run, interpret, or document evidence-producing experiments for a Productocracy opportunity. Use when the user wants customer interviews, landing-page tests, concierge MVPs, paid pilots, pricing tests, prototype tests, letters of intent, demand validation, retention tests, experiment backlogs, evidence thresholds, pivot rules, or a go/no-go decision before building.
---

# Product Validation

Convert uncertainty into decision-grade evidence. Compliments, survey enthusiasm, and founder conviction do not count as strong validation.

Read the core Productocracy skill, then load:

- `references/artifact-contract.md`
- `references/decision-provenance.md`
- `references/customer-need-validation.md`
- `references/experimentation-execution.md`
- `references/research-dossiers.md` when external evidence matters
- `assets/templates/opportunity-record.md`

## Input

Prefer a canonical opportunity record. When none exists, accept a clear idea or problem and create the minimum discovery context required before experiments.

## Validation Flow

### 1. Resolve the Decision

Name the decision the evidence must support:

- Continue research
- Prototype
- Build
- Productize
- Launch
- Change segment
- Change offer
- Change pricing
- Pause or reject

### 2. Rank Assumptions

For each assumption, score:

- Damage if false
- Uncertainty
- Cost of testing
- Time to evidence
- Irreversibility

Test the highest combination of impact and uncertainty first.

### 3. Choose the Evidence Type

Prefer the strongest affordable evidence:

```text
Opinion < Expression < Repeated Pattern < Behavior
< Commitment < Payment < Retention < Expansion
```

Match experiment to risk:

- Problem risk -> interviews, observation, complaint analysis
- Demand risk -> waitlist, pre-sale, letter of intent, offer test
- Product risk -> prototype, concierge MVP, usability test
- Pricing risk -> paid pilot, offer comparison, procurement test
- Retention risk -> repeated-use cohort or longitudinal pilot
- Distribution risk -> channel test with actual acquisition cost
- Technical risk -> proof of concept and quality evaluation

### 4. Write Experiment Cards

Every active experiment requires:

- `X<ID>`
- Assumption and hypothesis
- Target participant
- Method
- Evidence captured
- Success threshold
- Failure threshold
- Decision rule
- Cost and time cap
- Owner
- Ethical and privacy constraints

Do not use vague outcomes such as “positive feedback.”

### 5. Instrument Before Running

Define events, source of truth, sample boundaries, exclusions, and how contradictory evidence will be retained.

### 6. Interpret Results

Separate:

- What happened
- What the evidence supports
- What remains unknown
- Alternative explanations
- Sample and selection bias
- Decision implied by the precommitted rule

Do not move thresholds after seeing results merely to preserve the idea.

### 7. Update the Opportunity Record

Append evidence entries and experiment results. Update confidence and decision status. Preserve failed experiments and invalidated assumptions.

Set `stage: validating` while evidence is being gathered. Advance only when the relevant gate passes.

## Gate Rules

### Need Gate

Require meaningful repeated behavior, spend, workaround, urgency, risk, or commitment.

### Product Gate

Require evidence that the proposed workflow produces the promised outcome and a credible reason to switch.

### Business Gate

Require viable value capture, willingness to pay, acceptable cost to serve, and a reachable distribution path.

### Scale Gate

Require retention, repeatable acquisition, repeatable delivery, and improving founder-time leverage.

## Terminal Decision

Return exactly one primary recommendation:

- Continue research
- Run another experiment
- Prototype
- Build
- Productize
- Launch
- Reframe
- Pause
- Reject

Include the evidence, confidence, next three actions, and review or kill condition.

## Handoff

When a gate passes, offer the next valid Productocracy stage. When it fails, offer reframe, targeted research, or archive—not feature expansion.