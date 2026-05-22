---
name: product-review
description: Run an independent multi-lens review of a Productocracy strategy, opportunity record, product concept, PRD, launch plan, pricing model, or existing product. Use when the user wants a pressure test, red-team review, investor-style critique, requirements review, evidence audit, product quality review, pre-launch review, or a report of high-confidence product risks before proceeding.
---

# Product Review

Review product work independently before the next expensive stage. Report findings first; do not silently rewrite product decisions.

Read the core Productocracy skill, then load:

- `references/artifact-contract.md`
- `references/decision-provenance.md`
- `references/risk-quality-governance.md`
- `references/scoring-rubrics.md`
- `references/output-contracts.md`

## Input

Accept:

- `PRODUCT_STRATEGY.md`
- Opportunity record
- Product strategy or PRD
- Validation plan
- Launch plan
- Pricing and business model
- Existing product description

When a canonical artifact exists, use it as the intent source and preserve stable IDs.

## Review Depth

- **Quick:** correctness and evidence review for a narrow artifact.
- **Standard:** core panel plus relevant conditional lenses.
- **Deep:** full adversarial review, claim verification, and cross-lens synthesis.

## Core Lenses

Always evaluate:

1. **Customer truth:** Is the customer, problem, trigger, and desired outcome specific and evidenced?
2. **Product coherence:** Do promise, wedge, workflow, requirements, and success criteria fit together?
3. **Business viability:** Is value capture credible, with pricing, distribution, retention, and economics?
4. **CENTS:** Are control, entry, need, time, and scale honestly addressed?
5. **Evidence integrity:** Are assumptions mislabeled as facts? Are scores confidence-adjusted?
6. **Failure and scope:** What could kill the product, and what is unnecessary?

## Conditional Lenses

Add only when material:

- AI-native architecture and evaluation
- Trust, safety, security, privacy, or regulation
- Enterprise buying committee and implementation
- Marketplace and network effects
- Platform and API strategy
- Pricing and unit economics
- Distribution and growth loops
- Product quality and UX
- FDE productization
- Moat and control dependency

## Reviewer Independence

Specialist reviewers should receive the artifact, objective, evidence, and relevant sources. Do not tell them which user-approved alternative they are expected to defend. The orchestrator reconciles findings with decision provenance afterward.

## Finding Contract

Every actionable finding must include:

- Stable finding ID
- Severity: `P0`, `P1`, `P2`, or `P3`
- Lens
- Artifact section or ID
- Claim
- Evidence
- Consequence
- Recommended action
- Confidence
- Owner: product, research, engineering, legal, growth, or founder

Severity:

- `P0`: invalidates the product or creates unacceptable harm
- `P1`: likely to cause major failure or wasted investment
- `P2`: meaningful weakness or missing evidence
- `P3`: improvement opportunity

## Synthesis

Merge duplicates and distinguish:

- Defects
- Unsupported assumptions
- Strategic disagreements
- Already-rejected alternatives
- Missing evidence
- Scope expansion
- Advisory improvements

Promote confidence when independent lenses corroborate the same issue.

## Output

Return:

1. Verdict: ready, ready with fixes, not ready, or insufficient evidence
2. Coverage and skipped lenses
3. Actionable findings ordered by severity and confidence
4. Evidence gaps
5. Strong decisions worth preserving
6. Recommended gate
7. Residual risks

Do not apply edits by default. When the user asks to apply findings, preserve settled decisions and record material changes in the artifact Decision Log.