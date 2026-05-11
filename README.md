# Productocracy OS

Productocracy OS is a portable ChatGPT/Codex Agent Skill and Claude Code plugin for turning ideas, services, research, technologies, and existing products into validated, differentiated, defensible, and scalable product systems.

Version 0.2 adds a durable product-building lifecycle. Each stage reads and enriches canonical product artifacts so strategy, evidence, experiments, decisions, and lessons compound across sessions.

## Philosophy

```text
Strategy -> Discover -> Evaluate -> Validate -> Design -> Launch
         -> Pulse -> Improve -> Compound -> Strategy
```

The product system should make every subsequent product decision easier through:

- Durable strategy and opportunity records
- Explicit evidence and assumption ledgers
- Decision provenance
- Readiness gates
- Persistent experiments
- Product pulse reports
- Reusable product learnings
- Session handoffs

## Core Project Artifacts

When initialized inside a product repository:

```text
PRODUCT_STRATEGY.md
PRODUCT_CONCEPTS.md
.productocracy/config.local.example.yaml
.productocracy/config.local.yaml
docs/productocracy/opportunities/
docs/productocracy/experiments/
docs/productocracy/pulses/
docs/productocracy/learnings/
docs/productocracy/handoffs/
```

The canonical opportunity record uses the `productocracy-opportunity/v1` contract and evolves from discovery through validation, design, launch, and scale.

## Plugin Structure

```text
.claude-plugin/                 Claude plugin and marketplace metadata
.codex-plugin/                  Codex plugin metadata
skills/productocracy-os/        Portable ChatGPT skill and core framework library
skills/productocracy-setup/     Project initialization and health checks
skills/product-strategy/        Durable strategy anchor
skills/product-discovery/       Opportunity discovery and records
skills/product-validation/      Experiments and evidence gates
skills/product-review/          Independent multi-lens review
skills/product-optimize/        Persistent metric-driven optimization
skills/product-pulse/           Time-windowed founder product reports
skills/compound-product-learning/ Reusable product learning
skills/product-handoff/         Cross-session continuity
agents/                         Claude specialist agents
commands/                       Claude slash commands
examples/                       Example prompts
tests/                          Regression fixtures
dist/                           Generated installation packages
```

## Claude Code Commands

### Product lifecycle

```text
/productocracy-setup
/product-strategy
/product-discovery
/product-validation
/product-review
/product-optimize
/product-pulse
/compound-product-learning
/product-handoff
```

### Specialist workflows

```text
/productocracy
/evaluate-idea
/improve-product
/engineer-moat
/compare-ventures
/ai-native-product
/productize-service
```

## Quick Start

### Claude Code

```powershell
claude --plugin-dir "D:\01code\MCPs\skills\Personal_set\Productocrcy_skills"
```

Then initialize a product repository:

```text
/productocracy-setup
/product-strategy
/product-discovery A cloud deployment platform for algorithmic trading bots
```

### ChatGPT

Upload:

```text
dist/productocracy-os-chatgpt.zip
```

Example:

```text
Use $productocracy-os in depth:deep mode. Continue the matching opportunity record, pressure-test the beachhead, and design the first three evidence-producing experiments.
```

### Codex

Use the complete suite ZIP or install the `skills/` directory:

```text
dist/productocracy-os-codex-plugin.zip
```

The canonical skill remains available as `$productocracy-os`.

## Build and Validate

From the repository root:

```powershell
python skills/productocracy-os/scripts/validate_package.py
python skills/productocracy-os/scripts/package_skill.py
```

Generated packages:

```text
dist/productocracy-os-chatgpt.zip
dist/productocracy-os-claude-plugin.zip
dist/productocracy-os-codex-plugin.zip
```

## Project Health Check

```powershell
python skills/productocracy-setup/scripts/check_project.py <product-repository>
```

## Artifact Validation

```powershell
python skills/productocracy-os/scripts/validate_product_artifact.py <artifact.md>
```

## Deterministic Scoring

```powershell
python skills/productocracy-os/scripts/score_productocracy.py tests/sample-scorecard.json --format markdown
```

## Design Principles

- Customer progress before features
- Evidence before conviction
- Strategy before feature planning
- One canonical opportunity record
- Stable decision and evidence IDs
- Distribution as product architecture
- Confidence-adjusted scoring
- Structural moats rather than slogans
- Ethical switching value based on accumulated customer benefit
- AI that transforms workflows rather than adding superficial chat
- Independent review before expensive stages
- Product memory before conversation memory
- Explicit control, risk, quality, and kill criteria

## Attribution

Productocracy OS is an original synthesis of the user's Productocracy notes with modern product strategy, venture design, Jobs to Be Done, experimentation, product operations, platform economics, systems thinking, and AI-native architecture. It is not affiliated with MJ DeMarco and should not be represented as an official implementation of his work.
