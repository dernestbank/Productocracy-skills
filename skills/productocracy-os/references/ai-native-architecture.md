# AI-Native Product Architecture

Use this module when AI should transform a product's workflow, judgment, interface, economics, or scalability.

## 1. AI-Native Test

A product is AI-native when AI changes at least one structural property:

- Work that can be completed
- Expertise required
- Time to value
- Cost to serve
- Personalization
- Decision quality
- Interface
- Automation level
- Reach
- Learning rate

A chatbot attached to an unchanged workflow is not sufficient.

## 2. AI TRANSFORM Framework

### T — Tasks

Identify tasks involving:

- Writing or generation
- Extraction
- Classification
- Search
- Reconciliation
- Transformation
- Monitoring
- Planning
- Coordination

### R — Reasoning

Identify judgments involving:

- Diagnosis
- Comparison
- Prioritization
- Recommendation
- Optimization
- Scenario analysis
- Root-cause analysis
- Policy interpretation

### A — Automation

Identify multi-step processes that can be executed through tools and rules.

### N — Natural Interfaces

Consider:

- Text
- Voice
- Image
- Video
- Document
- Diagram
- Code
- Sensor data

### S — Synthesis

Combine fragmented information into an actionable model, decision, report, or plan.

### F — Feedback

Capture corrections, acceptance, outcomes, and human preferences.

### O — Orchestration

Coordinate models, tools, APIs, data sources, people, approvals, and workflows.

### R — Retrieval

Find relevant internal or external knowledge at execution time.

### M — Memory

Retain durable context about users, organizations, products, decisions, and prior outcomes with appropriate consent and controls.

## 3. AI Capability Map

Classify each capability:

- Generate
- Extract
- Classify
- Retrieve
- Reason
- Predict
- Optimize
- Personalize
- Automate
- Coordinate
- Learn

For each, define input, output, quality threshold, failure consequence, and fallback.

## 4. Agent Capability Ladder

0. **Static tool:** deterministic operation.
1. **Assistant:** responds to a direct request.
2. **Copilot:** recommends inside a workflow.
3. **Operator:** executes approved actions.
4. **Agent:** plans and completes multi-step work.
5. **Multi-agent system:** coordinates specialized roles.
6. **Bounded autonomous system:** continuously operates under policies, budgets, and escalation rules.

Use the lowest level that produces sufficient value. More autonomy increases evaluation, trust, security, and failure-recovery requirements.

## 5. Agent Architecture

Define:

```text
Intent
-> Context acquisition
-> Plan
-> Tool selection
-> Execution
-> Observation
-> Verification
-> Approval or escalation
-> Result
-> Feedback and memory
```

### Agent Contract

For each agent specify:

- Mission
- Trigger
- Inputs
- Allowed tools
- Prohibited actions
- Planning horizon
- Output schema
- Verification checks
- Confidence policy
- Approval policy
- Budget
- Timeout
- Retry behavior
- Escalation path
- Memory writes
- Audit events

## 6. Human-Control Matrix

Classify actions as:

1. Inform
2. Recommend
3. Draft
4. Request approval
5. Execute within explicit limits
6. Execute and report
7. Escalate on exception

Choose based on reversibility, impact, uncertainty, sensitivity, and legal or financial consequence.

Never default high-impact actions to full autonomy.

## 7. Context Architecture

Separate:

- Session context
- User preferences
- Organization policy
- Product or project state
- Retrieved knowledge
- Tool observations
- Long-term memory
- Temporary working memory

Define source priority and conflict handling. Do not let model-generated claims silently override source data.

## 8. Retrieval Design

Determine:

- What knowledge must be retrieved?
- Which sources are authoritative?
- What freshness is required?
- How are permissions enforced?
- How is relevance measured?
- How are citations or provenance shown?
- What happens when sources conflict?
- What happens when nothing is found?

Use retrieval only when it improves accuracy or context; do not add it by default.

## 9. Memory Design

For every memory category define:

- Purpose
- Owner
- Consent
- Retention
- Update rule
- Deletion rule
- Sensitivity
- Confidence
- Source
- User visibility

Avoid storing transient, sensitive, or inferred personal information without a clear reason and permission.

## 10. Tool Design

A good tool is:

- Narrowly scoped
- Clearly named
- Typed
- Idempotent where possible
- Observable
- Permission-aware
- Reversible where possible
- Explicit about errors
- Stable in output shape

Separate read tools from write tools. Require approval for consequential writes unless a bounded policy authorizes them.

## 11. Model Strategy

Select models based on:

- Reasoning complexity
- Latency
- Cost
- Context size
- Multimodality
- Tool use
- Structured output reliability
- Privacy and deployment
- Availability

Use routing when different tasks have different requirements. Design provider abstraction only when dependency risk or economics justify the added complexity.

## 12. Evaluation Pyramid

### Level 1: Deterministic Checks

- Schema validity
- Required fields
- Calculations
- Tool execution success
- Policy constraints

### Level 2: Golden Cases

Known inputs with expected characteristics or outputs.

### Level 3: Rubric Evaluation

Human or model-graded criteria such as completeness, correctness, usefulness, and clarity.

### Level 4: Adversarial Cases

Prompt injection, missing data, ambiguity, conflicting sources, unsafe requests, and tool failures.

### Level 5: Online Outcomes

Task completion, corrections, approval rate, retention, financial result, and incident rate.

## 13. Quality Metrics

Track:

- Task success
- Factual accuracy
- Citation or provenance coverage
- Tool success
- Human correction rate
- Approval rate
- Escalation rate
- Hallucination rate
- Latency
- Cost per successful workflow
- User trust
- Retention
- Business outcome

## 14. Cost-Latency-Quality Budget

For every workflow, define:

- Maximum acceptable latency
- Maximum expected cost
- Required quality
- Number of model calls
- Retrieval cost
- Tool cost
- Human-review cost
- Retry budget

Optimize cost per successful outcome, not cost per token alone.

## 15. Failure Modes

Audit:

- Hallucination
- Unsupported confidence
- Tool misuse
- Permission bypass
- Prompt injection
- Stale context
- Memory contamination
- Infinite loops
- Excessive cost
- Latency spikes
- Model outage
- Partial execution
- Silent failure
- Irreversible action
- Sensitive-data leakage
- Automation bias

For each, define detection, containment, fallback, and recovery.

## 16. Trust Triangle

Balance:

- **Capability:** useful power.
- **Control:** user and policy authority.
- **Confidence:** calibrated reliability and evidence.

High capability without control is unsafe. High control without capability is low value. High apparent confidence without evidence is untrustworthy.

## 17. AI Moat Test

Foundation-model access alone is not a moat. Look for:

- Proprietary workflow data
- Outcome feedback
- Domain-specific evaluations
- Tool and integration depth
- Customer-specific context
- Distribution
- Trusted deployment
- Human expert network
- Workflow ownership
- Operational learning

## 18. AI-Native Output

Produce:

1. Existing workflow
2. AI transformation opportunities
3. Capability map
4. Agent architecture
5. Tools, retrieval, and memory
6. Human-control matrix
7. Evaluation plan
8. Cost-latency-quality budget
9. Failure and fallback design
10. Data and moat flywheel
11. MVP sequence
