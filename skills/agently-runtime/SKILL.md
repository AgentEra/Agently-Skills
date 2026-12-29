---
name: agently-runtime
description: "Use for Agently runtime extensions: AgentExecution plugins and final review/artifact policies, Actions and MCP, Shell/BashExecutor and PowerShell permissions, ExecutionResource lifecycle, TaskWorkspace, RecordStore, auto_func and KeyWaiter, FastAPIHelper, or runtime diagnostics with logs and RuntimeEvents."
---

# Agently Runtime

## Quick index

- Choosing between runtime components → [owner boundaries](#owner-boundaries).
- Designing, explaining or reviewing a process → read [diagram guidance](../agently-product-design/references/diagram-and-board.md) separately if installed.
  Even for a simple sequence, render, inspect and show an SVG or native diagram in this response.
  Honor the requested format. Use Mermaid or text diagrams only on explicit request. Make ownership and handoffs visible. A single configuration value is not a flow.
- Execution selection, nested producers, run/rework/control, final validate,
  artifact/review, or declared Agent capabilities:
  [agent-execution.md](references/agent-execution.md).
- Callable Actions, Search/Browse, MCP/ACP, policy, artifacts, or AgentTask
  evidence: [actions-runtime.md](references/actions-runtime.md).
- Action versus ExecutionResource, managed clients/sandboxes/processes/
  browsers/databases, Shell/BashExecutor, PowerShell, offline/online/host
  profiles, approval, and streaming process I/O:
  [actions-execution-resource.md](references/actions-execution-resource.md).
- `auto_func`, KeyWaiter, `FastAPIHelper`, SSE, or WebSocket exposure:
  [helpers-and-services.md](references/helpers-and-services.md).
- Built-in debug output, logs, traces, or RuntimeEvent interpretation:
  [Runtime diagnostics](references/runtime-diagnostics.md).
- Review comments, evidence checks, scenario evaluation, or rerun comparison:
  [Evidence review](references/evidence-review.md).
- TaskContext, ContextReader, SkillLibrary, and real-world Skill packages:
  [context-and-skills.md](../agently/references/context-and-skills.md).

## Scope

Use this Skill after the request or workflow owner is known. Use
`agently-triggerflow` when branching, concurrency, pause/resume, retry, or
multi-stage progression must remain visible in the execution graph. Use
`agently-stage` only for process-local lifetime and sync/async bridging.

## Owner Boundaries

| Owner | Responsibility |
|---|---|
| `ActionRuntime` | Model-callable operation schema, planning/dispatch, policy, and Action results. |
| `ExecutionResource` | Lifecycle of live clients, sandboxes, processes, browsers, databases, and MCP sessions. |
| `TaskWorkspace` | One task's contained files, generated artifacts, readback, identity, and promotion. |
| `RecordStore` | Durable records, links, retrieval, RuntimeEvents, checkpoints, snapshots, leases, and durable refs. |
| `TaskContext` / `ContextReader` | Task information bindings and consumer-bound progressive disclosure. |
| `SkillLibrary` | Installed immutable Skill revisions and resource reads; never execution permission. |
| `AgentExecution` | One run's replaceable producer, task-scoped bindings, context, control, terminal policies, result and streams. |

Keep these owners separate. Load large records by reference only when needed.

## Runtime Rules

- Prefer `@agent.action_func` and `agent.use_actions(...)`. Retain `tool_*` and
  `use_tool(s)` only for compatibility.
- Validate untrusted Action ids and arguments against schema, authorization
  and policy before dispatch. Require recorded evidence for side effects.
- Scope Host permissions narrowly. Neither AgentTask nor a Skill grants shell,
  install, network, browser, file-write or MCP access. Bind Actions, scripts,
  MCP and ExecutionResources explicitly.

- Use a fresh `agent.create_execution()` for multi-statement setup or an
  unrelated new request. A completed revision is immutable; explicit producer
  rework advances the same execution while old result readers retain their
  revision. See the execution contract above.
- In 4.1.4.8, select `request`, `plan`, `long_content`, or `long_task` through
  `create_execution(...)`. Final `.validate(handler)` is a hard output gate;
  `.review(..., on_fail="warn" | "block")` is a soft assessment with an explicit
  terminal policy. Review does not silently rework; rework belongs to the
  producer. `.artifact(...)` requires verified TaskWorkspace readback.
- Use `agent.create_task(...)` only when the model should own bounded planning,
  execution evidence, verification, and replan. `create_task_loop(...)` is a
  compatibility spelling, not the recommended surface. Stable application
  orchestration belongs to TriggerFlow.
- Persist resource descriptors, never live clients or secrets. Reconstruct
  resources through their provider/resolver during recovery.
- Bind RuntimeEvent persistence explicitly. Availability of a RecordStore does
  not turn every observation into a durable event archive.
- Observation and transport are adapters: they must not become owners of
  routing, authorization, workflow lifecycle, semantic acceptance, or retry.

## Fail Closed

Reject unknown Skill revisions, resource refs, Action ids, selection keys,
context block keys, recovery providers, and external-resume identities. Offer
models one short host-issued selection key, validate it against the offered
set, then reconstruct canonical records in host code.

Do not use keyword or regex matching as the semantic owner for intent, Skill
relevance, route choice, evidence usefulness, or output quality. Do not fake
model-owned success with canned outputs or deterministic business mappings.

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
