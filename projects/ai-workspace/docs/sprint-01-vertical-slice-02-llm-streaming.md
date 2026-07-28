# Design: AI Workspace Vertical Slice 2 — Real LLM Streaming
<!-- markdownlint-disable MD013 -->

| Field | Value |
| --- | --- |
| Status | Implemented |
| Product | [AI Workspace](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#flagship-product) |
| Phase / Sprint | [Phase 1 / Sprint 1](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#current-focus) |
| Date | 2026-07-28 |
| Previous slice | [Sprint 1 backend vertical slice](sprint-01-backend-vertical-slice.md) |
| Related roadmap | [Roadmap overview](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#roadmap-overview) |
| Related decision log | [Decision log](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#decision-log) |
| Review checklist | [Design review checklist](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#design-review-checklist) |

## Objective

Replace the deterministic mock token generator with streaming from one real LLM
provider while preserving the existing `POST /api/v1/chat/stream` HTTP and SSE
contract. The slice proves that AI Workspace can safely establish, stream, cancel, and
test a provider-backed chat request without creating a multi-provider framework.

## Why This Slice Exists

The first slice proved the local API, validation, SSE framing, and test loop without
network uncertainty. This slice introduces the first real external dependency and the
operational concerns that follow: secret management, provider latency, timeouts,
failure handling, cancellation, and usage information. It is the smallest credible
step from a backend service to an AI application.

## Scope

- Stream text from one real LLM provider through the existing chat endpoint.
- Load an API key from environment-backed configuration.
- Add a narrow chat-model port and one OpenAI adapter.
- Handle provider configuration, timeout, rate-limit, and unavailable-provider errors
  safely.
- Close the upstream stream when the client disconnects.
- Record latency and provider usage when supplied by the stream, without exposing new
  SSE fields.
- Test the application with a fake port or mocked SDK; automated tests make no live
  network calls.

## Non-goals

- Multiple LLM providers, provider selection, a provider registry, or model routing.
- Database persistence, authentication, authorization, or multi-tenancy.
- Redis, queues, background jobs, RAG, document ingestion, tools, agents, or memory.
- Docker, CI, deployment changes, dashboards, or distributed tracing.
- New client-visible SSE event types, request fields, response fields, or retries.
- A generic framework beyond the one port needed to isolate the OpenAI SDK.

## Architecture Diagram

```text
FastAPI Route
      ↓
Chat Application Logic
      ↓
Chat Model Port
      ↓
OpenAI Adapter
```

The route continues to own HTTP and SSE framing. The application logic owns the chat
operation and depends only on the port. The adapter owns OpenAI SDK calls and converts
SDK-specific stream objects and errors into the port contract.

## Current Architecture

```text
POST /api/v1/chat/stream
      ↓
FastAPI route and SSE encoder
      ↓
stream_mock_tokens()
      ↓
token and done SSE events
```

The current `stream_mock_tokens()` implementation is deterministic, has no network
dependency, and does not need configuration or cancellation cleanup. Its output and
the route’s SSE framing are the compatibility baseline for this slice.

## Proposed Architecture

```text
POST /api/v1/chat/stream
      ↓
FastAPI route and unchanged SSE encoder
      ↓
Chat application logic
      ↓
ChatModelPort
      ↓
OpenAIChatAdapter → official OpenAI Python SDK → OpenAI streaming API
```

`create_app()` constructs the production dependency graph or accepts a test double.
The route receives the application dependency through the application factory or a
FastAPI dependency wired by that factory. The application module must not import the
OpenAI SDK. No provider registry, base adapter hierarchy, or second provider is
introduced.

## Component Responsibilities

| Component | Responsibility | Must not own |
| --- | --- | --- |
| `main.py` / `create_app()` | Construct production dependencies or accept an injected test dependency; register routes. | SDK calls in route handlers or global provider setup. |
| `api/routes/chat.py` | Validate HTTP input, map application errors to HTTP before the stream starts, and encode unchanged SSE events. | OpenAI imports, SDK exception types, secret access, or provider retry policy. |
| Chat application logic | Request a model stream through the port, preserve token order, collect optional terminal usage, and close the stream on cancellation. | OpenAI SDK imports, HTTP response construction, or secret parsing. |
| `ChatModelPort` | Represent only opening and consuming one streamed chat completion, plus closing it early. | Provider discovery, routing, tools, persistence, or prompt frameworks. |
| `OpenAIChatAdapter` | Use the official SDK, translate provider chunks and errors into port values, and close the upstream stream. | FastAPI types, SSE formatting, or request-body logging. |
| `core/config.py` | Load provider settings from environment configuration. | Printing or logging secret values. |
| Tests / fakes | Verify contracts with injected fakes or mocked SDK calls. | Live provider access. |

## API Contract Compatibility

The endpoint and its wire contract remain unchanged.

| Aspect | Slice 1 contract | Slice 2 requirement |
| --- | --- | --- |
| Endpoint | `POST /api/v1/chat/stream` | Unchanged. |
| Request | `{"message": "..."}`; trimmed, non-blank, 1–4,000 characters | Unchanged. |
| Success status | `200 OK` | Unchanged. |
| Headers | `text/event-stream`, `Cache-Control: no-cache`, `X-Accel-Buffering: no` | Unchanged. |
| Token event | `event: token` with `{"index": n, "text": "..."}` | Unchanged; text now originates from the provider. |
| Completion event | one `event: done` with `{"token_count": n}` | Unchanged; usage is recorded out of band only. |
| Validation error | FastAPI `422` | Unchanged. |
| Mid-stream failure | Connection terminates after safe server-side recording | Unchanged; no in-band `error` event is added. |

Provider errors detected before the response begins use the proposed HTTP mapping below.
They do not change the successful SSE schema.

## Provider Interface

The port is intentionally narrow and provider-specific concepts do not cross it.

```text
ChatModelPort
  open_stream(message: str) -> model stream

Model stream
  yields ordered text deltas
  may expose terminal usage when the provider supplies it
  closes the upstream stream on cancellation or completion
```

The application needs only three capabilities: open a stream for one validated message,
consume ordered text deltas, and close the stream early. A terminal usage value is
optional because not every provider stream supplies it. The port must use application
types such as `TextDelta` and optional `Usage`, not OpenAI chunk or exception types.

**Proposed:** Define the port and its small value types alongside the existing chat
application logic, not in a new top-level architecture package. This is an SDK
boundary, not a general provider framework.

## OpenAI Adapter Behaviour

**Proposed:** Use OpenAI as the first provider through the official OpenAI Python SDK.
The adapter will:

1. Create an asynchronous streamed chat request with the configured model.
2. Translate non-empty provider text deltas into application `TextDelta` values.
3. Capture final usage only when the SDK and selected stream provide it.
4. Translate SDK-specific failures into a small set of application error categories.
5. Close the provider stream in `finally` on normal completion, cancellation, or an
   exception.

The adapter must not concatenate all provider output before yielding it. It must not
log the user message, API key, authorization headers, raw provider request, or raw
provider response. Model choice is configuration, not an API request field in this
slice.

## Configuration and Secret Handling

**Proposed:** Add environment-backed settings for `OPENAI_API_KEY`, the initial model
name, and timeout configuration. Local development supplies secrets through the shell
environment or an ignored local environment file; secrets are never committed to
`pyproject.toml`, `uv.lock`, tests, documentation examples, or logs.

`create_app()` is the composition root. It should construct the production adapter from
settings, while tests inject a fake port or application dependency through the factory.
Missing or invalid production configuration must produce a safe, actionable local
startup or pre-stream application failure without revealing secret values. The health
endpoint remains a process-health endpoint and does not validate external provider
credentials.

## Streaming and Cancellation Behaviour

The route must start the provider stream before committing SSE headers when practical,
so known configuration and connection failures can become a normal non-stream HTTP
error. Once the first SSE bytes are sent, HTTP status and headers cannot change; an
upstream failure then ends the connection without an additional SSE event.

### Verified SDK Behaviour

Verified on 2026-07-28 with the installed official `openai` Python SDK version 2.49.0
and the [OpenAI streaming guide](https://developers.openai.com/api/docs/guides/streaming-responses):

- `AsyncOpenAI.responses.create(..., stream=True)` is awaited and returns an
  `AsyncStream` backed by the upstream HTTP response. Connection, credential, HTTP
  status, and initial request failures therefore surface before the application creates
  `StreamingResponse` and can map to a non-stream HTTP error.
- `AsyncStream` is asynchronously iterable and exposes `await close()`. Its iterator
  also closes the underlying response when fully consumed, but the application must
  still call `close()` in `finally` to handle cancellation and exceptions explicitly.
- The Responses API emits typed semantic events, including `response.output_text.delta`
  and `response.completed`; terminal usage is only captured when the completed event
  supplies it.

Limitation: awaiting stream creation establishes the upstream HTTP response, not model
completion or the first token. Provider failures that occur while consuming events are
mid-stream failures and must terminate the already-started SSE connection safely.

When the client disconnects, Starlette cancels the response iterator. The application
logic must re-raise `CancelledError`, avoid treating cancellation as a provider error,
and close the provider stream in `finally`. The adapter must release its SDK stream or
HTTP response exactly once. Cancellation does not trigger a retry and does not write a
request body to logs.

## Timeout and Retry Policy

**Proposed timeout policy:** configure separate connection and stream-idle limits, with
an initial working default of 10 seconds to establish a connection and 60 seconds
without a provider chunk. The final values require a short local and provider-backed
validation pass before acceptance. Timeouts must become application-level errors, not
SDK types in routes.

**Proposed retry policy:** no automatic retries in this slice. A streaming request can
have cost and non-deterministic output, and retrying after a partial response risks
duplicating user-visible content. The client may issue a new request. Revisit one
pre-first-token retry only when production evidence shows transient failures dominate
and no stream output has been sent.

## Error Mapping

The mapping is **Proposed** and applies only before the SSE response starts.

| Application error category | HTTP status | Client response | Server-side record |
| --- | --- | --- | --- |
| Missing or invalid provider configuration | `503 Service Unavailable` | Generic service-configuration message | Error category and configuration field name only; never its value. |
| Provider timeout | `504 Gateway Timeout` | Generic provider-timeout message | Error category and elapsed duration. |
| Provider rate limit | `429 Too Many Requests` | Generic temporary-capacity message | Error category and provider retry metadata when available. |
| Provider unavailable or network failure | `503 Service Unavailable` | Generic provider-unavailable message | Error category and elapsed duration. |
| Provider request rejected | `502 Bad Gateway` | Generic provider-request failure message | Error category only; no message body or provider payload. |
| Unexpected application failure | `500 Internal Server Error` | Generic internal-error message | Exception information without user message or secrets. |

After stream start, the connection terminates and the same safe error category may be
recorded. The service does not send raw provider errors, stack traces, or an SSE error
event in this slice.

## Observability

### Observability: What is it in this system?

Observability is the minimum safe evidence needed to understand whether a provider
stream was established, completed, timed out, cancelled, rate-limited, or failed.

### Observability: Why do we need it?

The first external call introduces failures that cannot be reproduced from local route
logic alone. We need to distinguish a client disconnect from a provider issue without
recording user content or credentials.

### Observability: What is the smallest useful implementation now?

Use standard-library logs for lifecycle outcome, provider-error category, elapsed
duration, token-event count, and optional terminal usage. Do not add a structured
logging dependency, dashboards, traces, or alerts. Do not log API keys or messages.

### Observability: How would a mature production system implement it later?

A mature service would add correlation identifiers, structured events, metrics,
distributed traces, dashboards, alerts, SLOs, retention controls, and request sampling
with explicit privacy review.

## Security Considerations

### Security: What is it in this system?

Security is protecting the OpenAI credential and preventing user messages or provider
responses from becoming accidental logs, error payloads, or committed artifacts.

### Security: Why do we need it?

This is the first slice to send user-provided content outside the process and to hold a
credential that can create cost and data-exposure risk.

### Security: What is the smallest useful implementation now?

Read the API key from environment-backed configuration, validate its presence without
printing it, redact or omit message-bearing fields from logs, use HTTPS through the SDK,
and return generic client errors. Keep the model fixed in configuration.

### Security: How would a mature production system implement it later?

Use a managed secret store, key rotation, least-privilege service identities, egress
controls, audit logs, data-classification controls, retention policy, rate limits, and
provider data-governance review.

## Latency Measurement

### Latency: What is it in this system?

Latency is the elapsed time to establish the provider stream, emit the first token, and
complete or terminate the stream.

### Latency: Why do we need it?

Streaming is the user-visible value of this slice. Separating setup latency from
time-to-first-token and completion helps diagnose a slow provider versus a slow local
boundary.

### Latency: What is the smallest useful implementation now?

Measure monotonic elapsed durations around provider-stream open, first emitted token,
and stream completion. Record only aggregate durations and outcome category in safe
logs; do not add a metrics backend.

### Latency: How would a mature production system implement it later?

Publish histograms for connection latency, time-to-first-token, inter-token delay,
completion latency, and error rate; correlate them by model, release, and region with
privacy-safe tracing.

## Reliability and Retries

### Reliability and retries: What is it in this system?

Reliability is predictable behaviour when the provider is slow, unavailable,
rate-limited, or the client disconnects. Retries are controlled re-attempts after a
failure.

### Reliability and retries: Why do we need it?

The provider is now a network dependency. Unbounded waits, duplicate partial answers,
or retrying after cancellation would make the user experience and cost unpredictable.

### Reliability and retries: What is the smallest useful implementation now?

Use bounded timeouts, safe error mapping before stream start, cleanup in `finally`, and
zero automatic retries. Preserve the current terminal-connection behaviour after a
stream begins.

### Reliability and retries: How would a mature production system implement it later?

Use retry budgets, exponential backoff with jitter, circuit breakers, provider-health
signals, idempotency-aware pre-stream retries, fallback models or providers, and
graceful-degradation policies backed by measured outcomes.

## Testing Strategy

Automated tests must run without `OPENAI_API_KEY`, network access, or live provider
calls.

| Test level | Scenario | Test double / evidence |
| --- | --- | --- |
| Application unit | Ordered text deltas become ordered tokens and one unchanged `done` event. | Fake `ChatModelPort`. |
| Route integration | Existing success headers, event names, payloads, token indices, and validation remain stable. | Factory-injected fake port. |
| Cancellation | A cancelled response closes the fake upstream stream and does not retry. | Instrumented fake stream. |
| Error mapping | Configuration, timeout, rate-limit, unavailable, and unexpected categories map safely before stream start. | Fakes raising application errors. |
| OpenAI adapter unit | SDK chunks and SDK errors translate to port values and categories. | Mocked official SDK client; no network. |
| Usage and latency | Optional terminal usage and monotonic timing are recorded when present. | Deterministic fake clock / fake stream. |

The existing mock implementation is a **Proposed** test fake. If retained, it should
move out of the production path or implement the port only in test support; production
chat must use the real adapter. Contract tests must explicitly assert that the response
contains no provider-specific fields.

## Acceptance Criteria

- [ ] The existing request validation, endpoint path, success status, headers, token
  event schema, `done` event schema, and validation response remain unchanged.
- [ ] Application chat logic imports the port and application types only; it does not
  import the OpenAI SDK.
- [ ] The OpenAI adapter uses one configured provider and model through the official SDK.
- [ ] API keys and user messages are absent from logs, errors, tests, and repository
  artifacts.
- [ ] Provider setup, timeout, rate-limit, unavailable, and unexpected errors receive
  the proposed safe handling before the response starts.
- [ ] Mid-stream provider failures and client cancellation close the upstream stream
  without sending a new SSE event type or retrying.
- [ ] Latency and provider usage are recorded only when available and without changing
  the SSE payload.
- [ ] Tests use fakes or mocked SDK calls and make no network requests.
- [ ] The implementation passes the [Definition of Done](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#definition-of-done) and relevant [Engineering Judgment Framework](../../../AI_PRINCIPAL_ENGINEER_PLAN.md#engineering-judgment-framework) checks.

## Expected File Changes

```text
projects/ai-workspace/backend/
├── pyproject.toml                              # add official OpenAI SDK
├── src/ai_workspace/
│   ├── main.py                                 # compose production or test dependency
│   ├── core/config.py                          # environment-backed provider settings
│   ├── api/routes/chat.py                      # preserve HTTP/SSE; inject application logic
│   ├── services/chat_service.py                # chat application logic and narrow port
│   └── adapters/openai_chat.py                 # OpenAI SDK-specific adapter
└── tests/
    ├── test_chat.py                            # preserve public contract with a fake
    ├── test_chat_service.py                    # application, cancellation, and errors
    ├── test_openai_chat_adapter.py             # mocked SDK translation tests
    └── fakes.py                                # deterministic port and stream fakes
```

The exact module names are **Proposed**. The `adapters/` directory is the only new
boundary and exists solely to contain the OpenAI SDK. No provider registry, generic
base class, or second adapter is permitted.

## Implementation Sequence

1. Approve the proposed provider, SDK, composition-root, timeout, retry, error, mock,
   and usage decisions in this document.
2. Add the SDK and environment-backed settings without committing a key.
3. Define the narrow port and application values; migrate the deterministic mock to a
   test fake if that decision is accepted.
4. Update `create_app()` to compose the production adapter and accept an injected fake
   for tests.
5. Implement the OpenAI adapter with pre-stream setup, chunk translation, cleanup, and
   SDK-error translation.
6. Update chat application logic and the route while preserving the existing SSE encoder
   and public contract.
7. Add no-network unit and integration tests for success, validation, cancellation,
   errors, usage, and latency recording.
8. Run the full suite, review logs for secret/message safety, and verify the wire
   contract against Slice 1 before recording results.

## Open Questions

| Question | Status | Resolution evidence needed |
| --- | --- | --- |
| Which OpenAI model is the first configured model? | Proposed | A small local quality, latency, and cost comparison for the intended chat use case. |
| Does the selected stream return terminal usage reliably? | Proposed | SDK documentation plus a manually verified non-test stream. |
| What exact connection and idle-stream timeouts are acceptable? | Proposed | Local fault injection and an observed provider-backed request. |
| Should missing API configuration fail app startup or only the chat endpoint? | Proposed | Developer-experience review that preserves useful health checks and test injection. |
| Can a provider stream be established before SSE headers are committed with the selected SDK? | Proposed | Adapter spike and integration test. |
| Is one pre-first-token retry justified? | Proposed | Evidence of transient failures and an idempotency/cost analysis. |

## What Is Deliberately Deferred

| Deferred item | Why deferred | Revisit when |
| --- | --- | --- |
| Second provider and fallback | One adapter is sufficient to learn the SDK boundary; fallback needs measured provider-risk evidence. | Provider availability, cost, or capability creates a demonstrated need. |
| Provider registry and model routing | There is one configured provider and one model. | At least two concrete provider/model selection cases exist. |
| Prompt versioning and structured output | The current chat request has one message and unstructured streamed text. | The product has a real task requiring controlled output. |
| Persistent usage or cost records | No database exists in this slice. | Sprint 3 persistence or Sprint 5 observability work. |
| Distributed tracing, metrics backend, dashboards, and alerts | Minimal safe logs and timing are enough to diagnose one external dependency. | Multiple components or operational usage creates diagnostic pressure. |
| Automatic retries and circuit breakers | They add duplicate-output and cost risk before failure data exists. | Evidence identifies transient provider failures as a material user problem. |
| Auth, rate limiting, and quotas | The product remains stateless and single-user for this sprint. | Sprint 3 introduces users and protected resources. |

## Review Decision

**Outcome:** Approved and implemented

The implementation preserves the existing HTTP and SSE contract and constrains the SDK
dependency to `OpenAIChatAdapter`. It uses the official asynchronous Responses API SDK,
factory-composed dependencies, a model name from environment configuration, a 10-second
connection timeout, zero automatic retries, test-only fakes, and optional terminal usage
recording. Validation includes network-free contract, pre-stream error, cancellation,
adapter, logging-safety, and usage tests.

Known SDK limitation: awaiting stream creation establishes the upstream HTTP response,
but cannot guarantee a model token. Failures during asynchronous event consumption occur
after local SSE response creation and therefore safely terminate the connection rather
than changing its HTTP status.
