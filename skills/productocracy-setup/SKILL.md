---
name: productocracy-setup
description: Initialize or diagnose Productocracy OS inside a product repository. Use when the user wants to set up the plugin for a project, create its strategy and product-memory structure, check configuration, repair missing folders, or verify that Productocracy artifacts and local preferences are discoverable and safe.
---

# Productocracy Setup

Initialize the project-level operating system that allows Productocracy workflows to compound across sessions.

## Outcome

A healthy project has:

```text
PRODUCT_STRATEGY.md                         optional until strategy is defined
PRODUCT_CONCEPTS.md                         optional until vocabulary exists
.productocracy/config.local.example.yaml   committed example
.productocracy/config.local.yaml           optional, machine-local, gitignored
docs/productocracy/opportunities/
docs/productocracy/experiments/
docs/productocracy/pulses/
docs/productocracy/learnings/
docs/productocracy/handoffs/
```

## Procedure

1. Resolve the repository root. When not in a repository, use the current project directory and state that Git-specific checks were skipped.
2. Run `scripts/check_project.py` when available.
3. Present missing required structure and optional capabilities separately.
4. Create missing product-memory directories without asking when the user explicitly requested setup.
5. Copy `${CLAUDE_PLUGIN_ROOT}/skills/productocracy-os/references/config-template.yaml` to `.productocracy/config.local.example.yaml` when missing or stale.
6. Offer to create `.productocracy/config.local.yaml`. It starts as the commented example and is not required.
7. Ensure `.productocracy/config.local.yaml` is ignored. Add `.productocracy/*.local.yaml` to `.gitignore` only with approval unless the user asked for automatic setup.
8. Do not create empty strategy or concepts documents merely to satisfy a check. Recommend `product-strategy` for strategy. Create `PRODUCT_CONCEPTS.md` only when qualifying product vocabulary exists.
9. Run the health check again and report the result.

## Health Categories

- **Required:** plugin-readable project structure and writable artifact root.
- **Recommended:** strategy anchor, config example, Git ignore protection, project instructions mentioning product memory.
- **Optional:** web research, analytics, CRM, payments, email, issue tracker, and customer-feedback connectors.

Missing optional tools are not setup failures.

## Discoverability

When repository instructions such as `AGENTS.md` or `CLAUDE.md` exist, assess whether future agents can discover:

- `PRODUCT_STRATEGY.md`
- `docs/productocracy/`
- `PRODUCT_CONCEPTS.md`, when it exists

Propose the smallest informational addition. Do not overwrite or broadly restructure instruction files.

## Completion

Return:

- Project root
- Created or repaired paths
- Config state
- Discoverability state
- Optional integrations detected
- Recommended next workflow

Recommended next workflow is normally `product-strategy` for a new project or `product-discovery` when strategy already exists.