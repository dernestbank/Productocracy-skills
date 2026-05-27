# Decision Provenance

Productocracy OS must remember not only what was decided, but how the decision acquired authority.

## Provenance Classes

### User Directed

The user explicitly chose a direction without requesting comparison.

Render as:

```text
[user-directed]
```

Challenge once when material evidence suggests a serious downside. Otherwise preserve it.

### User Approved

The system presented meaningful alternatives and tradeoffs, and the user chose one.

Render as:

```text
[user-approved: chosen over <alternative> because <reason>]
```

Do not re-ask downstream.

### Evidence Derived

The decision follows from verified evidence and an explicit decision rule.

Render as:

```text
[evidence-derived: E3, E7; threshold X2 passed]
```

### Agent Proposed

The system recommended the decision, but the user has not approved it and evidence is incomplete.

Render as:

```text
[agent-proposed]
```

Never promote this to settled merely because it was written into an artifact.

### Assumed for Progress

Headless mode or missing information required a conservative assumption.

Render as:

```text
[assumed-for-progress: validate before <gate>]
```

## Settlement Test

A decision is settled only when one of these is true:

- The user examined alternatives and chose.
- The user explicitly directed the choice after the consequence was surfaced.
- A documented evidence threshold mechanically determines the choice.

A founder assertion that has not been examined is a directive, not validated truth. Challenge it once at the stage where it matters.

## Contradiction Ladder

When new evidence conflicts with a settled decision:

1. **Minor tension:** preserve the decision and record the caveat.
2. **Material weakness:** surface the conflict and recommend review.
3. **Invalidating evidence:** stop the dependent workflow and mark the decision blocked.

Never silently work around an invalidated product decision.

## Handoff Rules

Downstream skills receive:

- Settled decision
- Provenance class
- Rejected alternative
- One-line rationale
- Contradicting evidence, if any

Do not pass persuasive advocacy that could anchor independent reviewers. Review agents should see the product intent and evidence, while the orchestrator alone reconciles their findings with settled decisions.

## Artifact Format

```text
D4. 2026-07-22 [user-approved: chosen over services-only because recurring workflows can be standardized]
Build a productized-service wedge before full self-service software.
```

## Review Discipline

A product critic may challenge every decision on the merits. The final orchestrator must then distinguish:

- A real defect or invalidating assumption
- A reasonable alternative already rejected
- A preference disagreement
- New evidence requiring re-opening

This prevents both failure modes: endlessly re-litigating settled choices and blindly protecting bad choices from new evidence.