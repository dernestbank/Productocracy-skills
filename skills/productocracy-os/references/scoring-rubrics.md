# Productocracy Scoring Rubrics

Use scores to summarize analyzed evidence. Never let scores substitute for research or judgment.

## 1. Scoring Standard

For each criterion provide:

- Raw score: 0-10
- Evidence confidence: 0.0-1.0
- Confidence-adjusted score: raw x confidence
- Evidence summary
- Main uncertainty
- Evidence that would change the score

### Raw Score Anchors

| Score | Meaning |
|---:|---|
| 0 | Contradicted, absent, or structurally impossible |
| 1-2 | Very weak |
| 3-4 | Weak, major gaps |
| 5 | Mixed or average |
| 6-7 | Promising with meaningful evidence |
| 8 | Strong |
| 9 | Exceptional and well supported |
| 10 | Rare, dominant, and proven at relevant scale |

### Confidence Anchors

| Confidence | Evidence state |
|---:|---|
| 0.1 | Founder intuition only |
| 0.3 | Anecdotes or weak secondary evidence |
| 0.5 | Repeated signals or credible research |
| 0.7 | Behavioral evidence, pilots, or direct workflow data |
| 0.9 | Repeated transactions, retention, or audited evidence |
| 1.0 | Robust, current, directly measured evidence |

## 2. Opportunity Scorecard

Score:

### Need — 25%

- Severity
- Frequency
- Urgency
- Existing spend or workaround
- Value of outcome

### Market — 15%

- Reachable segment
- Growth or durable demand
- Timing
- Customer accessibility
- Competitive whitespace

### Product — 15%

- Outcome clarity
- Time to value
- Reason to switch
- Usability
- Retention potential

### Business — 15%

- Willingness to pay
- Margin potential
- Revenue recurrence
- Expansion potential
- Distribution efficiency

### CENTS — 15%

- Control
- Entry
- Need
- Time
- Scale

### Defensibility — 10%

- Workflow depth
- Data
- Network effects
- Distribution
- Trust
- Ecosystem

### Execution — 5%

- Founder fit
- Technical feasibility
- Capital requirements
- Time to MVP
- Team capability

Default weighted score:

```text
Opportunity = Need*.25 + Market*.15 + Product*.15
            + Business*.15 + CENTS*.15
            + Defensibility*.10 + Execution*.05
```

Adjust weights only when the context clearly requires it, and state the change.

## 3. CENTS Scorecard

### Control

- Customer relationship
- Data ownership
- Product/IP ownership
- Distribution resilience
- Infrastructure portability
- Supplier redundancy
- Revenue concentration
- Key-person resilience

### Entry

- Technical difficulty
- Data access
- Workflow integration
- Distribution access
- Trust
- Regulation
- Network density
- Operational learning

### Need

- Severity
- Frequency
- Urgency
- Existing spend
- Economic consequence
- Strategic importance

### Time

Reverse-score founder dependency:

- Sales
- Delivery
- Support
- Expertise
- Relationships
- Decisions

A 10 means high time detachment, not high dependence.

### Scale

- Reach
- Value per customer
- Frequency
- Delivery leverage
- Geographic reach
- Expansion
- Replication

## 4. Moat Scorecard

- Customer value created by the moat
- Ownership
- Accumulation rate
- Replication cost
- Switching consequence
- Network strength
- Data uniqueness
- Distribution advantage
- Trust
- Durability

A moat score above 7 requires a demonstrated accumulation mechanism, not a future feature plan alone.

## 5. Product Quality Scorecard

- Correctness
- Usefulness
- Usability
- Accessibility
- Reliability
- Performance
- Security
- Privacy
- Explainability
- Interoperability
- Maintainability
- Recoverability
- Time to value
- Customer outcome

## 6. AI-Native Scorecard

- Workflow transformation
- Labor removed
- Decision improvement
- Tool integration
- Context and retrieval
- Memory usefulness
- Evaluation quality
- Human control
- Reliability and fallback
- Cost sustainability
- Data flywheel
- Provider resilience

Do not score generation quality alone.

## 7. Distribution Scorecard

- Customer presence
- Channel fit
- Access cost
- Conversion
- Customer quality
- Payback
- Control
- Scalability
- Compounding potential
- Durability

## 8. Business Model Scorecard

- Value alignment
- Payer clarity
- Pricing metric fit
- Gross margin
- Recurrence
- Expansion
- Cost to serve
- Payback
- Resilience
- Control

## 9. Venture Portfolio Scorecard

Score each venture on:

- Confidence-adjusted opportunity
- Strategic alignment
- Founder advantage
- Time requirement
- Capital requirement
- Revenue timing
- Scale
- Defensibility
- Control
- Synergy
- Learning value
- Downside
- Opportunity cost

### Expected-Value Layer

For material ventures calculate:

```text
EV = sum(probability x outcome) - expected capital/time cost
```

Use ranges instead of false precision.

## 10. Risk Score

For each risk:

```text
Risk priority = probability x impact x (1 - detectability)
```

Optionally multiply by irreversibility or speed of onset.

Use 0.0-1.0 normalized inputs or explain the chosen scale.

## 11. Decision Thresholds

These are defaults, not automatic rules.

| Adjusted overall score | Typical decision |
|---:|---|
| 0-2.9 | Reject or fundamentally reframe |
| 3.0-4.4 | Observe or research |
| 4.5-5.9 | Validate highest-risk assumptions |
| 6.0-7.2 | Prototype or paid pilot |
| 7.3-8.4 | Build with staged gates |
| 8.5-10 | Scale only if retention and economics are proven |

A high idea score does not authorize scaling without behavioral evidence.

## 12. Scorecard Output

Use a compact table:

| Category | Raw | Confidence | Adjusted | Evidence | Main gap |
|---|---:|---:|---:|---|---|

Then report:

- Weighted total
- Strongest factor
- Weakest factor
- Most uncertain factor
- Most decision-relevant experiment
- Final decision
