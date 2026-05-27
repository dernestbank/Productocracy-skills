# Productocracy Lifecycle

Use this lifecycle to turn Productocracy OS from a one-off analysis into a durable product-building system.

## Lifecycle

```text
Strategy -> Discover -> Evaluate -> Validate -> Design -> Launch
         -> Pulse -> Improve -> Compound -> Strategy
```

Each stage should consume the durable artifact produced upstream, add only the decisions it owns, and hand the artifact to the next valid stage.

## Stages

### 1. Strategy

Create or update `PRODUCT_STRATEGY.md` as the product-level anchor.

It defines:

- Target problem
- Beachhead customer
- Guiding approach
- Right to win
- Strategic tradeoffs
- Key metrics
- Active product tracks
- Explicit non-goals

Do not place feature requirements or delivery schedules in the strategy document.

### 2. Discover

Create an opportunity record at:

```text
docs/productocracy/opportunities/YYYY-MM-DD-NNN-<topic>.md
```

Discovery owns:

- Signal and problem framing
- Customer and buyer hypotheses
- Desired progress
- Existing alternatives
- Initial assumptions
- Opportunity boundaries

Discovery does not claim market validation.

### 3. Evaluate

Evaluate the opportunity using:

- Need strength
- Opportunity quality
- CENTS
- Value skew
- Economics
- Distribution access
- Defensibility
- Execution risk

Update the same opportunity record. Do not create a competing evaluation document unless the user requests a separate executive memo.

### 4. Validate

Convert the highest-risk assumptions into experiment cards and evidence thresholds. Add evidence to the record rather than replacing previous beliefs silently.

Validation owns:

- Experiment design
- Customer research
- Offer tests
- Prototype tests
- Pricing tests
- Behavioral and payment evidence
- Gate decisions

### 5. Design

After the Need and Opportunity gates pass, enrich the record with:

- Product promise
- Wedge
- Workflow
- Product primitives
- Functional requirements
- AI-native architecture
- Trust controls
- Business model
- Distribution design
- Moat accumulation

### 6. Launch

Define:

- Beachhead offer
- Acquisition path
- Activation event
- Onboarding
- Success and failure signals
- Rollout boundaries
- Customer support and recovery

### 7. Pulse

Write time-windowed product reports to:

```text
docs/productocracy/pulses/YYYY-MM-DD_HH-MM.md
```

A pulse compares current evidence with the strategy and active opportunity records. It should surface what changed, what is uncertain, and what decision is now required.

### 8. Improve

Use product evidence to prioritize elimination, repair, enhancement, and defense. Improvement should be expressed as hypotheses and measurable outcomes, not a feature wishlist.

### 9. Compound

Capture one durable learning per run under:

```text
docs/productocracy/learnings/<category>/<slug>.md
```

Examples:

- Customer language that changed positioning
- A validation experiment that produced misleading evidence
- A pricing mechanism that improved conversion
- A distribution channel that failed
- A moat mechanism that accumulated real value
- A product-design pattern worth reusing

### 10. Strategy Refresh

When evidence invalidates the target problem, customer, approach, metric, or active tracks, update `PRODUCT_STRATEGY.md`. Do not let stale strategy silently govern downstream work.

## Depth Modes

### Quick

Use for a narrow decision with low ambiguity. Produce a compact analysis and update only the necessary artifact sections.

### Standard

Use for normal opportunity, product, validation, or improvement work. Cover customer, product, business, and strategy.

### Deep

Use for new ventures, major pivots, high-risk products, regulated markets, platforms, or cross-cutting product systems. Use evidence dossiers, specialist passes, and explicit review gates.

## Interaction Modes

### Interactive

Ask only decision-changing questions, one at a time. Preserve decisions already examined and chosen.

### Headless

Do not ask questions. Label unresolved items as assumptions, use conservative defaults, write the requested artifact, and return a structured terminal result.

## Stage Handoffs

After completing a stage, offer only valid next steps.

Examples:

- Strategy -> Discover or Compare opportunities
- Discover -> Pressure-test or Evaluate
- Evaluate -> Validate, Reframe, Observe, or Reject
- Validate -> Run another experiment, Prototype, Build, or Stop
- Design -> Review, Launch plan, or Technical planning
- Pulse -> Improve, Investigate, or Refresh strategy
- Compound -> Return to the active stage

Do not merely print a suggested command when the current platform can invoke the next skill directly.