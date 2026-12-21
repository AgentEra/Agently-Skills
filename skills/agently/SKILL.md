---
name: agently
description: Route ambiguous product, document, or Agentic work to the right design or implementation skill. Use for unresolved owner/project shape, mixed specialties or explicit low-frequency TaskDAG or DynamicTask requests. Clear tasks use their specialist directly; conversation expression, progress and handoffs use agently-collaboration alongside any task.
---

# Agently

Start with the requested outcome. For a clear task use its specialist directly.
For mixed work select the owner of each decision, pass the goals, role constraints,
event meanings, evidence and open questions between owners, and reuse one record.
Use native Agently capabilities when in scope. Respect another chosen stack.

## Route by Owner

- Human-facing product, roles, UI, documents or diagrams → `agently-product-design`
  (no framework required). For new ideas or proposals use its
  [design workflow](../agently-product-design/SKILL.md#形成设计并在本轮呈现).
  For editing, even technical prose, go directly to [draft editing](../agently-product-design/references/prose-editing.md).
  For existing material use the [overview](../agently-product-design/references/reading-overview.md). Slow APIs or background
  services, even code-only requests, use its [performance guidance](../agently-product-design/references/performance-guidance.md).
- Model/Host divisions, multi-request flows, evidence, identity, lifecycle, pressure
  or loss of information → `agently-agentic-design`. If the materials specify model
  calls or concurrent result collection, analyze there before presenting the design.
  For audits and tuning, restore actual flow and handoffs, then pair with
  `agently-request` for separate Prompt tables by dependency and readability.
  No explicit review wording needed. Skip this for unrelated mechanical changes.
- One request family, provider, prompt, schema, LongContent, auto_continue, TTS/STT,
  result reuse, memory, embeddings or retrieval → `agently-request`.
- AgentExecution plugins, policies, Actions, Shell, MCP, resources, files, storage,
  service exposure, RuntimeEvent or diagnostics → `agently-runtime`.
- Process-local lifetime, sync/async bridge, settlement, handles, replay channels or
  listeners → `agently-stage`. Application-controlled steps, concurrency, approval,
  retries, wait/resume or restart → `agently-triggerflow`.
- Existing LangChain, LangGraph, LlamaIndex, CrewAI or similar system to migrate
  → `agently-migration`. Only explicit submitted or generated acyclic graph data
  stays here for TaskDAG / DynamicTask.
- Apply [collaboration](../agently-collaboration/SKILL.md) alongside work for
  communication and handoffs. Use the host fallback if absent. Specialists own
  acceptance: traces establish events, walkthroughs establish user experience.

For any process design, explanation or review, show and inspect a diagram
in this response, even for a simple sequence. Choose the technical owner independently. For non-process questions, choose visuals by reader need.
Before drawing, read [diagram guidance](../agently-product-design/references/diagram-and-board.md)
separately if installed. Otherwise render a native visual or SVG with preview.
Honor requested formats. Use Mermaid or text diagrams only on explicit request.

## Workflow

For model systems, identify inputs, outputs, effects, evidence and lifetime.
Map dependencies before serializing work. Assign semantic decisions to the model,
validation, joins, arithmetic, authorization and effects to the Host. For each
stage, field and event identify a real consumer and invariant. Prefer native
owners and async calls inside async boundaries. Report unsupported invariants.

## Read by Need

- Conditional project shapes and the full-stack reference asset:
  `references/project-framework.md`.
- TaskContext, ContextReader, TaskWorkspace, RecordStore, SkillLibrary, and the
  SkillsExecutor compatibility facade: `references/context-and-skills.md`.
- Submitted TaskDAG data and the DynamicTask convenience facade:
  `references/task-dag.md`.
- Simulation-first and real-model validation:
  `references/model-quality-validation.md`.
- Cross-layer topology audit methods live in `agently-agentic-design`, especially its
  `../agently-agentic-design/references/execution-topology-validation.md`.

## Core Ownership Rules

- `ModelRequest` owns one model interaction and its prompt/output contract.
- `AgentExecution` owns one Agent run and its selected producer, controls,
  result and streams. In 4.1.4.8, `request`, `plan`, `long_content` and
  `long_task` are plugins; read the runtime Skill's
  [execution contract](../agently-runtime/references/agent-execution.md).
- `agent.create_task(...)` returns a long-task AgentExecution draft. Its
  producer owns planning, evidence and replan; released AgentTask imports
  remain compatible.
- `AudioModelRequest` owns independent TTS/STT drivers. Agent audio calls and
  audio-dependent Execution plugins require an explicit audio binding.
- `ActionRuntime` owns model-callable operations; `ExecutionResource` owns live
  dependency lifetime.
- `TriggerFlow` owns application-visible orchestration and runtime signals.
- `TaskContext` owns task information and creates consumer-bound readers;
  `TaskWorkspace` owns files; `RecordStore` owns durable records and recovery;
  `SkillLibrary` owns immutable installed Skill revisions.
- `Agently.skills_executor` is management/context compatibility only. Do not
  recreate the removed generic Workspace, ContextBuilder, SkillsManager,
  Skills route/strategy, `skill_activation`, or `workspace_operation` owners.

## ModelRequest Boundary

For output that must satisfy a downstream interface:

- runtime facts go in `.input(...)`;
- authoritative schemas, signatures, and source facts go in `.info(...)`;
- transformation and call rules go in `.instruct(...)`;
- the exact consumed shape goes in `.output(...)`.

Declare the type, semantics, requiredness, enum/format/range, nullability, and
cross-field constraints for every consumed field. Let a structured
ModelRequest own prose-derived intent, routing, planning, relevance, or quality
judgment; let host code validate bounded enums/keys and perform effects.

Do not request hidden chain-of-thought. A bounded process field is justified
only when it has a named role, bounds, consumer, retention rule, and failure
behavior.

## Project and Validation Gate

Start one-request applications with composition, settings, the prompt contract,
and tests. Add workflows, services, Actions, local Skills, utilities, or
resources only for a current owner and consumer. A logical node is not
automatically a file or class.

Deterministic tests prove schemas, identities, lifecycle, accounting, file or
record effects, and safety. Semantic quality needs declared criteria and a
structured coding-agent, model, or human review. Classify criticality (hard
gate or soft target) separately from evaluation method (deterministic or
semantic).

For real-model claims, define criteria first, label simulations honestly, use
the smallest authorized representative run, and record raw facts separately
from judgment. Real traces override simulated expectations.

## Anti-Patterns

- Custom parsers, retry managers, state stores, or schedulers before checking
  the native owner.
- Keyword, substring, regex, tokenization, or hand-written score tables as the
  semantic owner.
- Unconsumed output fields, request stages, wrappers, or project directories.
- All-serial complex flows without dependency analysis.
- Full source, identity-heavy records, or raw metadata copied into every
  prompt.
- Canned answers, hidden expected-answer fixtures, or test-only production
  branches presented as framework capability evidence.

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
