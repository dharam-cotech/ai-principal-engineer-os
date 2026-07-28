# AI Engineering Bible

## Purpose

This document is the evolving reference for engineering AI systems well. It should
capture durable judgment: principles, patterns, failure modes, evaluation practices,
and operational lessons that have been tested through study or real work.

It is not a glossary, link dump, or substitute for primary documentation. Keep entries
concise, evidence-aware, and explicit about the context in which they apply.

## How to maintain this document

For each substantive entry:

- state the principle or pattern;
- explain the conditions under which it applies;
- identify trade-offs and known failure modes;
- link to a project, ADR, measurement, or primary source;
- record the date last validated when guidance may become stale.

Use confidence labels where useful:

- **Established** — repeatedly supported by practice or strong evidence.
- **Working belief** — useful so far but needs broader validation.
- **Open question** — unresolved and paired with a way to investigate it.

## System framing

> Describe how to decide whether a problem needs an AI component, what success means
> for the complete system, and which non-AI baselines must be considered.

### Problem formulation

> Capture reusable guidance for translating ambiguous product needs into measurable
> AI tasks, constraints, and acceptance criteria.

### Build, buy, or compose

> Record the criteria used to compare hosted models, open models, retrieval,
> fine-tuning, deterministic software, and human-in-the-loop workflows.

## Data

### Data quality and provenance

> Document practices for sourcing, licensing, lineage, representativeness, privacy,
> versioning, and contamination controls.

### Dataset design

> Capture patterns for training, evaluation, red-team, and production feedback data,
> including how leakage and distribution shift are detected.

## Models and adaptation

### Model selection

> Record decision criteria such as capability, latency, cost, context limits,
> deployability, safety, and vendor risk.

### Prompting, retrieval, and fine-tuning

> Document when each adaptation technique is appropriate, how it is evaluated, and
> which operational complexity it introduces.

## Evaluation

### Evaluation strategy

> Define the relationship between offline evaluation, human review, online
> experiments, guardrail metrics, and business outcomes.

### Failure analysis

> Capture a taxonomy for failure modes and a process for turning production incidents
> into regression tests.

## Architecture and operations

### Reliability and observability

> Document service-level objectives, tracing, model and prompt versioning, fallbacks,
> retries, caching, rate limits, and graceful degradation.

### Performance and cost

> Record approaches for measuring and optimizing end-to-end latency, throughput,
> token or accelerator usage, and unit economics.

### Security, privacy, and safety

> Capture threat models and controls for prompt injection, data exfiltration, unsafe
> output, supply-chain risk, access control, retention, and auditability.

## Technical leadership

### Decision quality

> Record how uncertainty, reversibility, organizational constraints, and evidence
> affect the depth and timing of decisions.

### Standards and leverage

> Capture approaches that improve engineering quality across teams: paved paths,
> reusable platforms, review mechanisms, mentoring, and clear technical narratives.

## Open questions

| Question | Why it matters | Investigation | Status |
| --- | --- | --- | --- |
| _Add a consequential unresolved question_ | _Impact if unresolved_ | _Experiment or evidence needed_ | Open |

## Revision log

| Date | Section | Change | Evidence |
| --- | --- | --- | --- |
| YYYY-MM-DD | _Section_ | _What changed and why_ | _Project, ADR, or source_ |
