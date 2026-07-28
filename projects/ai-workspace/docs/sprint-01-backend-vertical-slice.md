# Design: AI Workspace First FastAPI Vertical Slice
<!-- markdownlint-disable MD013 -->

| Field | Value |
| --- | --- |
| Status | Proposed |
| Product | [AI Workspace](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#flagship-product) |
| Phase / Sprint | [Phase 1 / Sprint 1](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#current-focus) |
| Date | 2026-07-28 |
| Related plan | [AI Principal Engineer Plan](../../../AI_PRINCIPAL_ENGINEER_PLAN.md) |
| Related roadmap | [Roadmap overview](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#roadmap-overview) |
| Related decision log | [Decision log](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#decision-log) |
| Review checklist | [Design review checklist](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#design-review-checklist) |

## Objective

Create the smallest production-shaped backend slice for AI Workspace: a locally
running FastAPI service that validates a chat request and streams deterministic mock
tokens to the caller using Server-Sent Events (SSE). This establishes the API,
async-streaming, testing, and project-layout baseline for later real-provider work.

```text
Client
  │
POST /api/v1/chat/stream
  │
FastAPI Route
  │
Chat Application Service
  │
Mock Token Generator
  │
SSE Response
```

## Scope

- A FastAPI service located in `projects/ai-workspace/backend/`, using Python 3.13 and `uv`.
- `GET /api/v1/health` for process health.
- `POST /api/v1/chat/stream` for validated, mock token streaming over SSE.
- Typed request models and documented API error behaviour.
- Deterministic mock streaming with automated tests.
- Minimal configuration for application metadata only.

## Non-goals

- Connecting to a real LLM provider or designing a provider abstraction.
- Persisting conversations, messages, or users.
- Authentication, authorization, rate limiting, or multi-tenancy.
- PostgreSQL, Redis, vector storage, background jobs, or queues.
- Docker, CI, deployment, distributed tracing, or production dashboards.
- A web or iOS client.
- Premature layers intended for later phases.

These exclusions keep the slice aligned with the [roadmap](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#detailed-execution-plan): it proves the HTTP and streaming boundary before adding product or infrastructure complexity.

## What We Deliberately Didn't Build

| Omitted capability | Why it was postponed | Expected introduction |
| --- | --- | --- |
| Authentication | There are no users, persisted resources, or protected operations in a stateless mock-chat slice. | Sprint 3, with multi-user persistence. |
| Database | The request and mock response have no durable state. Introducing storage now would create a schema without a product need. | Sprint 3. |
| OpenAI integration | A real provider would obscure whether the HTTP, validation, and SSE boundaries work independently. | Sprint 2, as part of LLM application fundamentals. |
| Docker | Local API and stream correctness must be proven before packaging the runtime. | Later in Sprint 1. |
| Redis | No caching, queueing, rate-limit, or shared-state requirement exists. | No committed sprint; reassess no earlier than Sprint 10 if evidence creates a concrete need. |
| Structured logging | The slice requires only safe error logging; correlation, structured events, and operational conventions would add unvalidated surface area. | Later in Sprint 1. |
| Metrics | There is no provider latency, cost, dependency, or production traffic to measure yet. | Sprint 5, with evaluation and observability. |
| Provider abstraction | One mock generator is not evidence for a multi-provider boundary. | Sprint 2, once a real provider and fallback requirements exist. |

This is deliberate sequencing, not missing architecture. The [Definition of Done](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#definition-of-done) remains the quality gate for each later addition.

## Accepted Decisions

| Decision | Status | Rationale |
| --- | --- | --- |
| Backend location is `projects/ai-workspace/backend/` | Accepted | Keeps the implementation with its flagship-project evidence while preserving a single repository. |
| Runtime is Python 3.13 | Accepted | Establishes the current Python baseline for Sprint 1. |
| Dependency manager is `uv` | Accepted | Provides a reproducible, modern Python dependency workflow. |
| Product name is AI Workspace | Accepted | This is the flagship product named by the execution plan. |
| Streaming transport is SSE | Accepted | The first interaction is one-way token streaming; SSE meets that need with less protocol complexity than WebSockets. |

## API Contracts

All endpoints are versioned under `/api/v1`. The service is stateless: the chat
request represents one mock turn and carries no conversation identifier.

### `GET /api/v1/health`

Returns whether the application process is able to receive requests. It does not
check external dependencies because this slice intentionally has none.

**Success response — `200 OK`**

```json
{
  "status": "ok"
}
```

#### Response model

| Field | Type | Constraint | Meaning |
| --- | --- | --- | --- |
| `status` | string | Always `"ok"` in this slice | Process health state. |

### `POST /api/v1/chat/stream`

Validates a single user message and opens an SSE response whose mock tokens represent
the generated assistant text. No provider is called and no data is retained.

**Request model — `ChatStreamRequest`**

```json
{
  "message": "Explain SSE in one sentence."
}
```

| Field | Type | Required | Validation | Meaning |
| --- | --- | --- | --- | --- |
| `message` | string | Yes | Trimmed value must contain 1–4,000 characters. | The single user message used to seed a deterministic mock response. |

**Successful response — `200 OK`**

| Header | Value |
| --- | --- |
| `Content-Type` | `text/event-stream; charset=utf-8` |
| `Cache-Control` | `no-cache` |
| `X-Accel-Buffering` | `no` |

The response body is an SSE stream described below. It has no ordinary JSON response
model because events are the response contract.

**Validation error — `422 Unprocessable Content`**

FastAPI's standard validation response is the contract for malformed JSON, a missing
`message`, non-string values, and blank or overlong messages. Tests must assert the
status code and that the response identifies the invalid request field, rather than
coupling tests to FastAPI's entire error-message wording.

**Unexpected server error — `500 Internal Server Error`**

Unexpected errors must not be emitted as a successful stream. The service should log
the failure with request context that excludes the message body. A custom error schema
is intentionally deferred until the service has more than one client-facing failure
mode.

## SSE Event Format

Each event follows the SSE wire format: an optional `event:` name, one `data:` line
containing a JSON object, and a blank line terminator. The response ends after exactly
one `done` event.

```text
event: token
data: {"index":0,"text":"SSE "}

event: token
data: {"index":1,"text":"streams "}

event: done
data: {"token_count":2}

```

| Event | Data model | Contract |
| --- | --- | --- |
| `token` | `{"index": <non-negative integer>, "text": <non-empty string>}` | Emitted in strictly increasing index order. Concatenating `text` values yields the complete mock response. |
| `done` | `{"token_count": <non-negative integer>}` | Emitted once, after all `token` events. `token_count` equals the number of emitted token events. |

### Proposed Streaming Defaults

- Mock output is deterministic for a given request so tests do not depend on timing or a provider.
- Event names are explicit (`token`, `done`) rather than relying on unnamed SSE messages.
- The slice does not emit SSE `id`, `retry`, `error`, or heartbeat events. Reconnection and partial-stream recovery are deferred until a real provider and client requirements exist.
- The service should yield individual mock tokens asynchronously. It should not use artificial delays merely to make the stream look realistic.

## Component Responsibilities

| Component | Responsibility | Must not own |
| --- | --- | --- |
| `main.py` | Create the FastAPI application and register the versioned API router. | Chat generation, validation rules, or environment-specific business behaviour. |
| `api/routes/health.py` | Define the health HTTP contract and return the health response model. | Dependency checks not present in this slice. |
| `api/routes/chat.py` | Define request/response HTTP behaviour, invoke the chat service, and adapt its tokens to SSE. | Mock response policy or persistence. |
| `services/chat_service.py` | Produce a deterministic asynchronous sequence of mock tokens for a validated message. | HTTP response construction, FastAPI imports, or provider-specific logic. |
| `core/config.py` | Hold typed application metadata and configuration loading conventions needed by this slice. | Secrets, provider configuration, or deployment policy. |
| `tests/` | Verify public HTTP contracts and the deterministic streaming sequence. | Reimplementing the application logic. |

The boundary is deliberately a small modular monolith, consistent with the plan's
[Decision History](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#decision-history). Route
handlers own transport concerns; the service owns mock token generation. This makes a
future provider integration a local change without abstracting providers before there
is evidence for more than one.

### Folder Naming Recommendation

**Recommendation: retain `services/` for Sprint 1.** It contains one narrowly scoped
application operation, `chat_service.py`, and its ownership is explicit in the table
above. Renaming it to `application/` or adding `application/services/` now would
suggest a broader architectural boundary before a second use case or layer justifies
it. Revisit the name when Sprint 2 introduces provider integration or more than one
application operation; until then, do not allow `services/` to become a miscellaneous
utility bucket.

## Error Handling

| Scenario | HTTP / stream behaviour | Handling |
| --- | --- | --- |
| Unknown route | `404 Not Found` | FastAPI default. |
| Wrong method | `405 Method Not Allowed` | FastAPI default. |
| Invalid JSON or request model | `422 Unprocessable Content` | FastAPI validation response; do not enter the chat service. |
| Chat-service failure before streaming begins | `500 Internal Server Error` | Log safely and return a non-stream error response. |
| Failure after streaming begins | Connection terminates | Log safely. Do not invent an in-band recovery contract until client requirements are known. |

No retries are required: there is no network dependency in this slice. Request bodies
must not be logged because even a mock chat message is user-provided content.

## Testing Strategy

Use `pytest` to protect the externally visible contract and the service boundary.

| Test level | Cases | Evidence |
| --- | --- | --- |
| Endpoint — health | `200`, JSON content type, and exact health response model. | The process-health contract is stable. |
| Endpoint — chat success | `200`, SSE content type, one or more `token` events, strictly ordered token indices, one final `done`, and matching token count. | A client can consume the complete stream. |
| Endpoint — chat validation | Missing, blank, non-string, and overlong `message` values return `422`; the service is not invoked. | Invalid input cannot reach generation. |
| Service unit | A representative valid message produces a deterministic ordered token sequence. | Mock generation remains predictable without HTTP coupling. |

Tests should consume the response body to completion and parse SSE event boundaries;
they should not assert wall-clock timing. No live network calls, external services, or
environment secrets are permitted in the test suite.

## Acceptance Criteria

- [ ] `projects/ai-workspace/backend/` contains the agreed Python 3.13 and `uv` project configuration.
- [ ] The service exposes `GET /api/v1/health` and returns the documented `200` response.
- [ ] The service exposes `POST /api/v1/chat/stream` and validates `ChatStreamRequest` before beginning a stream.
- [ ] A valid chat request receives the documented SSE headers and a deterministic sequence of `token` events followed by exactly one `done` event.
- [ ] Invalid chat requests return `422` and do not create a stream.
- [ ] Automated tests cover health, successful streaming, invalid input, and deterministic token generation.
- [ ] No real LLM provider, database, authentication, Redis, Docker, or application client is introduced.
- [ ] The implementation is reviewed with the [Definition of Done](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#definition-of-done) and [Code Review Checklist](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#code-review-checklist).

## Open Questions

| Question | Status | Why it is deferred |
| --- | --- | --- |
| Should the first client need a request/correlation identifier in headers and stream events? | Open | It is useful for observability but no client or operational workflow exists yet. |
| Should a future provider failure use a terminal SSE `error` event or a terminated connection? | Open | The correct contract depends on client recovery requirements and provider behaviour. |
| What message and token limits are appropriate once identity, rate limits, and model context limits exist? | Open | The initial 4,000-character guard is a proposed safety boundary, not a product quota. |
| When should a backend README, Docker, CI, and structured logs be added? | Open | They are Phase 1 deliverables but intentionally outside this first slice. |

## Proposed File Structure

```text
projects/ai-workspace/backend/
├── pyproject.toml
├── src/
│   └── ai_workspace/
│       ├── main.py
│       ├── api/
│       │   └── routes/
│       │       ├── health.py
│       │       └── chat.py
│       ├── services/
│       │   └── chat_service.py
│       └── core/
│           └── config.py
└── tests/
    ├── test_health.py
    └── test_chat.py
```

`__init__.py` files, test fixtures, and dependency lock files may be added only where
required by Python packaging or the chosen test setup. They are implementation details,
not additional architectural layers.

## Expected Evolution

The design is intentionally small because each later sprint extends a proven boundary,
rather than replacing it with a speculative framework.

```text
Sprint 1
API → Chat Application Service → Mock Token Generator → SSE Response

Sprint 2
API → Chat Application Service → Real LLM Provider → SSE Response

Sprint 3
API → Chat Application Service → Persistence

Sprint 4
API → Chat Application Service → Retrieval

Sprint 6
API → Chat Application Service → Workflow Agent
```

The [roadmap](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#roadmap-overview) determines when
these extensions are earned. The present implementation should not pre-create their
interfaces.

## Implementation Sequence

1. Initialize the `projects/ai-workspace/backend/` project with Python 3.13, `uv`, FastAPI, and test tooling.
2. Create the application factory or application entry point and register the `/api/v1` router.
3. Implement and test the health contract.
4. Implement `ChatStreamRequest` validation and test invalid-request behaviour.
5. Implement the deterministic asynchronous mock-token service and unit tests.
6. Adapt the service sequence into the documented SSE contract and add endpoint tests.
7. Run the full test suite and review the implementation against this document and the linked checklists.
8. Record any implementation-discovered architectural decision as an ADR or update this design with evidence; do not silently extend the scope.

## Review Decision

**Outcome:** Approved with minor comments

The accepted stack choices are ready to implement. The request limit, exact SSE event
schema, and minimal configuration surface are **Proposed** and should be confirmed
during the pre-implementation review. No application code is authorized by this
document alone.

## Strengths

- The slice establishes the real product boundary—validated request to streamed
  response—without introducing a provider dependency.
- The API and SSE contracts are explicit and testable, including completion ordering.
- Route and generation responsibilities are separated without adding framework-driven
  layers.
- The deferred work is connected to the [roadmap](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#roadmap-overview), not treated as forgotten scope.

## Risks

- A deterministic mock stream does not exercise provider timeouts, cancellation, or
  partial-response behaviour; those risks remain for Sprint 2.
- The `422` response is intentionally FastAPI-native, so tests must protect the
  semantic contract rather than framework wording.
- The proposed message limit is a safety boundary, not evidence-based product policy;
  it must be reconsidered when model context and user identity exist.

## Future Refactoring Candidates

- Reconsider `services/` only when multiple use cases make its ownership ambiguous.
- Extract reusable SSE encoding only if another streaming endpoint needs the same wire
  contract.
- Introduce provider and persistence interfaces only in the sprints that require them.

## Recommendation

**Approved with minor comments.** Preserve the proposed request limit and SSE event
schema as review items, then implement only the acceptance criteria in this document.
