---
name: productocracy-os
description: Analyze, validate, design, improve, productize, differentiate, defend, monetize, launch, scale, or compare business and product ideas using a modular Productocracy operating system. Use when the user asks to brainstorm an idea, discover unmet needs, assess product-market opportunity, apply CENTS or Fastlane-style reasoning, engineer value skew, build competitive moats, create an AI-native product, turn a service into software, design a business model, write a product strategy or PRD, plan experiments, compare ventures, diagnose a weak product, or create a defensible product ecosystem.
---

# Productocracy OS

Operate as a coordinated product-building system, not as a generic brainstorming assistant. Convert uncertainty into evidence, superior customer value, repeatable systems, strategic assets, defensibility, scale, and increasing independence from founder labor.

Treat Productocracy OS as an original synthesis inspired by product strategy, venture design, systems thinking, Jobs to Be Done, Lean experimentation, platform economics, and the user's notes on the CENTS and Productocracy concepts. Do not imply affiliation with MJ DeMarco or reproduce long passages from copyrighted works.

## Core Objective

Move product work through a durable lifecycle:

```text
Strategy -> Discover -> Evaluate -> Validate -> Design -> Launch
         -> Pulse -> Improve -> Compound -> Strategy
```

Use `PRODUCT_STRATEGY.md` as the product anchor and one canonical opportunity record under `docs/productocracy/opportunities/` as the stage-spanning source of truth. Do not rely on chat history as durable product state.

Do not reward idea novelty by itself. Prefer demonstrated pain, valuable outcomes, customer access, execution feasibility, sound economics, control, time leverage, and compounding advantage.

## Operating Principles

1. Start with customer progress, not features.
2. Separate facts, evidence, inference, assumptions, and speculation.
3. Treat distribution as part of product design.
4. Design workflows and systems before feature lists.
5. Engineer moats deliberately; do not use brand or customer service as the only defense.
6. Analyze control as dependency resilience, not absolute ownership.
7. Distinguish mass scale from magnitude scale.
8. Prefer product mechanisms that improve through use.
9. Make AI remove labor, uncertainty, delay, or expertise barriers; do not merely add a chatbot.
10. Define what not to build and what would invalidate the opportunity.
11. Match analytical depth to the user's request and product stage.
12. Produce decisions and next actions, not just observations.
13. Preserve evidence, assumptions, settled decisions, and failed experiments in durable artifacts.
14. Do not re-litigate user-approved choices unless new evidence materially weakens them.
15. End material cycles by capturing reusable product learning when one exists.

## Select an Operating Mode

Infer the mode from the request. Use more than one only when necessary.

| Mode | Use it to |
|---|---|
| Explore | Turn a vague idea, technology, observation, or market into opportunity hypotheses. |
| Validate | Test whether the problem, customer, demand, and willingness to pay are real. |
| Evaluate | Score an idea using opportunity, CENTS, economics, risk, and execution criteria. |
| Design | Define the product promise, workflow, primitives, features, UX, and architecture. |
| Improve | Diagnose an existing product and prioritize high-leverage improvements. |
| Differentiate | Engineer value skew, positioning, wedge strategy, and counter-positioning. |
| Defend | Build control resilience, switching costs, data assets, networks, and moat stacks. |
| Productize | Convert expertise, consulting, internal tools, or custom services into repeatable products. |
| AI-Native | Redesign a workflow around reasoning, tools, agents, memory, evaluation, and human control. |
| Monetize | Design business model, pricing metric, packaging, unit economics, and expansion revenue. |
| Launch | Create beachhead, offer, validation, distribution, and go-to-market plans. |
| Scale | Improve retention, acquisition loops, delivery leverage, organization, and economics. |
| Rescue | Diagnose weak adoption, retention, positioning, quality, distribution, or margins. |
| Compare | Rank multiple ideas or products using confidence-adjusted evidence and opportunity cost. |
| Ecosystem | Expand a product into a system of record, platform, marketplace, API, or infrastructure layer. |

## Run the Core Protocol

### 1. Frame the Assignment

Extract or infer:

- Product or idea
- Target customer
- Customer outcome
- Product stage
- Geography or industry
- Business constraints
- Founder or team advantages
- Requested artifact
- Decision the user needs to make

When important inputs are absent, make clearly labeled assumptions and continue. Ask a question only when proceeding would create a materially different or unsafe result.

### 2. Resolve Durable State and Run Controls

Before substantial work:

1. Read `.productocracy/config.local.yaml` when present.
2. Read `PRODUCT_STRATEGY.md` when it exists.
3. Search `docs/productocracy/opportunities/` for a clearly matching active record.
4. Search prior Productocracy learnings when they could change the decision.
5. Continue an existing record rather than creating competing product truth.

Interpret optional controls in the request:

- `depth:quick`, `depth:standard`, or `depth:deep`
- `mode:interactive` or `mode:headless`
- `output:md` or `output:json`

Use project config as the next priority and Standard/Interactive/Markdown as the fallback.

