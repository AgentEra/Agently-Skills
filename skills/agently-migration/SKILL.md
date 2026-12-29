---
name: agently-migration
description: "Use when migrating an existing LangChain, LangGraph, LlamaIndex, or CrewAI system into Agently and mapping each source behavior to its actual request, runtime, context/storage, or TriggerFlow owner."
---

# Agently Migration

## Quick index by source framework

- Before mapping APIs → [identify the behavior to preserve](#scope) and [its owner](#agently-owner-map).
- Designing, explaining or reviewing a process → read [diagram guidance](../agently-product-design/references/diagram-and-board.md) separately if installed.
  Even for a simple sequence, render, inspect and show an SVG or native diagram in this response.
  Honor the requested format. Use Mermaid or text diagrams only on explicit request. When comparing workflows, make the before and after paths traceable. A name mapping alone may use a table.
- LangChain agents, models, prompts, structured output, tools, retrieval, or
  short-term memory: [langchain-to-agently.md](references/langchain-to-agently.md).
- LangGraph graphs, state, checkpoints, interrupts, streams, or subgraphs:
  [langgraph-to-triggerflow.md](references/langgraph-to-triggerflow.md).
- LlamaIndex agents, loaders, indexes, retrievers, query engines, memory, or
  Workflows: [llamaindex-to-agently.md](references/llamaindex-to-agently.md).
- CrewAI Agents, Tasks, Crews, Processes, Flows, tools, memory, or knowledge:
  [crewai-to-agently.md](references/crewai-to-agently.md).

## Scope

Use this Skill only when a source-framework system already exists. Do not
translate class names one for one. Inventory the source's observable semantics,
assign each to an Agently owner, and preserve those semantics with representative
before/after evidence.

## Agently Owner Map

| Source behavior | Agently owner |
|---|---|
| One model call, prompt contract, structured result, or response stream | `agently-request` / ModelRequest |
| Model-callable tool, MCP server, sandbox, browser, database, or live client | `agently-runtime` / ActionRuntime + ExecutionResource |
| Conversation continuity | Session / SessionMemory |
| Durable records, links, retrieval, checkpoints, or snapshots | RecordStore |
| Cross-source task evidence and bounded reads | TaskContext + ContextSource + ContextReader |
| Stable multi-stage topology, branches, joins, loops, waits, resume, or runtime events | `agently-triggerflow` / TriggerFlow |
| Model-owned bounded planning, evidence, verification, and replan | AgentTask through AgentExecution |

Classify by behavior. A source agent need not become AgentTask. Reserve
TriggerFlow for actual orchestration, preserving real workflow boundaries.

## Migration Method

1. Inventory I/O, calls, effects, state keys and lifetimes, topology, concurrency,
   errors/retries, stream events, checkpoints/resume, memory, retrieval and permissions.
2. ModelRequest handles intent, relevance, planning and synthesis. Host checks
   types, arithmetic, key membership, authorization and effects.
3. Map owners, nodes and edges before choosing files. Preserve public events
   and results, adapting only at the contract boundary.
4. Migrate a vertical slice. Compare traces, artifacts, state changes, failures
   and recovery before broad replacement. Retire shims after the last consumer,
   retaining only adapters for released external contracts.

## Required Cautions

- Preserve checkpoint, interrupt, idempotency, streaming, and subflow semantics
  explicitly; matching node names is not evidence of equivalent behavior.
- Keep live resources and secrets out of serialized execution state. Persist
  descriptors and reconstruct through host-owned providers.
- Keep identity joins host-owned. Give the model one offered selection key and
  rejoin canonical records after validation.
- Do not replace source semantic routing or evaluation with keywords, regex,
  snapshots, or hardcoded business mappings.
- If Agently lacks a protocol seam needed to preserve an essential source
  behavior, report the capability gap. Do not conceal it behind a prompt or a
  deterministic substitute.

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
