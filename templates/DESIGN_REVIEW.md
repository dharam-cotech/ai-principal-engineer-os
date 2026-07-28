<!-- markdownlint-disable MD013 MD033 -->
# Design Review: <System or change>

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | <Name> |
| Reviewers | <Names or roles> |
| Review date | YYYY-MM-DD |
| Related project | <Link> |

## Executive summary

<Summarize the problem, proposed design, expected outcome, and most important trade-off
for a reader with limited context.>

## Context and problem

<Describe current behavior, users, pain points, evidence, and why a change is needed.>

## Goals

- <Measurable property or outcome>

## Non-goals

- <Adjacent concern intentionally excluded>

## Requirements

### Functional

- <Required behavior>

### Quality attributes

| Attribute | Requirement | Measurement |
| --- | --- | --- |
| Quality | <Threshold> | <Evaluation method> |
| Reliability | <SLO> | <Production signal> |
| Latency | <Threshold> | <Percentile and scope> |
| Cost | <Budget> | <Unit economics> |
| Security/privacy | <Requirement> | <Control or audit> |

## Proposed design

<Describe boundaries, components, responsibilities, interfaces, and data flow. Add a
diagram when it conveys relationships more clearly than prose.>

### AI-specific behavior

- **Model or service:** <Selection criteria and versioning approach>
- **Context and retrieval:** <Sources, ranking, freshness, permissions>
- **Prompt or adaptation:** <Ownership, testing, rollout>
- **Output handling:** <Validation, grounding, guardrails, user experience>
- **Feedback loop:** <Collection, review, and use>

### Engineering judgment for relevant quality attributes

For each relevant attribute, explain what it means in this system, why it matters now,
the minimum control required now, the more advanced production approach, and why that
advanced work is deferred. Ground the answer in current failure modes, scale
assumptions, operational requirements, and the simplest credible implementation. Do
not discuss attributes that are not relevant to the design.

### Data lifecycle

<Cover sources, consent or licensing, classification, transformation, storage,
retention, deletion, lineage, and access control.>

### Evaluation plan

<Define baselines, datasets, slices, metrics, human review, online evaluation, and
release gates. Include known blind spots.>

### Failure modes and recovery

| Failure mode | Detection | User impact | Mitigation or fallback |
| --- | --- | --- | --- |
| <Failure> | <Signal> | <Effect> | <Response> |

### Observability and operations

<Describe logs, metrics, traces, dashboards, alerts, version correlation, runbooks,
capacity, and on-call ownership.>

## Alternatives considered

| Alternative | Why it is credible | Why it was not selected |
| --- | --- | --- |
| <Alternative> | <Strength> | <Trade-off> |

## Security, privacy, and abuse analysis

<Identify trust boundaries, sensitive data, access paths, prompt injection or model
abuse scenarios, supply-chain risks, and required reviews.>

## Cost and capacity

<Estimate primary cost drivers, expected and peak load, scaling behavior, budget
guardrails, and material uncertainties.>

## Rollout and rollback

1. <Validation or staged rollout step>
2. <Monitoring and decision gate>
3. <Expansion step>

| Rollback | Definition |
| --- | --- |
| Trigger | <Observable condition> |
| Procedure | <Safe restoration path> |

## Open questions

| Question | Owner | Due date | Resolution |
| --- | --- | --- | --- |
| <Question> | <Owner> | YYYY-MM-DD | Open |

## Review decision

**Outcome:** Pending

- [ ] Approved
- [ ] Approved with follow-up
- [ ] Revise and return
- [ ] Rejected

### Required follow-up

- [ ] <Action, owner, and target date>
