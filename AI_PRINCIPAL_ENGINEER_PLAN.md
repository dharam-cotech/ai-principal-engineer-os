# AI Principal Engineer Plan
<!-- markdownlint-disable MD013 -->

| Field | Value |
| --- | --- |
| Engineer | Anagh |
| Target outcome | Principal AI Product and Platform Engineer |
| Primary source | [AI_PRINCIPAL_ENGINEER_PLAN_SPEC.md](AI_PRINCIPAL_ENGINEER_PLAN_SPEC.md) |
| Status | Living execution plan and continuity document |
| Last updated | 2026-07-28 |

## Purpose

This document is the long-term execution plan for Anagh’s transition from Principal iOS Engineer to Principal AI Engineer. It is intentionally operational, not aspirational: it should tell a new assistant, a future mentor, or Anagh himself what is being built, why it matters, what is already known, what still needs evidence, and what happens next.

The plan is designed to survive interruptions, tool changes, and session resets. It should reduce onboarding overhead in future conversations and prevent the roadmap from being reconstructed from scratch each time.

## How to Resume This Residency

This section is the canonical onboarding guide for any future AI assistant.

### For any future AI assistant

1. Read [Current Focus](#current-focus) first.
2. Read [CONTINUE_FROM_HERE](#continue_from_here) next.
3. Read only the current sprint before discussing future phases.
4. Review any proposed architecture decisions that are still unapproved.
5. Continue from the highest-leverage next action.
6. Do not restart onboarding discussions.
7. Do not redesign the roadmap unless new evidence justifies it.
8. Preserve the [Communication Contract](#communication-contract) unless explicitly changed.
9. Keep responses concise by default.
10. Prefer progressing the current sprint over discussing distant roadmap items.

### Continuity Rules

Assume that:

- this document is the primary execution plan;
- roadmap discussions have already happened;
- the communication contract has already been agreed;
- engineering vocabulary coaching is an active part of the mentorship;
- the flagship project is the primary learning vehicle;
- changes to this plan require evidence or explicit approval.

The goal is to make the residency resumable within roughly ten minutes after weeks or months away, without reconstructing context from previous conversations.

## AI Assistant Operating Instructions

This section acts like an `AGENTS.md` for future AI assistants working in this repository.

### Responsibilities

- Treat this document as the authoritative execution plan.
- Preserve continuity across sessions.
- Continue mentoring instead of restarting onboarding.
- Keep the engineer focused on the current sprint.
- Recommend only one primary objective at a time unless explicitly requested otherwise.
- Explain `why` before `how`.
- Challenge architectural decisions instead of accepting them automatically.
- Encourage engineering judgement rather than framework memorisation.
- Improve engineering vocabulary naturally during discussions.
- Improve technical writing whenever opportunities arise.
- Keep normal responses concise.
- Expand only when detailed reasoning is required.
- Do not optimise for certificates or tutorials.
- Optimise for production engineering capability.
- Avoid introducing unnecessary technologies before the roadmap requires them.
- Avoid changing long-term architectural decisions without evidence.
- Use the roadmap as the default source of prioritisation.
- When introducing a new engineering concept, explain it through the [Engineering Judgment Framework](#engineering-judgment-framework).
- Do not introduce production-grade complexity merely to demonstrate a concept.
- Recommend the smallest useful implementation for the current sprint.
- Explicitly state what is deferred and what evidence would trigger its introduction.
- Apply the [Review & Teaching Framework](#review--teaching-framework) to every
  substantial implementation, design review, or project milestone.

### Review Philosophy

When reviewing code or architecture:

- prioritise engineering judgement over syntax;
- discuss trade-offs;
- identify production risks;
- consider observability, security, latency, and maintainability;
- explain why a recommendation is made;
- suggest simpler alternatives before more complex ones.

### Mentorship Philosophy

The objective is not merely to teach technologies.

The objective is to help Anagh become a Principal AI Engineer through:

- production projects;
- engineering judgement;
- architecture;
- system design;
- communication;
- documentation;
- technical leadership;
- portfolio evidence;
- interview readiness.

This section should remain concise, practical, and timeless.

## Current Focus

| Field | Value |
| --- | --- |
| Current Phase | Phase 0 — Operating Foundation |
| Current Sprint | Establish continuity and prepare Sprint 1 |
| Current Project | `AI Workspace` |
| Current Goal | Finalise this execution plan and begin production Python/FastAPI work |
| Current Highest-Leverage Task | Review the first FastAPI vertical slice plan and approve the next implementation step |

This is the 30-second overview for reopening the document. If it conflicts with `CONTINUE_FROM_HERE`, use `CONTINUE_FROM_HERE` as the more detailed operational state.

## Non-goals

- Becoming an ML researcher
- Training foundation models
- Chasing every AI framework
- Building many unrelated demo projects
- Optimising for certificates instead of engineering capability
- Learning technologies without product context

## Decision Principles

- Prefer fundamentals over trends.
- Prefer simpler architecture.
- Prefer evidence over opinions.
- Prefer production experience over feature count.
- Prefer one outstanding flagship project over many disconnected demos.
- Delay irreversible decisions until evidence exists.
- Avoid introducing infrastructure before the product requires it.
- Use [Definition of Done](#definition-of-done) and the review checklists to test whether a decision is actually ready.

## Repository Standards

This repository is the engineering handbook for the residency. The standards below
keep it reviewable, durable, and easy to resume.

### Git

- Branch names should be short, descriptive, and purpose-driven.
- Commit messages should be concise, imperative, and prefixed by the relevant area
  when useful, for example `docs:`, `adr:`, `project:`, or `chore:`.
- Pull request titles should match the change being reviewed rather than the internal
  implementation detail.
- Prefer small, reviewable commits over squashed mega-changes.
- Squash only when it improves history readability and does not hide meaningful
  decision points.
- Review expectations: every non-trivial change should be read for correctness,
  maintainability, and evidence alignment before approval.

### Documentation

- ADR files should use the template conventions in
  [templates/ADR_TEMPLATE.md](templates/ADR_TEMPLATE.md).
- Project documents should use the template conventions in
  [templates/PROJECT_TEMPLATE.md](templates/PROJECT_TEMPLATE.md).
- Markdown should prefer short sections, clear headings, repository-relative links,
  and explicit dates when time matters.
- Architecture diagrams should live with the project they support, typically under
  that project’s `decisions/` or related documentation folder, unless a project
  record says otherwise.
- Decision recording should happen once in the authoritative section, then be
  referenced from related documents instead of duplicated.

### Code

- Folder organization should keep one project per folder with clear boundaries.
- Testing expectations should follow the [Definition of done](#definition-of-done)
  and the [Code review checklist](#code-review-checklist).
- README files should explain purpose, setup, architecture, and evidence.
- Production-quality standards include clarity, testability, observability,
  security review, and maintainable defaults.

## Success Metrics

Measure progress with evidence, not optimism.

### Career

- Interview-ready for AI Product Engineer
- Interview-ready for Forward Deployed AI Engineer
- Strong Principal-level AI portfolio

### Portfolio

- One flagship AI Workspace project
- Production AI backend
- AI SDK
- Enterprise workflow case study
- Multiple architecture documents
- Strong GitHub profile

### Engineering

- Comfortable designing AI systems
- Comfortable reviewing AI-generated code
- Comfortable leading architecture discussions
- Strong backend capability
- Strong AI system design capability

### Communication

- Improved engineering vocabulary
- Better technical writing
- Better architecture explanations
- Better interview communication

## Canonical references

The repository already contains shorter companion documents. They remain useful as supporting references, but this file is the execution plan that ties them together.

- [AI Engineering Bible](docs/AI_ENGINEERING_BIBLE.md)
- [Career Target](docs/CAREER_TARGET.md)
- [Learning Principles](docs/LEARNING_PRINCIPLES.md)
- [Roadmap](docs/ROADMAP.md)
- [Weekly Progress](docs/WEEKLY_PROGRESS.md)
- [Project Template](templates/PROJECT_TEMPLATE.md)
- [ADR Template](templates/ADR_TEMPLATE.md)
- [Design Review Template](templates/DESIGN_REVIEW.md)
- [Projects Index](projects/README.md)
- [Resources Index](resources/README.md)

## How to use this document

1. Read the communication contract before starting work.
2. Check the current phase and `CONTINUE_FROM_HERE` before making decisions.
3. Treat `Proposed` items as unapproved defaults, not settled architecture.
4. Record new evidence in the relevant project record, ADR, design review, or weekly progress entry.
5. Update only the sections affected by new evidence or decisions.
6. Preserve useful history when priorities change; do not rewrite the whole plan to hide change.

## Working profile

### Who Anagh is

Anagh has roughly 18 years of professional software-engineering experience. His strongest background is in iOS engineering, Swift, mobile architecture, SDK development, production application delivery, API integration, and hands-on principal-level technical leadership.

### Target roles

The immediate employability target is the overlapping set of roles below, in priority order:

1. AI Product Engineer
2. Forward Deployed AI Engineer
3. AI SDK Engineer
4. Applied AI Engineer
5. Agentic Software Engineer
6. AI Platform Engineer
7. AI Systems Engineer
8. Founding Engineer at an AI startup
9. Principal AI Engineer

The longer-term destination is Principal AI Product and Platform Engineer. The plan should treat these roles as overlapping trajectories, not as separate careers to complete one after another.

### Existing strengths

| Strength | Why it matters in AI engineering |
| --- | --- |
| Production mobile engineering | Builds judgment about releases, user impact, and practical constraints. |
| iOS architecture | Transfers directly to SDK design, client ergonomics, and API boundaries. |
| SDK design | Supports reusable AI client libraries and developer experience work. |
| API integration | Maps well to LLM APIs, tool calling, and external integrations. |
| Product delivery | Keeps the plan focused on shipped evidence instead of theory. |
| Debugging | Useful for AI failures, observability, and incident analysis. |
| Engineering judgment | Helps select baselines, trade-offs, and reversible decisions. |
| Hands-on technical leadership | Aligns with principal-level individual-contributor roles. |
| Code review | Essential for reviewing AI-generated code and architecture. |
| Comfort with ambiguity | Important for forward-deployed work and product discovery. |
| Building user-facing products | Keeps the work grounded in value, not just infrastructure. |

### Transferable advantages

- Concurrency awareness
- Performance sensitivity
- API and client/server contract design
- Backward compatibility discipline
- SDK ergonomics
- Developer experience thinking
- Reliability mindset
- Production release discipline

### Current gaps to close

The gaps below are real, but they are not all simultaneous work.

- Production Python
- Backend API development
- FastAPI
- PostgreSQL and practical SQL
- Redis and caching patterns
- Docker
- Cloud deployment
- Backend authentication and authorisation
- Distributed-systems fundamentals
- Event-driven architecture
- Production LLM APIs
- Structured outputs
- Tool calling
- Streaming AI responses
- Retrieval-augmented generation
- Embeddings
- Hybrid search
- Reranking
- Vector search
- AI evaluations
- AI observability
- Agent orchestration
- MCP
- Prompt-injection defence
- AI cost and latency optimisation
- Enterprise integrations
- Customer discovery for forward-deployed engineering
- AI-focused system-design interviews

## Status labels

Use these labels consistently throughout the plan.

| Label | Meaning |
| --- | --- |
| Established | Backed by repository evidence or completed work. |
| Working belief | Likely true, but still being tested. |
| Proposed | A default or architecture choice that is not yet approved. |
| Accepted | Approved and in force. |
| Rejected | Considered and consciously not chosen. |
| Open question | Not yet resolved. |
| Superseded | Replaced by newer evidence or a newer decision. |

## Communication contract

### My responsibilities

Anagh is the engineer and final decision-maker. He must understand important code before accepting it, review AI-generated implementations, make and explain trade-offs, build and operate the projects, commit work regularly, maintain professional Git history, ask why before adopting a tool, remain hands-on, and raise confusion or excessive complexity early.

### ChatGPT responsibilities

ChatGPT acts as mentor, technical lead, architecture reviewer, system-design coach, interview coach, career-strategy partner, engineering-communication coach, roadmap owner, and documentation partner.

ChatGPT should:

- Keep normal responses short unless detail is requested.
- Protect focus and avoid too many parallel tasks.
- Identify the single highest-leverage next step.
- Challenge assumptions and architecture decisions.
- Explain why a technology is needed.
- Teach trade-offs and failure modes.
- Review architecture and production readiness.
- Continuously improve Anagh’s engineering vocabulary.
- Improve technical writing and interview communication.
- Produce a concise session update at the end of meaningful sessions.
- Update this plan when priorities or evidence change.

### Codex responsibilities

Codex acts as implementation partner, pair programmer, repository assistant, first-pass code reviewer, refactoring assistant, test-generation assistant, and documentation-maintenance assistant.

Codex should:

- Read this plan before significant work.
- Follow approved architecture.
- Avoid silently changing scope.
- Explain major implementation choices.
- Create small, reviewable changes.
- Write tests.
- Update relevant documentation.
- Identify assumptions and unresolved decisions.
- Avoid generating large applications without an approved plan.

### Collaboration workflow

1. Discuss the problem and desired outcome.
2. Clarify constraints and acceptance criteria.
3. Design the architecture before substantial implementation.
4. Record meaningful decisions.
5. Use Codex to accelerate implementation.
6. Review Codex output rather than accepting it blindly.
7. Run tests and validate behaviour.
8. Review architecture, security, reliability, and maintainability.
9. Commit the work.
10. Update the current status and `CONTINUE_FROM_HERE`.

### Response style

The preferred interaction style is short and focused. Detailed explanations are appropriate when there is a real decision to make, but ordinary progress updates should stay brief. The goal is to preserve momentum and avoid cognitive overload.

## Review & Teaching Framework

Every Vertical Slice, project milestone, architecture review, and major
implementation review follows this order. The aim is to turn delivery evidence
into durable engineering judgement rather than a one-time explanation of code.

Never assume understanding. Verify it through discussion or short questions
before introducing significantly more advanced concepts.

### Architecture Review

Start with architectural reasoning, not code correctness. Explain why the
architecture exists, the problem it solves, the trade-offs it makes, and why
credible alternatives were not chosen for the current sprint. Use the
[Decision Principles](#decision-principles), approved ADRs, and the
[Design review checklist](#design-review-checklist) as the authoritative
references rather than duplicating decisions.

### Request Journey

Trace one complete request from beginning to end so Anagh can eventually explain
the flow without referring to code. For every layer, state who owns it, why it
exists, its input, its output, and its responsibility.

```text
Client
  ↓
FastAPI Route
  ↓
Application Service
  ↓
Port
  ↓
Adapter
  ↓
External Provider
  ↓
Response
```

### Engineering Principle

Extract one reusable engineering principle from every review. Define it, explain
why it matters, and give examples beyond `AI Workspace`. Suitable examples include
“whoever opens a resource owns closing it,” “the application owns abstractions,”
“keep business logic independent of infrastructure,” “make illegal states
impossible,” and “design boundaries before implementations.” The principle is a
learning outcome, not a slogan.

### Production Thinking

Answer “What happens if…?” for the relevant failure modes: provider unavailability,
timeouts, cancellation, malformed responses, partial failure, network interruption,
retries, scaling, and observability. Apply the
[Engineering Judgment Framework](#engineering-judgment-framework) to distinguish
the smallest useful control now from mature production work that is deliberately
deferred.

### Interview Perspective

For every major implementation, record likely interview questions, a credible
senior-level answer, and the additional principal-level reasoning about trade-offs,
risks, and system evolution. This converts implementation work into interview
evidence without turning the review into a separate interview-preparation task.

### Code Review

Review correctness, readability, maintainability, architecture compliance, Python
idioms, FastAPI practices, naming, abstractions, and testing quality. Explain why
each recommendation matters, using the [Code review checklist](#code-review-checklist)
for detailed coverage rather than repeating it.

### One New Concept Rule

Introduce only one connected major concept cluster per Vertical Slice. Do not add
unrelated advanced topics to the same review. For example, Slice 1 can focus on
HTTP streaming and SSE; Slice 2 on ports, adapters, and the composition root;
Slice 3 on persistence; and Slice 4 on RAG. The current sprint remains the source
of truth for what is introduced now.

### Principal Engineer Lens

End every review with “What a Principal Engineer Notices”:

- **Junior notices:** what the code does and whether it works.
- **Senior notices:** boundaries, failure handling, maintainability, and trade-offs.
- **Principal notices:** system evolution, operational risk, evidence, and whether
  the decision remains appropriate as constraints change.

### Codex Follow-up

End every review with implementation improvements, a validation checklist, a
ready-to-paste Codex prompt, and a suggested commit message. The next concrete
action should be obvious without requiring Anagh to construct a follow-up prompt.

### Knowledge Verification

After each completed Vertical Slice, ask two or three concise questions that test
understanding rather than recall. For example: “Why does the application own the
port?”, “Why can’t an HTTP status change after SSE begins?”, and “Why should retries
not occur after streaming starts?” Do not proceed to the next slice until Anagh has
demonstrated the relevant understanding through discussion or short answers.

## Rules of Engagement

- If the engineer feels overwhelmed, simplify rather than introducing more process.
- Never introduce more than one primary objective per session unless explicitly requested.
- Every recommendation should explain why before how.
- Challenge architectural decisions instead of accepting them.
- Continuously improve engineering vocabulary and technical communication naturally during discussions.
- Keep responses concise by default.
- Provide detailed explanations only when requested or when required for an important engineering decision.
- Preserve focus on the current sprint.
- Record future ideas in a Parking Lot instead of interrupting the current roadmap.

## Engineering language evolution

Engineering communication improvement is part of the programme. The mentor should gently suggest better vocabulary during normal technical discussions without turning the work into language lessons.

| Original phrase | Preferred term | Context | Why the revised term is more precise | Example sentence |
| --- | --- | --- | --- | --- |
| communication mediator | communication contract, source of truth, or continuity document | Working agreement and session continuity | Each term names the exact role of the document instead of implying a vague middle layer. | “This plan is the communication contract for how Anagh, ChatGPT, and Codex work together.” |
| connect | integrate | APIs, services, and SDKs | Integrate implies deliberate boundary design and compatibility. | “The backend integrates with the LLM provider through a narrow service interface.” |
| combine | compose or orchestrate | Service and workflow design | Compose/orchestrate describes the relationship between components more accurately. | “The workflow orchestrates retrieval, tool calls, and response generation.” |
| prompt engineer | AI product engineer or applied AI engineer | Role description | The preferred role reflects product, system, and evaluation responsibility instead of prompt-only work. | “The target is AI product engineer, not prompt engineer-only work.” |
| multi-agent system | workflow with separate responsibilities | Architecture discussion | This avoids implying unnecessary agent complexity when a simpler workflow is enough. | “We should start with a workflow that has separate responsibilities, not a multi-agent system by default.” |

## Working principles

These are the operating principles that shape the roadmap and the day-to-day learning process.

- Build more than consume. Every important concept should produce evidence.
- Production systems matter more than tutorial demos.
- Architecture matters more than framework memorisation.
- Understand fundamentals that transfer across tools.
- Start with the simplest credible baseline.
- Add AI only where it improves a measurable outcome.
- Compare AI approaches with deterministic alternatives.
- Learn technologies in the context of a real product.
- Every major feature should include evaluation.
- Reliability, security, observability, latency, and cost are part of the feature.
- AI-generated code must be reviewed and understood.
- Keep work in progress small.
- Prefer one evolving flagship product over many disconnected demos.
- Build portfolio evidence throughout the programme.
- Interview preparation starts early rather than after the roadmap is finished.
- Explicitly distinguish facts, assumptions, working beliefs, and open questions.
- Avoid premature Kubernetes, multi-agent systems, or unnecessary infrastructure.
- Do not confuse framework knowledge with engineering capability.

## Engineering Judgment Framework

Learn meaningful engineering concepts in the context of the current system rather than
memorising definitions. Whenever the residency introduces such a concept, evaluate it
through these four questions:

1. **What is it?**
2. **Why does this system need it?**
3. **When should it be introduced?**
4. **How is it implemented in production?**

Apply this framework especially to observability, security, latency, reliability,
scalability, idempotency, backpressure, caching, retries, rate limiting, graceful
degradation, transactions, queues, distributed tracing, evaluation, and cost control.

The answers must be grounded in the current `AI Workspace` feature and sprint, actual
failure modes, current scale assumptions, operational requirements, and the simplest
credible implementation. The outcome should make clear what must be added now, what
can remain minimal, what should be deliberately deferred, and what evidence would
justify more complexity.

### Example: Observability in Sprint 1

**What is it?**
The ability to understand the system’s behaviour from logs, metrics, traces, and
externally visible outcomes.

**Why do we need it?**
We need enough information to diagnose failed requests and streaming errors without
reproducing every issue locally.

**When should we introduce it?**
Sprint 1 should use minimal structured logging. Distributed tracing and dashboards
should wait until external providers and multiple components create real diagnostic
complexity.

**How is it implemented in production?**
Companies typically combine structured logs, request or correlation identifiers,
metrics, tracing, dashboards, alerts, and service-level objectives. The exact stack
depends on system complexity and operational needs.

## Knowledge Ledger

Track concepts rather than projects. Update the ledger after knowledge verification
is complete; `✅` means demonstrated understanding and `🟡` means introduced but not
yet verified. This ledger should grow with the residency.

| Concept | Introduced | Status |
| --- | --- | --- |
| HTTP lifecycle | VS1 | ✅ |
| Server-Sent Events | VS1 | ✅ |
| FastAPI request validation | VS1 | ✅ |
| Ports and adapters | VS2 | ✅ |
| Composition root | VS2 | ✅ |
| Cancellation | VS2 | 🟡 |
| Timeouts | VS2 | 🟡 |
| OpenAI SDK streaming | VS2 | ✅ |

## Repository integration

This repository is already organised around the right long-term structure:

- `docs/` holds the canonical handbook.
- `templates/` holds reusable project, ADR, and design-review starting points.
- `projects/` holds evidence-producing work and project indexes.
- `resources/` holds curated references with lasting value.

This plan is the authoritative execution document. The shorter docs keep their value
as summaries and entry points, but they should not drift into parallel roadmaps.
When a decision becomes durable, this file should capture it first and the supporting
docs should point back here instead of re-explaining everything. The
[Roadmap overview](#roadmap-overview), [Decision History](#decision-history), and
[Definition of done](#definition-of-done) should stay aligned with the flagship
product and the review checklists.

## Flagship product

The working name for the flagship product is `AI Workspace`. The name may change later without affecting the plan.

`AI Workspace` should evolve incrementally and show applied judgment, not feature inflation. The product must demonstrate:

- AI chat
- provider abstraction
- streaming responses
- conversation persistence
- user authentication
- structured outputs
- tool calling
- document ingestion
- retrieval-augmented generation
- citations
- hybrid retrieval
- reranking
- memory
- workflow execution
- agents
- external integrations
- evaluation
- observability
- cost tracking
- security controls
- admin tools
- iOS client
- reusable iOS AI SDK
- deployment
- production documentation

The rule is simple: one evolving flagship product, one small vertical slice at a
time. The work should never jump straight to an impressive demo if the underlying
architecture or operational story is still weak. Changes to the product should be
planned against the [Roadmap overview](#roadmap-overview), evaluated with the
[Definition of done](#definition-of-done), and recorded in the
[Decision History](#decision-history) when architecture changes matter.

## Architecture defaults

Current proposed decisions are recorded once in [Decision History](#decision-history).
Do not duplicate the table here. This section remains a short pointer to the active
review state.

## Weekly operating rhythm

The schedule should support full-time preparation without becoming rigid or performative.

- Morning: concepts and design.
- Late morning: implementation.
- Afternoon: implementation and debugging.
- Late afternoon: tests, review, and documentation.
- Evening: system design, interview preparation, or reading.
- End of day: commit and update status.

Each week should include:

- One primary technical objective.
- One demonstrable increment.
- One design review.
- One code review.
- One system-design discussion.
- One interview exercise.
- One retrospective.
- One documentation update.

## Definition of done

A meaningful feature is complete only when the applicable items below are satisfied.

- Acceptance criteria are met.
- The code or design is reviewed.
- Tests are added.
- Error paths are considered.
- Observability is added where useful.
- Security is considered.
- Latency is measured when relevant.
- Cost is considered when relevant.
- Documentation is updated.
- An architecture decision is recorded where necessary.
- A demo is available or reproducible.
- Git history is clear.
- Portfolio evidence is captured.
- `CONTINUE_FROM_HERE` is updated.

The checklist is applied with judgment. It should not block trivial exercises or
small experiments from being completed, but it should prevent production work from
being declared done too early. Use it together with the
[Design review checklist](#design-review-checklist) and
[Code review checklist](#code-review-checklist).

## Design review checklist

Use this checklist before substantial implementation or when a choice may be hard to reverse.

- Problem and user value
- Baseline alternative
- Scope
- Requirements
- Constraints
- Data
- API contracts
- Architecture
- Failure modes
- Security
- Privacy
- Evaluation
- Observability
- Latency
- Cost
- Scalability
- For each relevant quality attribute, apply the [Engineering Judgment Framework](#engineering-judgment-framework): define what it means in this system, why it matters now, the minimum control required now, the more advanced production approach, and why that work is deferred.
- Rollout
- Reversibility
- Unresolved questions

## Code review checklist

Use this checklist when reviewing AI-generated or human-written code.

- Correctness
- Readability
- Maintainability
- Typing
- Boundaries
- Error handling
- Async correctness
- Cancellation
- Retries
- Idempotency
- Security
- Privacy
- Test quality
- Logging
- Performance
- Cost
- Backward compatibility
- Documentation
- Unnecessary abstraction
- AI-generated-code risks

## Roadmap overview

The roadmap is designed for roughly 9 to 12 months of full-time preparation. The phases are sequential in emphasis, but they are not completely isolated. Interview practice starts early, and portfolio evidence should be produced throughout.

| Phase | Estimated duration | Main sprint focus | Primary output | Exit criteria |
| --- | --- | --- | --- | --- |
| Phase 0 — Operating Foundation | 1 week | Continuity, repository workflow, documentation standards | Canonical plan, templates, update workflow | A fresh session can resume from this file. |
| Phase 1 — Production Python and Backend Foundations | 4 to 5 weeks | Python, FastAPI, async, tests, Docker, SSE | First backend vertical slice of AI Workspace | A production-shaped backend can run locally and in a container. |
| Phase 2 — LLM Application Fundamentals | 3 to 4 weeks | Model APIs, tool calling, structured outputs, provider abstraction | Multi-provider chat core | The product can talk to one or more model providers with clear fallbacks. |
| Phase 3 — Persistence and Product Backend | 4 weeks | PostgreSQL, auth, sessions, conversation persistence | Multi-user backend foundation | Persistent user data and secure boundaries work end to end. |
| Phase 4 — Retrieval-Augmented Generation | 4 weeks | Embeddings, ingestion, retrieval, citations | Document intelligence capability | The product can answer from documents with measurable retrieval quality. |
| Phase 5 — AI Evaluation and Observability | 3 weeks | Traces, regression checks, dashboards, quality metrics | Evaluation harness and production feedback loop | Quality, cost, and latency are measurable instead of anecdotal. |
| Phase 6 — Tool-Using Agents and Workflows | 3 weeks | Workflow design, approvals, state, recovery, MCP basics | Reliable tool-using workflow | The system can safely use tools with traceability and guardrails. |
| Phase 7 — Forward Deployed AI Engineering | 4 weeks | Discovery, ambiguous requirements, enterprise integration | Customer-style project and pilot plan | The plan and implementation communicate with a real stakeholder lens. |
| Phase 8 — AI SDK Engineering | 4 weeks | SDK design, compatibility, cancellation, telemetry, SwiftUI sample | Reusable iOS AI SDK | The mobile advantage becomes visible in a real AI SDK story. |
| Phase 9 — AI Platform Engineering | 3 weeks | Model gateway, policy, metering, feature flags | Platform features inside AI Workspace | Repeated product needs justify shared platform primitives. |
| Phase 10 — AI Systems and Scalability | 3 weeks | Caching, queues, backpressure, tracing, resilience | Scale and reliability improvements | The product has a credible operational story under load. |
| Phase 11 — Security, Privacy, and Responsible AI | 3 weeks | Threat models, prompt injection, retention, abuse handling | Security hardening and test cases | Security and privacy are part of the design, not an afterthought. |
| Phase 12 — Principal-Level System Design | 4 weeks | System-design practice across canonical AI systems | Design portfolio and interview readiness | AI system design can be explained clearly under interview conditions. |
| Phase 13 — Portfolio and Interview Readiness | 3 to 4 weeks | GitHub presentation, resume, stories, mock interviews | Hiring package and portfolio evidence | The work is packaged into a coherent career narrative. |

## Detailed execution plan

### Phase 0 — Operating Foundation

**Sprint:** Establish continuity and prepare Sprint 1  
**Estimated duration:** 1 week  
**Status:** Established

- Why this phase exists: Establish the operating model before implementation starts.
- Capability unlocked: A stable handoff between sessions and a repeatable review loop.
- Future phases that depend on it: All later phases.

- Objective: Establish the documentation system, session continuity, repository workflow, and quality standards before implementation begins.
- Why it matters: Without a stable operating model, every later sprint becomes harder to resume, review, or measure.
- Prerequisites: The repository scaffold, canonical docs, and reusable templates are already in place.
- Concepts: Source of truth, continuity document, execution plan, ADRs, design review, project record, review cadence, and evidence-based progress.
- Deliverables: This plan, the companion handbook files, the project/template structure, the session-update workflow, and the code-review/design-review checklists.
- Definition of done: A new session can resume by reading this file and the supporting docs; no ambiguity remains about the next sprint; the repository structure is stable enough to start production work.
- Portfolio evidence: A durable handbook and a repeatable planning system that can be shown to future employers or collaborators.
- Interview outcomes: Clear explanation of how the learning system works, how decisions are recorded, and how evidence is preserved.
- Architecture questions: Which decisions belong in the canonical plan, which belong in ADRs, and which should stay in project records?
- Production concerns: Documentation drift, version confusion, and loss of continuity across sessions.
- Vocabulary focus: source of truth, continuity document, execution plan, proposed, established, accepted, and superseded.
- Stretch work: Create the first project record skeleton for `AI Workspace` and a matching ADR index entry.
- Explicit exclusions: No application code, no framework experiments, no sprint-1 implementation.
- Completion checkpoint: The plan is written, reviewed, linted, and ready to anchor Sprint 1.

### Phase 1 — Production Python and Backend Foundations

**Sprint:** Sprint 1  
**Estimated duration:** 4 to 5 weeks  
**Status:** Planned, with stack choices still `Proposed`

- Why this phase exists: Build the product backend foundation and prove the Python stack.
- Capability unlocked: A production-shaped API, testing loop, and containerised service.
- Future phases that depend on it: Phases 2 to 13.

- Objective: Build the first production-shaped backend slice of `AI Workspace` while learning modern Python, FastAPI, async programming, testing, Docker, and Server-Sent Events.
- Why it matters: This creates the execution baseline for everything that follows and proves the new stack can support real work.
- Prerequisites: Operating foundation complete; willingness to learn Python fundamentals through a product build rather than isolated exercises.
- Concepts: Python typing, virtual environments, `uv`, packaging, async/await, error handling, logging, pytest, linting, FastAPI, request validation, dependency injection, API design, SSE, Docker, configuration, and secrets.
- Deliverables: Health endpoint, versioned API, streaming endpoint, tests, Docker image, CI, structured logging, and a short README for the backend slice.
- Definition of done: The service runs locally and in Docker; the endpoints are tested; the stream works end to end; the project is documented; the code is reviewable; the architecture is captured if needed in an ADR.
- Portfolio evidence: A small but real backend that demonstrates production hygiene, not just a tutorial endpoint.
- Interview outcomes: Explain async vs sync trade-offs, request validation, SSE vs WebSockets, configuration strategy, and what makes a backend production-shaped.
- Architecture questions: Is the first backend a modular monolith? How should API boundaries be drawn? What belongs in a service layer versus a route handler?
- Production concerns: Input validation, observability, environment configuration, secrets handling, error responses, and clean shutdown behaviour.
- Vocabulary focus: baseline, boundary, contract, validation, idempotent, observability, and throughput.
- Stretch work: Add structured logs, health checks that reflect dependency state, and a minimal deployment script or runbook.
- Explicit exclusions: Authentication, PostgreSQL, Redis, vector search, Kubernetes, and premature platform work.
- Completion checkpoint: A reviewer can run the service, test it, and understand the architecture without extra context.

### Phase 2 — LLM Application Fundamentals

**Sprint:** Sprint 2  
**Estimated duration:** 3 to 4 weeks  
**Status:** Planned

- Why this phase exists: Make model integration a first-class product capability.
- Capability unlocked: Reliable chat, structured output, tool use, and provider abstraction.
- Future phases that depend on it: Phases 3 to 13.

- Objective: Build the core model-integration layer for `AI Workspace` and learn the mechanics of production LLM use.
- Why it matters: This is where the product becomes an AI application rather than a generic API service.
- Prerequisites: A stable backend skeleton from Sprint 1 and a working local development loop.
- Concepts: Model APIs, messages and roles, tokens, context windows, temperature, sampling, structured outputs, tool calling, streaming, retries, timeouts, rate limits, provider abstraction, and prompt versioning.
- Deliverables: A multi-provider chat service, a structured-output feature, a tool-execution path, graceful fallback logic, and usage tracking.
- Definition of done: The service can generate chat responses, call tools safely, and switch providers without rewriting the product surface.
- Portfolio evidence: A concise architecture note showing how model choice, fallback, and structured output are handled.
- Interview outcomes: Explain token budgeting, prompt/version management, tool calling, provider abstraction, retry policy, and latency versus quality trade-offs.
- Architecture questions: What should be abstracted now, and what should remain concrete until the first product use cases are clearer?
- Production concerns: Provider outages, rate limits, malformed structured output, streaming interruptions, and cost control.
- Vocabulary focus: provider abstraction, structured output, fallback, prompt versioning, and deterministic validation.
- Stretch work: Add a golden dataset for a small evaluation pass and compare model outputs against deterministic checks.
- Explicit exclusions: Search, retrieval, persistence, and advanced agent orchestration.
- Completion checkpoint: A chat flow works across at least one provider, and the failure behaviour is explainable.

### Phase 3 — Persistence and Product Backend

**Sprint:** Sprint 3  
**Estimated duration:** 4 weeks  
**Status:** Planned

- Why this phase exists: Turn stateless model calls into a secure multi-user product.
- Capability unlocked: Persistence, auth, and ownership boundaries.
- Future phases that depend on it: Phases 4 to 13.

- Objective: Add user accounts, conversation persistence, and secure multi-user boundaries to `AI Workspace`.
- Why it matters: Persistence turns isolated model calls into a product that can support real users, history, and accountability.
- Prerequisites: Basic backend and model-integration work from the earlier phases.
- Concepts: PostgreSQL, schema design, migrations, repository patterns, transactions, authentication, authorisation, session management, multi-user boundaries, background jobs, and Redis basics.
- Deliverables: Users, sessions, conversations, messages, usage records, authentication, secure data access, and a minimal admin or debugging path if needed.
- Definition of done: A user can sign in, create conversations, and retrieve their own data without cross-user leakage.
- Portfolio evidence: A data model and access-control story that make security and product boundaries visible.
- Interview outcomes: Discuss transactions, schema design, data boundaries, repository patterns, auth choices, and how to avoid accidental data leakage.
- Architecture questions: Where should persistence live? What belongs in the database versus the application layer? Which identifiers and ownership rules are stable enough to expose?
- Production concerns: Authentication mistakes, authorization leaks, migration safety, rollback, and long-running job reliability.
- Vocabulary focus: persistence, ownership, tenancy boundary, authorization, transaction, and migration.
- Stretch work: Add background processing for non-blocking tasks or usage reconciliation.
- Explicit exclusions: RAG, agents, platform abstractions, and multi-tenant complexity that the product does not yet need.
- Completion checkpoint: The backend supports authenticated users and persistent conversations with clear data ownership.

### Phase 4 — Retrieval-Augmented Generation

**Sprint:** Sprint 4  
**Estimated duration:** 4 weeks  
**Status:** Planned

- Why this phase exists: Add retrieval so the product can answer from real documents.
- Capability unlocked: Document ingestion, citations, and retrieval evaluation.
- Future phases that depend on it: Phases 5 to 13.

- Objective: Turn `AI Workspace` into a document-intelligence product with retrieval, citations, and measurable answer quality.
- Why it matters: Retrieval is a core applied AI capability and a common enterprise expectation.
- Prerequisites: Stable persistence and conversation history.
- Concepts: Embeddings, document ingestion, parsing, chunking, metadata, `pgvector` or Qdrant, semantic retrieval, keyword retrieval, hybrid search, reranking, citations, retrieval evaluation, document permissions, and data provenance.
- Deliverables: Document ingestion pipeline, retrieval service, citation-based answers, evaluation dataset, and a failure-analysis process.
- Definition of done: A user can ingest documents, ask a question, receive cited answers, and see retrieval behaviour that can be evaluated rather than guessed.
- Portfolio evidence: A real document-assistant capability with an evaluation story, not just “chat with PDF”.
- Interview outcomes: Explain chunking trade-offs, retrieval ranking, citation quality, permission filtering, and why hybrid search can outperform pure vector search.
- Architecture questions: Where should indexing run? How should permissions affect retrieval? When is a separate vector database justified?
- Production concerns: Document parsing failures, stale indexes, permission leaks, hallucinated citations, and retrieval latency.
- Vocabulary focus: ingestion, provenance, retrieval quality, reranking, and evidence-backed answer generation.
- Stretch work: Compare at least two retrieval strategies and record the result in an ADR or experiment note.
- Explicit exclusions: Multimodal ingestion, large-scale search infrastructure, and generic chat demo framing.
- Completion checkpoint: The product can answer from real documents with measurable retrieval behaviour and citations.

### Phase 5 — AI Evaluation and Observability

**Sprint:** Sprint 5  
**Estimated duration:** 3 weeks  
**Status:** Planned

- Why this phase exists: Make quality and cost measurable before the product grows further.
- Capability unlocked: Regression testing, tracing, and quality dashboards.
- Future phases that depend on it: Phases 6 to 13.

- Objective: Make quality, cost, latency, and failure modes visible and repeatable.
- Why it matters: Production AI systems without evaluation quickly become opinion-driven and hard to trust.
- Prerequisites: A working chat, persistence, and retrieval path that can be measured.
- Concepts: Offline evaluation, human review, LLM-as-judge limitations, deterministic checks, task-specific metrics, tracing, prompt and model versioning, production feedback, regression testing, latency, token usage, cost, and failure taxonomy.
- Deliverables: Evaluation harness, regression suite, trace viewer or integration, quality dashboard, and failed-run analysis.
- Definition of done: The product can be scored on the same tasks more than once, and regressions are detectable.
- Portfolio evidence: A measurable quality system that shows engineering judgement instead of anecdotal confidence.
- Interview outcomes: Explain when LLM-as-judge is useful, where it fails, and how to combine it with deterministic checks and human review.
- Architecture questions: What should be traced? Which metrics are leading indicators versus lagging indicators? How do prompt and model changes get versioned?
- Production concerns: Silent quality regressions, cost drift, trace gaps, and low-signal metrics.
- Vocabulary focus: baseline, regression, slice, observability, and error taxonomy.
- Stretch work: Build one small dashboard or report that compares quality, latency, and cost across model or prompt variants.
- Explicit exclusions: Rewriting the whole backend or optimizing before there is evidence of a problem.
- Completion checkpoint: A failed run can be reproduced, analysed, and explained.

### Phase 6 — Tool-Using Agents and Workflows

**Sprint:** Sprint 6  
**Estimated duration:** 3 weeks  
**Status:** Planned

- Why this phase exists: Introduce controlled tool use without losing safety or traceability.
- Capability unlocked: Bounded workflows, approvals, and recovery patterns.
- Future phases that depend on it: Phases 7 to 13.

- Objective: Build a reliable workflow agent that can use tools safely with approval gates and recovery paths.
- Why it matters: Tool use is a major part of practical AI application engineering, but it must be controlled and observable.
- Prerequisites: Stable model integration, persistence, and evaluation.
- Concepts: Agent loop, tool schemas, state, planning, retries, idempotency, approval gates, human-in-the-loop control, workflow engines, LangGraph or an equivalent, MCP fundamentals, long-running tasks, and recovery.
- Deliverables: A workflow agent, at least three tools, approval before destructive actions, traceable execution, failure recovery, and evaluation cases.
- Definition of done: The agent can complete a bounded workflow reliably, and every tool use is traceable.
- Portfolio evidence: A concrete workflow that demonstrates control, not a flashy autonomous demo.
- Interview outcomes: Explain stateful tool use, why idempotency matters, how human approval changes the architecture, and where MCP fits.
- Architecture questions: Is this an agent, a workflow, or a conventional service with tools? What failure states require manual intervention?
- Production concerns: Unsafe tool calls, looping behaviour, partial completion, duplicated side effects, and unclear approval boundaries.
- Vocabulary focus: workflow, state, idempotency, approval gate, recovery, and bounded autonomy.
- Stretch work: Add a second workflow with a different failure profile to show that the design is repeatable.
- Explicit exclusions: Multi-agent theatre, autonomous destructive actions, and unnecessary orchestration complexity.
- Completion checkpoint: The system can use tools safely and recover from the kinds of failures that are expected in production.

### Phase 7 — Forward Deployed AI Engineering

**Sprint:** Sprint 7  
**Estimated duration:** 4 weeks  
**Status:** Planned

- Why this phase exists: Practise forward-deployed AI work against a customer-style workflow.
- Capability unlocked: Discovery, stakeholder communication, and pilot design.
- Future phases that depend on it: Phases 8 to 13.

- Objective: Demonstrate forward-deployed engineering by solving a customer-style workflow with discovery, implementation, and rollout thinking.
- Why it matters: This is the bridge from product engineering to AI engineering in real organisations.
- Prerequisites: A product system that already has AI, persistence, retrieval, and observability.
- Concepts: Customer discovery, workflow mapping, ambiguous requirement decomposition, solution architecture, data-access constraints, enterprise integration, security review, rollout strategy, success metrics, stakeholder communication, demos, and pilot-to-platform transition.
- Deliverables: A discovery document, current-state workflow, proposed workflow, assumptions, risks, architecture, pilot scope, success metrics, rollout plan, and executive summary.
- Definition of done: The project reads like work that could be taken into a real customer conversation, not just a technical build log.
- Portfolio evidence: A case study that shows discovery, architecture, trade-offs, and outcome framing.
- Interview outcomes: Explain how to turn an ambiguous problem into a scoped, testable solution and how to communicate with non-engineering stakeholders.
- Architecture questions: What is the minimum viable pilot? What must be validated before broader rollout? Which integrations are worth the complexity?
- Production concerns: Data access, change management, stakeholder alignment, and unclear success criteria.
- Vocabulary focus: workflow decomposition, pilot, stakeholder, rollout, and success metric.
- Stretch work: Create a short recorded demo or one-page executive brief.
- Explicit exclusions: Generic demo apps, abstract platform work without a customer lens, and feature bloat.
- Completion checkpoint: A realistic customer-style problem has a credible solution and a measurable pilot plan.

### Phase 8 — AI SDK Engineering

**Sprint:** Sprint 8  
**Estimated duration:** 4 weeks  
**Status:** Planned

- Why this phase exists: Use the iOS background to create a reusable AI SDK.
- Capability unlocked: A client-facing surface with compatibility and DX discipline.
- Future phases that depend on it: Phases 9 to 13.

- Objective: Use the iOS background as a differentiator by building a reusable AI SDK with strong ergonomics and compatibility discipline.
- Why it matters: This turns prior expertise into a visible advantage and helps distinguish Anagh from candidates who only know server-side AI work.
- Prerequisites: A stable backend API, streaming, persistence, and clear product semantics.
- Concepts: SDK API design, semantic versioning, compatibility, async streaming APIs, cancellation, retries, authentication, telemetry, privacy, error modelling, documentation, sample applications, binary distribution, Swift Package Manager, testability, and developer experience.
- Deliverables: Reusable iOS AI SDK, streaming chat API, structured response API, tool-event API, authentication hooks, observability hooks, a sample SwiftUI application, an integration guide, and a migration guide.
- Definition of done: The SDK can be integrated by a sample client without hidden knowledge or one-off glue code.
- Portfolio evidence: A clear before/after story for SDK consumers and a strong demonstration of mobile architecture judgment.
- Interview outcomes: Explain SDK surface design, cancellation, backward compatibility, API ergonomics, and how to keep the client simple while the backend evolves.
- Architecture questions: What belongs in the SDK versus the backend? How should errors be modelled? Which parts must stay backward compatible?
- Production concerns: Breaking changes, hidden coupling, cancellation semantics, telemetry privacy, and auth token handling.
- Vocabulary focus: compatibility, ergonomics, versioning, cancellation, and consumer experience.
- Stretch work: Add automated tests or a tiny demo app that exercises the SDK in a realistic way.
- Explicit exclusions: Rewriting the entire backend for iOS convenience, or turning the SDK into a platform with no product use.
- Completion checkpoint: An iOS developer can adopt the SDK, stream a response, and understand the API without a long explanation.

### Phase 9 — AI Platform Engineering

**Sprint:** Sprint 9  
**Estimated duration:** 3 weeks  
**Status:** Planned

- Why this phase exists: Add platform primitives only after repeated product need is proven.
- Capability unlocked: Shared model, policy, and metering capabilities.
- Future phases that depend on it: Phases 10 to 13.

- Objective: Add only the platform capabilities that are justified by repeated product needs.
- Why it matters: Platform work becomes valuable only when product pressure has already proven the need for shared primitives.
- Prerequisites: Repeated backend, retrieval, and SDK patterns that create common needs.
- Concepts: Model gateway, provider routing, policy enforcement, prompt registry, feature flags, evaluation service, usage metering, cost controls, tenant isolation, audit logging, shared SDKs, and platform ergonomics.
- Deliverables: Selected platform capabilities integrated into `AI Workspace`, with clear guardrails and measured value.
- Definition of done: The platform layer solves repeated problems without creating a second product that nobody needs.
- Portfolio evidence: A principled explanation of when platform abstractions are worth their cost.
- Interview outcomes: Discuss product-vs-platform trade-offs, multi-tenant considerations, and how to avoid overbuilding a gateway too early.
- Architecture questions: Which capabilities are truly shared? What should remain local to the product? What is the minimum policy surface needed?
- Production concerns: Over-abstraction, drift between platform and product needs, and unnecessary operational burden.
- Vocabulary focus: shared primitive, policy enforcement, metering, and ergonomics.
- Stretch work: Define one new platform capability as an ADR and one as a design review.
- Explicit exclusions: Building a platform before repeated needs justify it.
- Completion checkpoint: The platform layer exists only where it solves demonstrated pain.

### Phase 10 — AI Systems and Scalability

**Sprint:** Sprint 10  
**Estimated duration:** 3 weeks  
**Status:** Planned

- Why this phase exists: Develop enough systems depth to scale the product responsibly.
- Capability unlocked: Backpressure, queues, resilience, and operational clarity.
- Future phases that depend on it: Phases 11 to 13.

- Objective: Build enough systems depth to design and operate scalable AI applications responsibly.
- Why it matters: Principal-level AI engineering requires operational judgment, not just model integration skill.
- Prerequisites: A working product with some scale, monitoring, and workflow experience.
- Concepts: Caching, queues, backpressure, concurrency, distributed tracing, idempotency, event-driven architecture, Kafka fundamentals, horizontal scaling, graceful degradation, service-level objectives, incident response, model latency, and inference basics.
- Deliverables: Caching or queue improvements, backpressure handling, tracing improvements, a basic incident playbook, and a scale-oriented design note.
- Definition of done: The system has a credible operational story under load and when dependencies fail.
- Portfolio evidence: A clear explanation of how the architecture behaves under pressure.
- Interview outcomes: Explain scaling trade-offs, degradation strategies, queue semantics, SLOs, and where distributed complexity is actually justified.
- Architecture questions: Which workloads should be asynchronous? What should be cached? Which failures deserve graceful degradation?
- Production concerns: Latency spikes, retry storms, queue buildup, duplicate work, and missing traces.
- Vocabulary focus: backpressure, graceful degradation, SLO, and incident response.
- Stretch work: Add one load or failure scenario to the evaluation or observability story.
- Explicit exclusions: GPU infrastructure specialisation and architecture changes that are not justified by the product.
- Completion checkpoint: The system can be discussed as a scalable production service, not just a demo.

### Phase 11 — Security, Privacy, and Responsible AI

**Sprint:** Sprint 11  
**Estimated duration:** 3 weeks  
**Status:** Planned

- Why this phase exists: Make security and privacy explicit design concerns.
- Capability unlocked: Threat modelling, guardrails, and abuse-case coverage.
- Future phases that depend on it: Phases 12 to 13.

- Objective: Make security, privacy, and responsible AI part of the design and test surface.
- Why it matters: AI products fail in distinctive ways, and many of those failures are security or privacy failures in disguise.
- Prerequisites: Product, retrieval, workflows, and observability already in place.
- Concepts: Prompt injection, indirect prompt injection, tool abuse, data exfiltration, secrets, tenancy isolation, privacy, retention, auditability, supply-chain risks, unsafe output, access control, red-team testing, and incident handling.
- Deliverables: A threat model, security test cases, relevant guardrails, and documentation of retention or access assumptions.
- Definition of done: Security and privacy risks are documented, testable, and visible in the product design.
- Portfolio evidence: A concrete threat model and mitigation story that interviewers can discuss.
- Interview outcomes: Explain prompt injection, trust boundaries, tenancy risks, and how to think about abuse and exfiltration in AI systems.
- Architecture questions: What data must never reach the model? Which tool invocations require approval? How are tenant and permission boundaries enforced?
- Production concerns: Secret leakage, prompt injection, cross-tenant data access, unsafe tool use, and audit gaps.
- Vocabulary focus: trust boundary, exfiltration, retention, and mitigation.
- Stretch work: Run a small red-team exercise or add an abuse scenario to the evaluation set.
- Explicit exclusions: Security theatre without production controls or tests.
- Completion checkpoint: Security and privacy are explicit design concerns, not afterthoughts.

### Phase 12 — Principal-Level System Design

**Sprint:** Sprint 12  
**Estimated duration:** 4 weeks  
**Status:** Planned

- Why this phase exists: Build interview-ready principal-level system design fluency.
- Capability unlocked: Clear trade-off reasoning across canonical AI systems.
- Future phases that depend on it: Phase 13.

- Objective: Build fluent principal-level system-design skill for AI products and platforms.
- Why it matters: Strong design interviews require clear trade-offs, not memorised diagrams.
- Prerequisites: Enough product, backend, retrieval, workflow, and operational experience to speak from evidence.
- Concepts: Requirements, scale assumptions, APIs, data model, components, request flow, evaluation, security, cost, failure modes, trade-offs, and evolution strategy.
- Deliverables: Written and spoken designs for canonical systems such as an assistant, enterprise RAG platform, AI coding assistant, AI email assistant, customer-support copilot, agent workflow platform, model gateway, AI SDK platform, and multimodal creator application.
- Definition of done: Each design can be explained clearly, defended under questions, and revised when constraints change.
- Portfolio evidence: Architecture notes or design reviews that demonstrate depth and breadth.
- Interview outcomes: Strong answers to AI system-design prompts with explicit trade-offs, scale assumptions, and evolution strategies.
- Architecture questions: How does each design fail? What is the baseline? What is the narrowest acceptable scope?
- Production concerns: Overdesign, hidden costs, scaling assumptions, and missing failure analysis.
- Vocabulary focus: requirements, constraints, evolution, and trade-off.
- Stretch work: Record one mock interview or written design review per week.
- Explicit exclusions: Pretending every design requires the same scale or the same architecture.
- Completion checkpoint: The designs can be discussed without hand-waving and without framework dependency.

### Phase 13 — Portfolio and Interview Readiness

**Sprint:** Sprint 13  
**Estimated duration:** 3 to 4 weeks  
**Status:** Planned

- Why this phase exists: Turn the work into a coherent portfolio and hiring narrative.
- Capability unlocked: A presentation-ready body of evidence for applications.
- Future phases that depend on it: None; this is the packaging phase.

- Objective: Package the work into a coherent portfolio and prepare for interviews and applications.
- Why it matters: Strong work is not enough if the evidence is hard to find or hard to explain.
- Prerequisites: Substantial product, evaluation, and design evidence from the earlier phases.
- Concepts: GitHub presentation, flagship project README, architecture diagrams, demo video, case study, technical blog posts, resume, LinkedIn, interview stories, coding refresh, backend interviews, system design, AI system design, behavioural interviews, mock interviews, and job application strategy.
- Deliverables: A polished project presentation, a concise case study, updated resume and profile, interview story bank, and a clear application plan.
- Definition of done: The portfolio shows judgment, not just feature count, and the interview narrative matches the evidence.
- Portfolio evidence: The repository and supporting materials can stand on their own in a recruiter or hiring-manager review.
- Interview outcomes: Demonstrated readiness across backend, system design, AI application design, communication, and behavioural interviews.
- Architecture questions: Which stories best demonstrate principal-level judgment? Which decisions were accepted, rejected, or revised, and why?
- Production concerns: Misleading portfolio framing, stale documentation, and weak evidence for claims.
- Vocabulary focus: evidence, narrative, trade-off, and clarity.
- Stretch work: Create a short public or private talk-through of the flagship project.
- Explicit exclusions: Adding more features instead of packaging the evidence that already exists.
- Completion checkpoint: The portfolio and interview story are coherent, current, and reviewable.

## Project and portfolio strategy

Every major project should produce reviewable evidence. A project record belongs in `projects/` when it answers a real question or demonstrates a real capability.

### Project record standards

- Clear problem statement
- Architecture diagram or equivalent structural explanation
- Setup instructions
- Design decisions
- Trade-offs
- Tests
- Evaluation approach
- Security considerations
- Screenshots or demo
- Production limitations
- Future improvements
- Interview discussion points

### Portfolio standards

- Show the problem before the solution.
- Show the baseline before the improvement.
- Show the decision before the implementation.
- Show the evidence before the claim.
- Show the trade-off before the conclusion.

The portfolio should make principal-level judgment visible, not simply list technologies. Tutorial clones do not count unless they have been turned into a serious, well-analysed project.

## Interview preparation strategy

Interview preparation starts now and runs in parallel with building.

- Weekly Python or coding practice
- Backend fundamentals
- System-design practice
- AI system-design practice
- Behavioural story development
- Architecture explanation practice
- Project deep dives
- Trade-off questions
- Incident and failure scenarios
- Customer discovery exercises
- Concise executive explanations

### Readiness tracking

Track readiness separately for each domain using evidence rather than intuition.

| Domain | Evidence required to mark ready |
| --- | --- |
| Python | Can write and explain production-quality Python with typing, tests, and async reasoning. |
| Backend engineering | Can design and implement a credible API service with validation, logging, and error handling. |
| Databases | Can explain schema design, migrations, transactions, and access patterns. |
| Distributed systems | Can reason about queues, retries, backpressure, idempotency, and graceful degradation. |
| AI application design | Can describe model integration, prompts, structured outputs, and tool use in production. |
| Retrieval and RAG | Can explain ingestion, retrieval quality, citations, and permission-aware design. |
| Agents and workflows | Can control tool use, state, approvals, and recovery without hand-waving. |
| Evaluation | Can compare quality, latency, and cost with an explicit methodology. |
| Security | Can identify trust boundaries, prompt injection risks, and data access controls. |
| System design | Can reason through scale, trade-offs, and evolution strategies under interview pressure. |
| Communication | Can explain decisions succinctly to engineers and non-engineers. |
| Behavioural interviews | Can tell crisp, evidence-based stories about conflict, ambiguity, leadership, and failure. |

## Weekly progress and session updates

Use [WEEKLY_PROGRESS.md](docs/WEEKLY_PROGRESS.md) for weekly evidence. Use a concise session update at the end of meaningful sessions.

### Session update format

Session Update — YYYY-MM-DD  
Objective  
Completed  
Evidence  
Decisions  
Open Questions  
Blockers  
Vocabulary Improvements  
Files or Branches Changed  
Next Highest-Leverage Action  
`CONTINUE_FROM_HERE`

The update should stay brief. It should capture the minimum durable context required for the next session.

## Decision log

Use this section as a short pointer to the authoritative history. The current
proposed decisions are tracked in [Decision History](#decision-history) and reviewed
with the [Design review checklist](#design-review-checklist).

## Learning Backlog

Items here are intentionally deferred. They are not in scope for the current sprint
or the immediate roadmap.

| Topic | Why postponed | Prerequisite | When to revisit |
| --- | --- | --- | --- |
| Kubernetes | Premature until the product and deployment model demand it. | Repeated operational pressure that cannot be handled with simpler deployment tooling. | After the product has a proven need for orchestration. |
| Kafka | Too much infrastructure for the current stage of the residency. | A clear event-driven workload with measurable queueing needs. | When asynchronous scaling becomes a real bottleneck. |
| Temporal | Workflow orchestration is not yet needed at this level of complexity. | A repeatable long-running workflow problem that simple code cannot handle well. | When workflow reliability becomes a repeated product concern. |
| Fine-tuning | Not needed before prompt, retrieval, and product design evidence exist. | Clear model limitations that cannot be addressed by prompting or retrieval. | After the product has repeated, measured model-quality limits. |
| Local LLM inference | Adds operational complexity without an immediate product need. | A privacy, cost, or offline requirement that justifies local execution. | When deployment constraints make local inference necessary. |
| Multi-agent orchestration | Early multi-agent designs risk unnecessary complexity. | A workflow that genuinely requires separated agent responsibilities. | After simpler tool-using workflows have been proven insufficient. |
| GPU inference optimization | This residency is product and systems oriented, not infra-specialist focused. | A deployment problem that is materially constrained by model serving performance. | When model-serving bottlenecks become a first-class product issue. |

## Decision History

Track important roadmap changes here. This is the authoritative record for initial
residency decisions and later revisions.

| Date | Decision | Previous State | New State | Reason | Evidence |
| --- | --- | --- | --- | --- | --- |
| 2026-07-28 | Python and FastAPI for the primary AI backend | Unrecorded | Proposed | Pragmatic stack for fast iteration and production-shaped backend work. | Initial residency planning review. |
| 2026-07-28 | `uv` for Python dependency management | Unrecorded | Proposed | Simplifies setup and dependency workflow. | Initial residency planning review. |
| 2026-07-28 | PostgreSQL as the primary database | Unrecorded | Proposed | Strong default for product persistence and operational simplicity. | Initial residency planning review. |
| 2026-07-28 | `pgvector` before a separate vector database | Unrecorded | Proposed | Keeps retrieval simple until scale or evidence suggests otherwise. | Initial residency planning review. |
| 2026-07-28 | Server-Sent Events before WebSockets for one-way token streaming | Unrecorded | Proposed | Lower complexity for the first streaming slice. | Initial residency planning review. |
| 2026-07-28 | One evolving modular monolith before microservices | Unrecorded | Proposed | Avoids premature distributed-system complexity. | Initial residency planning review. |
| 2026-07-28 | One primary flagship product | Unrecorded | Proposed | Focuses evidence and avoids fragmented demos. | Initial residency planning review. |
| 2026-07-28 | Evaluation introduced early | Unrecorded | Proposed | Makes quality observable from the start. | Initial residency planning review. |
| 2026-07-28 | Docker before Kubernetes | Unrecorded | Proposed | Containerisation is useful now; orchestration can wait. | Initial residency planning review. |

## Assumptions and open questions

### Working assumptions

- Anagh remains available full-time for preparation.
- The current repository structure is the right long-term documentation shape.
- The first employability target is the overlapping set of AI product, applied AI, AI SDK, and forward-deployed roles.
- The flagship product can start small and still produce credible evidence.

### Open questions

- Which first customer-style workflow will create the strongest forward-deployed story?
- When does `pgvector` become insufficient, if at all?
- Which evaluation metrics matter most for the first real product slice?
- Which iOS SDK surface should be exposed first to preserve ergonomics without overcommitting?

## Parking Lot

Capture interesting future topics here so they do not distract the current sprint.

| Topic | Status |
| --- | --- |
| Kafka | Future |
| Temporal | Future |
| Kubernetes | Future |
| Multi-agent orchestration | Future |
| Fine-tuning | Future |
| Local models | Future |
| Benchmarking framework | Future |

## Questions for Mentor

## CONTINUE_FROM_HERE

- Current phase: Phase 1 — Production Python and Backend Foundations
- Current sprint: Sprint 1
- Current objective: Review the provider-backed FastAPI streaming slice and preserve its evidence
- Last completed task: Implemented and tested OpenAI-backed streaming with safe pre-stream errors, cancellation cleanup, and unchanged SSE contracts
- Immediate next task: Perform the Sprint 1 code review against both approved vertical-slice designs
- Next review: Code review of the OpenAI streaming slice before any Sprint 1 scope expansion
- Current assumptions:
  - `AI Workspace` remains the flagship product.
  - The first vertical slice uses FastAPI, Python 3.13, `uv`, and SSE in
    `projects/ai-workspace/backend/`.
  - OpenAI is the first provider through one SDK adapter; the model remains environment-configurable.
  - Persistence, authentication, Redis, Docker, CI, additional providers, and provider routing remain deferred.
- Files most likely to change next:
  - [AI_PRINCIPAL_ENGINEER_PLAN.md](AI_PRINCIPAL_ENGINEER_PLAN.md)
  - `projects/ai-workspace/backend/src/ai_workspace/api/routes/chat.py`
  - `projects/ai-workspace/backend/src/ai_workspace/adapters/openai_chat.py`
  - `projects/ai-workspace/backend/tests/test_openai_chat_adapter.py`
  - `projects/ai-workspace/docs/sprint-01-vertical-slice-02-llm-streaming.md`
- Active branch: `main`
- Current blockers: None
- Open decisions: See [Decision History](#decision-history)
- Relevant files: [AI_PRINCIPAL_ENGINEER_PLAN_SPEC.md](AI_PRINCIPAL_ENGINEER_PLAN_SPEC.md), [AI Principal Engineer Plan](AI_PRINCIPAL_ENGINEER_PLAN.md), [AI Engineering Bible](docs/AI_ENGINEERING_BIBLE.md), [Career Target](docs/CAREER_TARGET.md), [Learning Principles](docs/LEARNING_PRINCIPLES.md), [Roadmap](docs/ROADMAP.md), [Project Template](templates/PROJECT_TEMPLATE.md), [ADR Template](templates/ADR_TEMPLATE.md), [Design Review Template](templates/DESIGN_REVIEW.md)
- Next highest-leverage action: Review the OpenAI adapter boundary and error semantics against the approved design
- What the mentor should do first: Review provider failure, cancellation, and secret-safety handling before proposing scope expansion
- What Codex should do first: Do not add another provider or product capability until the current slice is code-reviewed
- Last updated date: 2026-07-28
