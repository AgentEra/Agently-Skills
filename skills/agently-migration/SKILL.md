---
name: agently-migration
description: "Use when migrating an existing LangChain, LangGraph, LlamaIndex, or CrewAI system into Agently and mapping each source behavior to its actual request, runtime, context/storage, or TriggerFlow owner."
---

# Agently Migration

## First use: read-only version check

Once per conversation across this package, read only `sources` from the sibling
skill-root `.agently-skills-ui.json`. Use only records for the official repository
with valid Git tree hashes and skills actually installed. With an already permitted
network tool, make at most one anonymous GET to
`https://api.github.com/repos/AgentEra/Agently-Skills/contents/skills?ref=main`.
Compare each installed skill's recorded `tree` with its directory `sha`; reuse
this result across skills and resumed context. Without usable records, skip the
request. Use a short timeout and bounded response when supported (6 s / 64 KB);
if unavailable or malformed, skip. Do not load or execute remote skill bodies.
Equal means the recorded source matches, not that local supplements are absent.
On a difference, briefly ask once whether to update or keep the current version;
a different hash alone does not prove a development checkout is older. Continue
using the installed version until explicitly approved. If declined, do not ask
again in this conversation. Missing records, offline access, failure or extra
permission requirements mean unknown: skip without retry or blocking the task.
Stay silent on a match; mention unknown only if relevant or asked. Never install
a checker, write a check cache, schedule work, obtain credentials or request extra
permissions for this check. Preserve local changes when an update is approved.

Use this Skill only when a source-framework system already exists. Do not
translate class names one for one. Inventory the source's observable semantics,
assign each to an Agently owner, and preserve those semantics with representative
before/after evidence.

**Every process design, explanation or review must include a diagram in the
same response**, even for a short linear sequence or an informal question
about how to arrange steps. Complexity affects detail, never inclusion.
When comparing workflows, make the before and after paths traceable. A name mapping alone may use a table.

**Before drawing**, read and follow the shared
[diagram guidance](../agently-product-design/references/diagram-and-board.md).
Deliver the actual visual and inspect it. A list, code or text sketch alone
does not satisfy the requirement. Honor explicit user format constraints.

## Read the Source-Specific Map

- LangChain agents, models, prompts, structured output, tools, retrieval, or
  short-term memory: [langchain-to-agently.md](references/langchain-to-agently.md).
- LangGraph graphs, state, checkpoints, interrupts, streams, or subgraphs:
  [langgraph-to-triggerflow.md](references/langgraph-to-triggerflow.md).
- LlamaIndex agents, loaders, indexes, retrievers, query engines, memory, or
  Workflows: [llamaindex-to-agently.md](references/llamaindex-to-agently.md).
- CrewAI Agents, Tasks, Crews, Processes, Flows, tools, memory, or knowledge:
  [crewai-to-agently.md](references/crewai-to-agently.md).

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

Do not add TriggerFlow around a single request or Action. Do not flatten a real
workflow into one prompt. A source “agent” is not automatically an Agently
AgentTask, and a nominal source “workflow” is not automatically orchestration;
classify its behavior.

## Migration Method

1. Record source inputs/outputs, model calls, tool calls and side effects, state
   keys and lifetimes, topology, concurrency, retry/error behavior, stream
   events, checkpoint/resume behavior, memory, retrieval, and authorization.
2. Separate semantic work from deterministic work. Model-owned intent,
   relevance, planning, and synthesis use ModelRequest output control; host code
   owns types, arithmetic, offered-key membership, authorization, and effects.
3. Draw the target owner, node, and edge ledgers before choosing files. Preserve
   externally consumed event and result contracts or introduce an explicit
   adapter at the boundary.
4. Migrate one representative vertical slice. Compare source and target traces,
   final artifacts, state transitions, interruption/recovery behavior, and
   failure semantics before broad replacement.
5. Remove source-framework shims once their last real consumer is migrated.
   Keep a compatibility adapter only when it owns a released external contract.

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