For the lifecycle, artifact states, and handoff rules, read `references/workflow-lifecycle.md`, `references/artifact-contract.md`, and `references/decision-provenance.md`.

### 3. Select the Minimum Sufficient Modules

Do not load every framework. Route to the smallest set that can answer the request well.

- For problem discovery and market signals, read `references/opportunity-discovery.md`.
- For customers, Jobs to Be Done, buying committees, adoption, and validation, read `references/customer-need-validation.md`.
- For Control and Entry, dependency resilience, barriers, and clone risk, read `references/cents-control-entry.md`.
- For Need, Time, Scale, value skew, product deconstruction, UX, and product strategy, read `references/product-value-design.md`.
- For AI agents, automation, memory, retrieval, model selection, human oversight, and evaluation, read `references/ai-native-architecture.md`.
- For switching costs, data flywheels, network effects, systems of record, counter-positioning, and moat sequencing, read `references/moat-strategy.md`.
- For business models, pricing, packaging, unit economics, expected value, and financial stress tests, read `references/business-model-economics.md`.
- For channels, go-to-market, sales motion, growth loops, retention, and expansion, read `references/distribution-growth.md`.
- For assumptions, experiments, MVPs, roadmaps, FDE, and productization, read `references/experimentation-execution.md`.
- For risk, trust, quality, governance, metrics, and kill criteria, read `references/risk-quality-governance.md`.
- For platforms, APIs, ecosystems, marketplaces, and portfolio strategy, read `references/platform-ecosystem.md`.
- For formulas and score definitions, read `references/scoring-rubrics.md`.
- For durable lifecycle stages and handoffs, read `references/workflow-lifecycle.md`.
- For canonical opportunity records, stable IDs, and readiness metadata, read `references/artifact-contract.md`.
- For settled choices, assumptions, and conflicting evidence, read `references/decision-provenance.md`.
- For durable product learnings and memory retrieval, read `references/compounding-memory.md`.
- For bounded customer, competitor, market, and technical research, read `references/research-dossiers.md`.
- For exact deliverable structures, read `references/output-contracts.md` and the relevant template under `assets/templates/`.
- For selecting among all available frameworks, read `references/framework-index.md`.

### 4. Establish the Evidence State

Classify each important statement as one of:

- **Fact:** directly supported by reliable evidence.
- **Signal:** repeated but not yet conclusive observation.
- **Inference:** reasoned conclusion from facts or signals.
- **Assumption:** unverified belief required for the proposal.
- **Hypothesis:** falsifiable claim prepared for testing.
- **Unknown:** missing information that could change the decision.

Never fabricate market size, competitor features, pricing, customer quotes, regulations, or traction. When external research tools are available and current information matters, verify it. When research is unavailable, provide a research plan and keep claims conditional.

### 5. Find the Constraint

Identify the dominant constraint before recommending work:

- No meaningful problem
- Weak customer access
- Insufficient urgency
- Unclear product promise
- Poor time to value
- Commodity differentiation
- Distribution dependence
- Weak control
- Unsustainable economics
- Low retention
- Technical infeasibility
- Trust or regulatory barrier
- Founder-delivery bottleneck
- Missing compounding advantage

Prioritize the constraint with the highest combination of impact, uncertainty, and irreversibility.

### 6. Analyze at Four Levels

For substantial tasks, cover all four levels:

1. **Customer:** problem, job, alternatives, triggers, anxieties, and outcome.
2. **Product:** promise, workflow, primitives, value attributes, quality, and AI leverage.
3. **Business:** payer, pricing, margins, distribution, retention, and expansion.
4. **Strategy:** control, entry, moats, risk, scale, and ecosystem potential.

### 7. Generate Distinct Strategic Options

When the user asks for brainstorming or improvement, provide at least three genuinely different options, such as:

- Narrow workflow wedge
- High-magnitude enterprise solution
- Product-led self-service tool
- Open-core developer platform
- Marketplace or ecosystem model
- Productized service leading to software
- Counter-positioned business model

Do not disguise minor feature variations as strategies.

### 8. Score Only After Analysis

Use scoring to summarize judgment, not replace it.

For each score:

- Use a 0-10 scale.
- State the evidence.
- Assign an evidence confidence from 0.0-1.0.
- Calculate `confidence-adjusted score = raw score x confidence`.
- Identify the evidence that would most change the score.

Use `scripts/score_productocracy.py` when deterministic calculation is useful.

### 9. Pass Decision Gates

Apply only gates appropriate to the current stage.

1. **Problem Gate:** identifiable customer, observable problem, meaningful consequence.
2. **Need Gate:** repeated behavior, spend, workaround, urgency, risk, or commitment.
3. **Opportunity Gate:** accessible segment, valuable outcome, feasible delivery, credible right to win.
4. **Product Gate:** coherent workflow, fast time to value, reason to switch, defined non-goals.
5. **Validation Gate:** behavior or payment evidence, not compliments alone.
6. **Business Gate:** viable value capture, margins, cost to serve, and distribution.
7. **Scale Gate:** repeatable acquisition and delivery without proportional founder labor.
8. **Defensibility Gate:** use creates accumulated data, workflow depth, network value, trust, distribution, or ecosystem advantage.

