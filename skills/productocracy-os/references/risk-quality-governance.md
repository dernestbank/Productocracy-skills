# Risk, Trust, Quality, Metrics, and Governance

Use this module to identify failure modes, design trustworthy products, define quality gates, and create a disciplined product operating cadence.

## 1. Risk Categories

Audit:

- Problem risk
- Market timing
- Customer access
- Adoption
- Retention
- Pricing
- Distribution
- Product quality
- Technical feasibility
- AI/model risk
- Security
- Privacy
- Legal
- Regulatory
- Financial
- Operational
- Supplier
- Platform
- Infrastructure
- Key person
- Reputation
- Scale

## 2. FAILURE Framework

- **Failure mode:** what can go wrong?
- **Affected area:** customer, product, business, or ecosystem.
- **Impact:** severity.
- **Likelihood:** probability.
- **Urgency:** speed of response required.
- **Response:** prevention, mitigation, contingency, recovery.
- **Early warning:** observable leading indicator.

## 3. Risk Register

Use:

| Risk | Category | Cause | Probability | Impact | Detectability | Early warning | Prevention | Contingency | Owner |
|---|---|---|---:|---:|---:|---|---|---|---|

Prioritize risks with high impact, low detectability, and low reversibility.

## 4. Pre-Mortem

Assume the product failed within three years. Explain why across:

- Customers did not care
- Customers would not switch
- Product failed to deliver outcome
- Distribution was too expensive
- Retention was weak
- Margins collapsed
- Competition bundled the capability
- Regulation blocked use
- Technical complexity overwhelmed the team
- Founder became the bottleneck
- Trust was lost
- Company scaled before quality

Convert each plausible story into a leading indicator and mitigation.

## 5. Kill Criteria

Define objective conditions for stopping, pausing, or redesigning:

- Weak repeated problem evidence
- No behavioral commitment
- Unacceptable willingness to pay
- Unsustainable acquisition cost
- Low retention after defined iterations
- Infeasible technical performance
- Unacceptable safety or legal exposure
- Gross margin below threshold
- Founder dependence cannot be reduced
- No credible differentiation or distribution path

Kill criteria protect time and capital. They are not signs of failure.

## 6. TRUST Framework

### T — Transparency

Communicate capabilities, sources, limitations, and uncertainty.

### R — Reliability

Deliver consistent outcomes and graceful failure.

### U — User Control

Provide permission, approval, override, export, deletion, and reversal where relevant.

### S — Security

Protect data, identities, infrastructure, and tools.

### T — Traceability

Record sources, decisions, actions, changes, and accountability.

## 7. Trust Architecture

Define:

- Identity and authentication
- Authorization
- Data ownership
- Consent
- Encryption
- Retention and deletion
- Audit logs
- Provenance
- Verification
- Approval boundaries
- Rollback
- Incident response
- Service-level expectations
- Customer communication

## 8. AI Action Risk Levels

### Low

Suggestions, summaries, drafts, reversible local transformations.

### Medium

Tool actions with limited, reversible effects.

### High

Financial, legal, security, health, safety, irreversible, or externally consequential actions.

Higher risk requires stronger verification, human approval, access control, audit logs, monitoring, and fallback.

## 9. QUALITY Framework

- **Correctness:** does it produce the right result?
- **Usability:** can the intended customer complete the job?
- **Availability:** can customers depend on it?
- **Learnability:** can they understand it quickly?
- **Integrity:** is it secure, consistent, and trustworthy?
- **Time to value:** how quickly does benefit appear?
- **Yield:** does use produce measurable outcomes?

## 10. Quality Dimensions

Review:

- Functional correctness
- Customer usefulness
- Accuracy
- Reliability
- Performance
- Usability
- Accessibility
- Clarity
- Consistency
- Security
- Privacy
- Explainability
- Interoperability
- Maintainability
- Recoverability
- Supportability
- Delight

## 11. Quality Gates

1. **Works:** completes the core function.
2. **Usable:** target users can complete the workflow.
3. **Valuable:** produces the promised outcome.
4. **Reliable:** performs consistently under expected conditions.
5. **Trustworthy:** handles data, uncertainty, and failure responsibly.
6. **Scalable:** supports increased usage without quality collapse.
7. **Defensible:** usage accumulates strategic value.
8. **Extensible:** primitives support adjacent needs.

Do not pass a gate based on internal confidence alone. Define evidence.

## 12. Metrics Architecture

### North Star

Select one metric closely tied to customer value delivered.

### Input Metrics

Actions the team can influence directly.

### Output Metrics

Customer and business results.

### Guardrail Metrics

Quality, trust, cost, safety, and negative externalities.

### Learning Metrics

Evidence gained, assumptions resolved, and experiment velocity.

## 13. Metric Quality Test

A useful metric should be:

- Connected to value
- Clearly defined
- Measurable
- Difficult to game
- Timely
- Segmentable
- Actionable

Avoid vanity metrics such as total signups without activation or retention context.

## 14. Product Operating Cadence

### Weekly

- Customer insight review
- Experiment review
- Product metric review
- Quality and incident review
- Key risk review

### Monthly

- Roadmap and strategy review
- Competitive and market review
- Economic review
- Dependency review

### Quarterly

- CENTS audit
- Moat audit
- Portfolio allocation
- Platform readiness
- Kill, hold, build, or scale decisions

## 15. Decision Log

For important decisions record:

- Decision
- Date
- Owner
- Context
- Evidence
- Assumptions
- Alternatives
- Expected outcome
- Risks
- Review date
- Actual result

Decision logs prevent circular debate and improve organizational learning.

## 16. Governance Roles

Assign ownership for:

- Product outcome
- Customer research
- Technical architecture
- Data
- Security and privacy
- AI evaluation
- Financial model
- Legal and compliance
- Incident response
- Quality release gate

Small teams may combine roles, but responsibilities must remain explicit.

## 17. Incident Learning

After an incident capture:

- What happened
- Customer impact
- Detection gap
- Root causes
- Contributing conditions
- Immediate containment
- Recovery
- Long-term corrective action
- Owner and due date

Avoid blame-centered reviews. Focus on system improvement.

## 18. Required Output

1. Risk register
2. Pre-mortem
3. Kill criteria
4. Trust architecture
5. Quality scorecard and gates
6. North Star, input, output, and guardrail metrics
7. Governance responsibilities
8. Operating cadence
9. Decision and incident learning process
