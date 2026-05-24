---
name: product-strategy
description: Create or update the canonical PRODUCT_STRATEGY.md for a product or venture. Use when starting a product, changing direction, choosing a beachhead, clarifying the target problem, defining a right to win, setting product metrics, selecting active tracks, or grounding downstream Productocracy discovery, validation, design, and pulse workflows.
---

# Product Strategy

Create and maintain `PRODUCT_STRATEGY.md` as the short, durable strategy anchor for Productocracy OS.

Read `${CLAUDE_PLUGIN_ROOT}/skills/productocracy-os/SKILL.md`, then read:

- `references/workflow-lifecycle.md`
- `references/decision-provenance.md`
- `assets/templates/product-strategy.md`

## Boundaries

Strategy defines what the product is trying to accomplish and the coherent choices that guide it.

Do not turn the document into:

- A feature backlog
- A delivery schedule
- A broad mission statement with no tradeoffs
- A list of every customer
- A market-research dump

## Route

- If `PRODUCT_STRATEGY.md` does not exist, run the first strategy interview.
- If it exists and the user names a section, update that section only unless evidence requires connected changes.
- If it exists without a focus, summarize the current strategy and identify the weakest or stalest section.

## Strategy Interview

Ask one decision-changing question at a time. Capture the user's language, but push past vague answers.

Resolve:

1. **Target problem:** Which costly, risky, or desired change deserves ownership?
2. **Beachhead customer:** Who feels it most strongly, can act, and can be reached?
3. **Guiding approach:** What coherent method will solve it differently?
4. **Right to win:** Why is this team credible beyond enthusiasm?
5. **Value skew:** Which one attribute will dominate, supported by which two others?
6. **Business architecture:** How will value be captured and distributed?
7. **Control and moat intent:** What dependencies must be reduced and what asset should compound?
8. **Metrics:** Which outcome, activation, retention, economics, and moat metrics matter?
9. **Active tracks:** What 1-3 strategic workstreams are active?
10. **Not working on:** Which tempting areas are explicitly excluded?

## Quality Tests

A good strategy should pass:

- **Specificity:** A competitor could choose a different customer or approach.
- **Coherence:** Tracks reinforce the guiding approach.
- **Tradeoff:** The strategy excludes credible alternatives.
- **Measurability:** Metrics can reveal failure.
- **Control:** Critical external dependencies are visible.
- **Compounding:** The strategy identifies an asset or advantage that grows through use.

## Write Discipline

- Use `PRODUCT_STRATEGY.md` at the project root.
- Preserve strong existing sections during updates.
- Record `last_updated`.
- Use concise prose; strategy should remain quickly readable.
- Mark agent-proposed elements until the user approves them.
- When external facts are load-bearing, verify them before writing.

## Handoff

After writing, offer the valid next stage:

- Discover product opportunities
- Compare competing opportunities
- Validate a named opportunity
- Run a product pulse when operating data already exists

State that downstream Productocracy skills will read this file as grounding.