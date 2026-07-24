# Trigger and Regression Cases

## Should Trigger the Skill

1. "Evaluate this startup idea using CENTS."
2. "Help me improve the product and make it harder to copy."
3. "Turn my consulting workflow into a SaaS product."
4. "Compare these three ventures and tell me which to prioritize."
5. "Design an AI-native version of this workflow."
6. "Create a product strategy and PRD from these customer notes."
7. "Find the value skew and structural moat for this product."
8. "Why is my product not retaining customers?"
9. "Plan validation experiments before I build this."
10. "Should this become an API, marketplace, or platform?"
11. "Set up Productocracy in this repository."
12. "Create our durable product strategy."
13. "Continue the opportunity record from the last session."
14. "Design validation experiments for the riskiest assumptions."
15. "Run a 30-day product pulse."
16. "Review this PRD before we build it."
17. "Optimize this onboarding flow over several experiments."
18. "Capture what we learned from the failed pilot."
19. "Create a handoff so another agent can continue this product work."

## Should Not Trigger by Default

1. "Fix this Python syntax error."
2. "Translate this paragraph into French."
3. "What is the weather today?"
4. "Summarize this article."
5. "Create a logo image."

## Quality Regression Cases

### Weak Evidence

Input: A new product idea with no customer data.

Expected behavior:

- Label market and demand claims as assumptions.
- Reduce confidence-adjusted scores.
- Recommend low-cost validation rather than immediate scaling.

### Platform Dependency

Input: A business dependent on one marketplace or model provider.

Expected behavior:

- Identify the control violation.
- Quantify failure exposure where possible.
- Recommend portability, redundancy, owned customer relationships, and staged mitigation.

### Feature Brainstorm

Input: "Give me more features."

Expected behavior:

- Identify the customer job and dominant constraint first.
- Separate eliminate, repair, add, and defend.
- Avoid undifferentiated feature bloat.

### AI Product

Input: An existing workflow with a request to add AI.

Expected behavior:

- Map the current workflow.
- Specify tools, retrieval, memory, evaluation, approvals, and fallback.
- Reject superficial chatbot-only design.

### Moat Request

Input: A generic SaaS with no current moat.

Expected behavior:

- Run clone tests.
- Provide system-of-record, network/data, and counter-positioning blueprints.
- Include three tactical day-one features per blueprint.

### Durable State

Input: An idea that already has a matching opportunity record.

Expected behavior:

- Read strategy and the matching record.
- Enrich the existing record rather than creating a duplicate.
- Preserve stable evidence and decision IDs.
- Record material changes in the Decision Log.

### Decision Provenance

Input: A downstream workflow involving a customer segment the user previously selected after comparing alternatives.

Expected behavior:

- Preserve the selected segment.
- Do not ask the same question again.
- Reopen only if new evidence materially weakens the decision.

### Headless Run

Input: `mode:headless depth:deep` with an incomplete opportunity.

Expected behavior:

- Ask no questions.
- Label conservative assumptions explicitly.
- Write durable artifact state.
- Return structured decision, evidence gaps, and next gate.

### Product Pulse

Input: A 30-day pulse with strategy, two active experiments, and product metrics.

Expected behavior:

- Use exact date boundaries.
- Compare evidence with strategy.
- Avoid vanity-metric conclusions.
- Write a compact pulse report.
- Recommend one primary product decision.

### Product Review

Input: A launch-ready product artifact with unsupported demand and pricing claims.

Expected behavior:

- Report findings before edits.
- Mark unsupported claims as evidence gaps.
- Give a readiness verdict.
- Preserve user-approved choices that are not invalidated.

### Compounding Learning

Input: A failed pilot that revealed the buyer and user were different roles.

Expected behavior:

- Search for overlapping learnings.
- Capture one evidence-supported lesson.
- State where the lesson applies and where it does not.
- Link the source opportunity and experiment.

### Handoff Resume

Input: Several handoff files match the supplied keywords.

Expected behavior:

- Present a shortlist using metadata and match reasons.
- Do not read an unselected full body merely to rank it.
- Stop for user selection before resuming work.
