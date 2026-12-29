---
name: agently-stage
description: "Use for Agently-Stage process-local task lifetime and sync/async interop: Stage scopes and handles, settlement/cancellation, StageCallBridge and StageStream, Tunnel replay channels, or local EventEmitter listeners. Choose this even inside TriggerFlow when a provider-owned sync wrapper bridges an async SDK; use TriggerFlow for application workflow orchestration or persistence."
---

# Agently Stage

## Quick index

- Choosing between local task lifetime and application workflow → [scope](#scope).
- Designing, explaining or reviewing a process → read [diagram guidance](../agently-product-design/references/diagram-and-board.md) separately if installed.
  Even for a simple sequence, render, inspect and show an SVG or native diagram in this response.
  Honor the requested format. Use Mermaid or text diagrams only on explicit request. Show who initiates each transition and when it takes effect. A single API fact is not a flow.
- Stage scopes/backend selection, `StageHandle`, settlement, cancellation,
  caller-loop task ownership, pressure, idle timeout, and snapshots:
  [task-lifecycle.md](references/task-lifecycle.md).
- `Stage.as_sync/as_async`, `StageCallBridge`, `StageStream`, `Tunnel`,
  `EventEmitter`, and compatibility names:
  [bridges-streams-events.md](references/bridges-streams-events.md).
- TriggerFlow state/signals, workflow close, recovery, or application
  orchestration: use `agently-triggerflow`.
- Actions, ExecutionResources, TaskWorkspace, RecordStore, services, or
  runtime diagnostics: use `agently-runtime`.
- Performance, thread budgets, batching, replay costs and optional notification grouping:
  [performance.md](references/performance.md).

## Scope

Agently 4.1.4.7+ requires `agently-stage>=0.3.8,<0.4.0`. Use Stage for
process-local lifetime, call-shape bridging, replay channels, and local listener
dispatch. These APIs are independently useful, while Agently also uses Stage as
a private runtime mechanism.

## Boundary

Match the caller. Use a direct call or `await` when shapes match. A sync facade
blocks its caller. Choose `async with Stage()` for async lifetime or `with Stage()`
for deliberate blocking.

- Scalar conversion → `Stage.as_sync/as_async`. Injected lifetime, managed
  blocking cancellation or iterator conversion → `StageCallBridge`.
- Results across loops/threads → `Stage.go(...)` and `StageHandle`. On the caller
  loop use `Stage.create_task(...)` for new tasks, `adopt(...)` for existing ones.
- Generator replay → `StageStream`. Independently writable local replay → `Tunnel`.
  Local listeners → `EventEmitter`.

## Invariants

- Body completion and settlement are different facts. Read the body with
  `get()`/`async_get()` and wait for retained descendants/finalizers with
  `wait_settled()`/`async_wait_settled()` when their completion matters.
- Never block the caller-owned loop needed by the work. Use the matching async
  barrier when Stage reports a lifecycle conflict.
- After cancellation, wait for settlement before claiming no later Stage-owned
  work can occur. Stage cannot preempt a non-cooperative blocking function or
  undo an external side effect.
- Put concurrency, pending, worker, and idle limits at their actual pressure
  boundaries. Carrier-loop count is not application admission control.
- Automatic Stage scopes remain independent even when they safely reuse a
  carrier.

Stage does not own workflow progression, business retry, persistence,
authorization, provider cancellation acknowledgement, or external side
effects. `TriggerFlowExecution` remains Agently's public workflow lifecycle
owner; Stage objects and carrier state must not enter execution snapshots.

`LocalTaskScope` and the historical Stage dispatch/function type names are 0.3
compatibility surfaces. Do not teach them as new owner layers.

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
