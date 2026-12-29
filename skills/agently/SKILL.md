---
name: agently
description: Route ambiguous product, document, or Agentic work to the right design or implementation skill. Use for unresolved owner/project shape, mixed specialties or explicit low-frequency TaskDAG or DynamicTask requests. Clear tasks use their specialist directly; conversation expression, progress and handoffs use agently-collaboration alongside any task.
---

# Agently

## Choose the owner before choosing the format

Read the whole request, including earlier turns. Identify what the user is asking you to **design, change, or understand**. A short follow-up inherits the ongoing task unless the user changes it.

有旧稿时，结合前文判断这次改的是产品行为还是文字。修订涉及新增能力、改变职责或运行规则，先走[应用设计](../agently-product-design/SKILL.md)。重大功能更新先核现行架构和影响，再定具体做法。仅转写已定内容、改善表达或另作导读，走[写作与解读](../agently-writing-and-editing/SKILL.md)。

- **Product or system design → read [agently-product-design](../agently-product-design/SKILL.md) first.** Use it to turn requirements into a proposed solution, explain a design direction, or review how something should work. This includes early ideas, responsibilities and interactions. Notes describing a desired product are design input. Organizing them into a proposal is design work, even when delivered as text.
- **Editing → [agently-writing-and-editing](../agently-writing-and-editing/SKILL.md)** when the user wants the wording, structure or readability of an existing text improved. A request to edit the language of a design document stays here. Do not infer an editing request from the presence of prose or a general request to organize material.
- **Reading help → [agently-writing-and-editing](../agently-writing-and-editing/SKILL.md)** when the user needs an explanation or comparison of existing material. Investigating how a system actually works or deciding how it should work belongs to the relevant specialist.

交付文稿时，按[成稿用途](../agently-product-design/references/common-review.md#按用途选择结构与标题)区分正式文稿、辅助解读和现场速查。用户提问的句式不决定文稿的体例。

When researching a problem, choosing a direction or planning a comparison,
[check alternatives against the goal](../agently-collaboration/SKILL.md#consider-alternatives-when-they-could-change-the-decision)
alongside the relevant specialist. Keep fixed assignments within scope.

For mixed work, establish the substantive answer before editing its presentation. Respect the requested scope, format and stack. Ask only if the remaining ambiguity would materially change the work. If the writing entry is missing, use [editing](../agently-product-design/references/prose-editing.md) or [reading](../agently-product-design/references/reading-overview.md) directly.

## 交付设计与图稿

先把方案画出来，再据图说明。讨论阶段用草图，深度以支持当前判断为准。
- 界面交互交付一张能对照操作前后界面的图。读者应能在图上找到触发控件，判断哪里改变、什么保留。
- 重大功能更新（含旧方案实质修订）先画架构图，展示如何接入现有产品，再展开流程。用户需要操作时，从进入新功能前的界面画起。单纯概念问答按需配图。

**凡是设计、讲解或审核流程，都交付流程图**，简单流程也一样。选择技术指导和画图可以同时进行。

绘图时先单独读[画板指导](../agently-product-design/references/diagram-and-board.md)。在工作区生成 SVG，渲染并打开检查，把确认过的图嵌入本次回复。也可以用宿主原生图形。只有用户明确指定才用 Mermaid 或字符图。

## Route by Owner

- For slow APIs or background services, even code-only requests, use
  [performance guidance](../agently-product-design/references/performance-guidance.md).
- Use `agently-agentic-design` to decide or audit model/Host responsibilities,
  information passing between requests, or how to evaluate a model system.
  Trace dependencies and concurrent result collection before presenting that design.
  When the responsibility is already clear, go directly to the mechanism below.
  For audits and tuning, restore actual flow and handoffs, then pair with
  `agently-request` for separate Prompt tables by dependency and readability.
  No explicit review wording needed. Skip this for unrelated mechanical changes.
- One request family, provider, prompt, schema, LongContent, auto_continue, TTS/STT,
  result reuse, memory, embeddings or retrieval → `agently-request`.
- AgentExecution plugins, policies, Actions, Shell, MCP, resources, files, storage,
  service exposure, inspecting logs or RuntimeEvents → `agently-runtime`.
- Process-local lifetime, sync/async bridge, settlement, handles, replay channels or
  listeners → `agently-stage`. Application-controlled steps, concurrency, approval,
  retries, wait/resume or restart → `agently-triggerflow`.
- Existing LangChain, LangGraph, LlamaIndex, CrewAI or similar system to migrate
  → `agently-migration`. Only explicit submitted or generated acyclic graph data
  stays here for TaskDAG / DynamicTask.
- Apply [collaboration](../agently-collaboration/SKILL.md) alongside work for
  communication and handoffs. Use the host fallback if absent. Specialists own
  acceptance: traces establish events, walkthroughs establish user experience.

## Workflow

For model systems, identify inputs, outputs, effects, evidence and lifetime.
Map dependencies before serializing work. Assign semantic decisions to the model,
validation, joins, arithmetic, authorization and effects to the Host. For each
stage, field and event identify a real consumer and invariant. Prefer native
owners and async calls inside async boundaries. Report unsupported invariants
without hiding them behind a pass-through facade or case-specific glue.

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
