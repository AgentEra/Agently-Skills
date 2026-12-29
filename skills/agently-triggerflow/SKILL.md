---
name: agently-triggerflow
description: Use when developer-owned execution needs inspectable branching, concurrency, joins, waits, approval, retry, runtime streams, pause/resume, recovery, or mixed sync/async orchestration. Use agently-stage instead when a provider-owned sync wrapper only bridges an async SDK.
---

# Agently TriggerFlow

## Quick index

- Choosing between one run and an application workflow → [scope](#scope) and [dependencies](#topology-first).
- Designing, explaining or reviewing a process → read [diagram guidance](../agently-product-design/references/diagram-and-board.md) separately if installed.
  Even for a simple sequence, render, inspect and show an SVG or native diagram in this response.
  Honor the requested format. Use Mermaid or text diagrams only on explicit request. Show what triggers each step, what can proceed independently and what each consumer waits for.
- Graph construction, state, lifecycle, Stage bridging, and main-repo examples:
  [overview](references/overview.md).
- Pause/resume snapshots, resource restoration, retention, and restart claims:
  [recovery](references/recovery.md).
- Optional runtime guidance versus required external wait:
  [runtime-intervention](references/runtime-intervention.md).
- Stable application stream projection: [stream-bridge](references/stream-bridge.md).
- Workflow graphs, exports, and execution traces: [Graph and observation](references/flow-graph.md).
- Full value/signal topology review:
  [execution-topology-validation](../agently-agentic-design/references/execution-topology-validation.md).
- Direct Stage scopes, settlement, bridges, channels, or listeners use
  `agently-stage`.

## Scope

Use TriggerFlow when the application owns visible multi-stage execution
semantics. Use ModelRequest/AgentExecution for one bounded request/run, and use
`agent.create_task(...)` when one Agent owns a long task's planning, evidence,
verification, and repair without application-authored stage topology.

## Topology First

Map serial values, independent branches, joins, effects, capacity, waits,
repair and terminal states before implementation. Use `batch(...)`, `for_each(...)`,
`when(...)` and managed emits for graph-visible work. Draw explicit back edges
for repetition, retry and revision instead of hidden handler loops.

A ModelRequest sees a dispatch-time snapshot. Restrict provisional `instant`
to UI or cancelable/idempotent preparation. Join and validate before dispatching
a request needing the observation.

Adjacency proves activation only. Trace values, signals, refs and consumers
across requests, Actions, subflows, files/records, waits, repairs and completion.

## Lifecycle and State

- Prefer async handlers and execution APIs when the caller owns the async
  boundary. A synchronous provider facade may use Agently-Stage internally;
  route direct bridge questions to `agently-stage`.
- Use `flow.start(...)` / `flow.async_start(...)` only for finite self-closing
  runs whose caller needs no execution handle.
- Use `flow.create_execution(auto_close=False)` for external emit, pause/resume,
  save/load, intervention, inspection, cancellation, or host-controlled close.
- Start with a positional value and close with `await execution.async_close()`.
  Close drains execution-managed nowait work and reports unresolved ownership.
- Put post-resume behavior in a downstream chunk, an explicit resume event, or
  a `data.is_resume` branch; a suspended Python frame is not the recovery
  contract.
- Execution state owns per-run chunk handoff. In async chunks, await async state,
  emit, and stream methods. Setters replace the complete value; append only for
  intentional list accumulation.
- `flow_data` is shared across executions. Save/load serializes and replaces a
  copy of that shared value; it does not provide isolation, CAS, merge, or
  concurrency safety.
- TaskWorkspace owns files, RecordStore owns durable records and recovery, and
  host storage owns business persistence. Keep compact refs/status in execution
  state and full bodies cold.

## Concurrency, Waits, and Streams

- `create_execution(concurrency=N)` bounds execution-wide handler dispatch;
  `batch(..., concurrency=N)` and `for_each(..., concurrency=N)` bound local
  fan-out.
- Host admission, provider/model rate limits, and blocking worker pools remain
  separate pressure owners.
- Use `emit_nowait(...)` / `async_emit_nowait(...)` instead of untracked
  `asyncio.create_task(...)`; execution close settles registered work.
- Use `pause_for(..., resume_to=...)` for required external input. Use runtime
  intervention only for optional context at declared boundaries.
- PolicyApproval owns framework policy gates; ExecutionExchange adapts host
  UI/webhook/queue transport; TriggerFlow owns the interrupt/resume ledger.
- Translate model parser events into stable application events. Do not expose
  raw parser paths as the frontend protocol, and reconcile provisional items
  against final validated output.

## Recovery and Dynamic-Graph Boundary

Save/load owns TriggerFlow progress and declared recovery metadata, not live
clients, callbacks, semaphores, coroutine frames, secrets, or external session
state. Restore live ExecutionResources through host/plugin resolvers and verify
external refs, versions, leases, and fence tokens before readiness. A local
RecordStore proves local restart only; do not claim distributed recovery
without a real shared provider and operational evidence.

Define developer-owned stable topology directly in importable TriggerFlow
modules with top-level handlers. Explicit submitted or model-generated DAG
data is a low-frequency TaskDAG case; read
`../agently/references/task-dag.md`. Never compile unvalidated runtime plan data
into ad hoc TriggerFlow definitions.

## API Shape

```python
from agently import Agently, TriggerFlow

flow = TriggerFlow(name="workflow-name")
factory_flow = Agently.create_trigger_flow("factory-workflow")
execution = flow.create_execution(auto_close=False)
```

`when`, `emit_nowait`, and `pause_for` are flow/runtime methods, not top-level
imports. Do not use `@flow.when(...)` as a decorator or pass a flow name as the
first positional `TriggerFlow(...)` argument.

## Anti-Patterns

- A custom event bus, state machine, DAG scheduler, or shadow execution store.
- Sleeps, polling, local completed sets, or untracked tasks in place of signals,
  joins, and execution-managed work.
- Closure-captured live business resources instead of explicit runtime
  resources and resolvers.
- `flow_data` as ordinary per-execution state.
- Rendered diagrams as topology source of truth instead of the definition and
  runtime metadata.

## First use: read-only version check

Once per conversation (including resumes), check only installed official entries
with valid Git trees in skill-root `.agently-skills-ui.json` → `sources`, if present.
With existing permission make at most one anonymous GET to
`https://api.github.com/repos/AgentEra/Agently-Skills/contents/skills?ref=main`
(6 s / 64 KB when supported). Compare recorded `tree` to directory `sha`.
Silence on match (local edits may exist). On mismatch ask once about updating,
without assuming age. Keep using installed files unless approved, preserve local
edits, respect refusal. Missing data, offline, malformed or failed checks mean
unknown: skip, mention only if relevant or asked. Never block, retry, fetch remote
bodies, install a checker, cache on disk, schedule, seek credentials or permissions.