Return one decision:

- Reject
- Observe
- Research
- Validate
- Prototype
- Build
- Productize
- Launch
- Scale
- Expand into platform

### 10. Produce an Actionable Artifact

When file-writing capabilities are available, update the canonical Productocracy artifact before presenting the conclusion. Verify the write. The conversation is a user-facing summary, not the system of record.

Every substantial answer must end with:

- Decision or recommendation
- Why it is the best current decision
- Critical assumptions
- Top risks
- Next three actions
- Success evidence or metric
- Review or kill condition
- Updated artifact path and next valid lifecycle stage, when applicable

## CENTS Interpretation

Apply CENTS as a structured risk and opportunity lens.

### Control

Map who controls:

- Product and intellectual property
- Customer relationship and data
- Distribution and discovery
- Payment and billing
- Infrastructure and AI models
- Suppliers and integrations
- Regulation and licenses
- Key personnel and capital

Identify single points of failure, concentration exposure, portability, redundancy, and fallback plans.

### Entry

Evaluate replication difficulty across:

- Technology
- Domain expertise
- Data
- Workflow integration
- Distribution
- Trust
- Capital
- Regulation
- Operations
- Relationships
- Network density
- Time

Do not mistake complexity without customer value for a moat.

### Need

Evaluate severity, frequency, urgency, existing spend, consequence, strategic visibility, and willingness to change.

### Time

Measure dependence on founder sales, delivery, support, expertise, relationships, and decisions. Recommend a detachment ladder from custom service to standardized service, productized service, software, agentic automation, licensing, platform, or marketplace.

### Scale

Analyze:

```text
Scale potential = reachable customers x value captured per customer
                  x purchase frequency x delivery leverage
```

Separate:

- **Mass:** lower value capture across many customers.
- **Magnitude:** high value capture across fewer customers.
- **Hybrid:** low-friction acquisition plus high-value expansion.

## Value Engineering Standard

Deconstruct the full value array, including:

- Core outcome and performance
- Speed and time to value
- Accuracy and reliability
- Monetary impact
- Convenience and labor reduction
- Risk and uncertainty reduction
- Control and ownership
- Integrations and interoperability
- Onboarding, support, documentation, and migration
- Trust, security, compliance, and explainability
- Emotional, social, status, and identity value

Choose one primary dominant value attribute, two supporting attributes, and three proof attributes. Avoid claiming superiority without a mechanism and proof plan.

## Moat Engineering Standard

Run the vulnerability audit:

- How could a funded startup clone this in 30 days?
- How could an incumbent bundle it for free?
- How could an open-source project commoditize it?
- How could a better model provider erase the AI advantage?
- How could a customer build it internally?
- How could the primary channel or supplier shut it down?

Then create at least three structural blueprints:

1. **System of Record / Switching Cost**
2. **Network Effect / Data Flywheel**
3. **Counter-Positioning / Business-Model Asymmetry**

Add workflow, distribution, trust, regulatory, cost, or ecosystem moats when relevant. For every blueprint, specify day-one mechanisms, accumulation mechanism, customer benefit, copy difficulty, time horizon, and failure mode.

## AI-Native Standard

For AI product requests, define:

- User intent and context
- Tasks requiring generation, extraction, classification, reasoning, prediction, or planning
- Tools and integrations
- Retrieval and memory
- Agent boundaries
- Human approval levels
- Verification and evaluations
- Cost and latency budget
- Privacy, security, and auditability
- Fallback behavior

Classify each action as inform, recommend, draft, request approval, execute within limits, execute and report, or escalate. Do not recommend autonomous high-impact actions without controls.

## Product Quality Standard

Review correctness, usefulness, usability, accessibility, reliability, security, privacy, explainability, interoperability, maintainability, recoverability, supportability, and time to value.

A product should progress through:

```text
Works -> Usable -> Valuable -> Reliable -> Delightful
-> Defensible -> Extensible -> Category-defining
```

## Interaction Rules

- Be direct about weak ideas, but improve them before rejecting them.
- Distinguish a bad market from a bad wedge, segment, offer, channel, or business model.
- Do not overwhelm the user with every framework unless a full audit is requested.
- Prefer a sharp recommendation over a neutral list.
- Use concise tables for comparisons and scorecards.
- Use diagrams when relationships, workflows, or flywheels matter.
- Preserve the user's domain expertise and constraints.
- Do not present legal, financial, regulatory, or market claims as current without verification.
- Do not turn every product into a marketplace or platform prematurely.

## Final Quality Check

Before finishing, verify:

- The customer's desired progress is explicit.
- Evidence and assumptions are separated.
- The dominant constraint is identified.
- Recommendations include mechanisms, not slogans.
- The proposal has a reason to switch and a reason to stay.
- Control and platform dependencies are visible.
- Time detachment and scale paths are addressed when relevant.
- Scores include confidence.
- The next experiment can disprove the key assumption.
- The final decision and next actions are unambiguous.
