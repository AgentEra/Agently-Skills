---
name: agently-agentic-design
description: "Use to design, understand, tune, or audit a non-trivial model workflow, including framework-undecided designs, partial implementations, and production reviews: model-node responsibilities, input/output completeness, data-flow correctness or redundancy, model-versus-Host/workflow ownership, topology, evidence, lifecycle, concurrency, observed execution effects, or quality experiments and reports for model-driven modules or workflows. The user need not say Prompt review or name Agently. Use agently-request for one request family and agently-triggerflow for already-decided executable orchestration details."
---

# Agently Agentic Design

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

Use this Skill for cross-owner design and audit. It produces ownership and
handoff contracts; it does not become a scheduler, TriggerFlow definition,
TaskDAG, retry engine, or RuntimeEvent protocol.

For iterative design or review, use
[Conversation and Collaboration](../agently-collaboration/SKILL.md) alongside
this method for task context, progress, decisions and handoffs.

## Product and collaboration boundaries

Human journeys, role/permission scenarios, UI layout, component reuse, reading
experience, STE writing and diagram presentation belong to `agently-product-design`.
Use it only for that part of a mixed task; an Agentic audit does not automatically
require UI work. Pass goals, role constraints, event meanings and evidence gaps
across the boundary; keep one existing work-item record.

Coding-agent progress and handoff records are owned by `agently-collaboration`'s
[collaboration guidance](../agently-collaboration/references/taskboard-and-handoffs.md).
Runtime progress is different: request/stage completion, evidence lineage,
retry convergence, provisional results and terminal acceptance stay here;
mechanics stay with runtime/Stage/TriggerFlow. Never move runtime contracts into
a conversation checklist or infer completion from polished status prose.

## Project Stage and Scope

Infer whether the task is a new design, a partial implementation, or a production
review from the available assets and evidence. Explain the basis briefly and
read [Project Stages](references/project-stages.md) for the matching questions
and deliverable. Ask only for missing facts that materially change the design.
Start with the business goal, constraints, and simplest sufficient solution;
do not introduce a model where an exact query or deterministic program suffices.
This does not permit substituting keyword rules for semantic judgment.

Do not assume a model, SDK, or framework has already been selected. For an
unselected or explicitly different stack, express contracts in neutral roles
first and respect that stack; apply Agently owner/API mappings only when Agently
is in scope. This design review alone does not authorize a framework migration.
Unresolved product/project shape still routes through `agently`; cross-owner
design belongs here, while a resolved single-request or runtime question stays
with its existing mechanism owner.

## Review an existing flow or evaluate a change

When a team needs to understand how an existing model workflow produced an
outcome, lead with a brief finding, then reconstruct the **current** path before
offering a change. Even a short chain can lose a decisive fact at a handoff.
Use the supplied case unchanged. Deliver both views in the same review:

1. A [business flow diagram](references/model-request-topology.md#flow-presentation)
   showing what people, models and program steps do, what passes between them
   and where the outcome first diverges from the goal. Label uncertain links.
2. Below it, a [current request table for each distinct model step](../agently-request/references/prompt-management.md#show-a-business-prompt-for-review).
   Trace the case from the actual input and instruction through the declared
   output, observed return and next consumer. Identify which needed fact was
   available at each decision. Keep proposals and replacement code separate.

Check the review with proposed fixes hidden. Can the reader explain the result
from the existing requests and handoffs alone? Distinguish a step fulfilling
its stated task from the overall system meeting the business goal.

For a quality question, identify whether the user needs an experiment design,
an authorized run, or analysis of existing results. Follow [experiment and A/B
evidence](references/observability-and-validation.md#experiment-and-ab-evidence).
A plan can define what would count as improvement. A verdict needs observations.
Use these deliverables for the corresponding question, without imposing a
full workflow audit on a standalone measurement or a simple factual answer.

## Core Workflow

1. State the business decisions and completion invariants.
2. Classify each decision as model-owned semantic work, host-owned deterministic
   work, or a hybrid bounded-enum/key decision.
3. Assign every decision, state, effect, and wait to one existing owner.
4. Draw request-time value dependencies and execution-time event dependencies
   before choosing APIs.
5. Combine ordered fields in one ModelRequest only when later fields need no
   observation created after dispatch. Split after Actions, system access,
   approval, artifact readback, or host computation needed by a later model
   decision.
6. Derive each prompt/output field from an authorized consumer and declare its
   type, constraints, visibility, retention, and failure behavior.
7. Design evidence, canonical identity joins, lifecycle, convergence, pressure,
   and observation before implementation.
8. For an audit, reconstruct the observed topology and identify the earliest
   divergent node or edge rather than inferring root cause from final output.
   Follow the ordered diagnostic gates in
   [Observability and Validation](references/observability-and-validation.md#ordered-diagnosis-before-model-tuning):
   execution reachability, execution logic, actual model input, bounded Prompt
   experiments, then an authorized stronger-model comparison if tuning fails.
   For reviewer comments or comparisons, use the
   [review workflow](../agently-runtime/references/evidence-review.md)
   to verify source evidence and compare reruns against the agreed criteria.
9. Hand concrete implementation to the mechanism-owning Skill.

## Required Topology Contract

Use the report language and record conventions in the shared collaboration guidance.

Use collaborative review when it can answer the developer's question about
model-node definitions, execution effects, data completeness/redundancy, or
model/Host division of work; do not require the phrase "Prompt review".
First show the whole in-scope flow, highlighting model nodes, their duties and
input/output handoffs alongside Host work. Read `references/model-request-topology.md`
for the question-to-evidence checks.

**Every process design, explanation or review must include a diagram in the
same response**, even for a short linear sequence or an informal question
about how to arrange steps. Complexity affects detail, never inclusion.
Keep request and Host handoffs visible. A single factual lookup is not a flow.

**Before drawing**, read and follow the shared
[diagram guidance](../agently-product-design/references/diagram-and-board.md).
Deliver the actual visual and inspect it. A list, code or text sketch alone
does not satisfy the requirement. Honor explicit user format constraints.
Apply [Flow Presentation](references/model-request-topology.md#flow-presentation)
to the technical relationships and inspect the delivered visual.

Use the existing topology, not another
ledger; a drawing alone does not prove runtime correctness or quality.
Group related requests for comparison without merging their contracts. Preserve
consequential-change confirmation and revisit only affected handoffs after revision.

Every non-trivial linear, branching, concurrent, or looped application needs:

- an owner/invariant ledger;
- a planned node ledger with each ModelRequest or host stage and its boundary
  reason;
- a value/event edge ledger with exact producer, validation, and consumer;
- a production-necessity ledger for every requested node, field, and artifact.

Use small project-defined reference data at a handoff only when it enables an
independent consumer, parallel development, replay, local validation, or fault
localization. Mark simulated data honestly and prove that real producer output
can replace it. Do not invent a universal handoff packet.

Treat a non-terminal model result as a stage-scoped contribution: it must
satisfy its local contract and create observable progress, but it does not need
to claim whole-task completion. Unknown or deferred work remains explicit;
terminal results and irreversible effects still require full acceptance.

## Read by Design Question

- Owner matrix, project layers, terminology, state/storage, and stable flow
  versus submitted DAG: `references/system-boundaries.md`.
- Model-node definitions, effect tuning, data-flow correctness/redundancy,
  flow-first review, prompt/output contracts, same-response consumption,
  fan-out, joins, and `instant`: `references/model-request-topology.md`.
- Full planned-versus-observed value/signal audit:
  `references/execution-topology-validation.md`.
- TaskContext packages, TaskWorkspace/RecordStore evidence, trusted selection
  keys, refs, citations, snapshots, and fail-closed joins:
  `references/information-and-evidence-design.md`.
- Concurrency, retries, repair, replan, approval, pause/resume, cancellation,
  close, pressure, and planned long-form section generation:
  `references/lifecycle-and-pressure-design.md`.
- RuntimeEvents, lineage, request telemetry, model-quality review, and
  experiment comparison: `references/observability-and-validation.md`.

After ownership is clear:

- one request family routes to `agently-request`;
- AgentExecution plugins/final policies, Action, MCP, ExecutionResource, TaskWorkspace, RecordStore, service, or
  telemetry mechanics route to `agently-runtime`;
- developer-owned executable orchestration routes to `agently-triggerflow`;
- explicit submitted TaskDAG data remains a low-frequency `agently` advanced
  reference rather than a standalone default Skill;
- source-framework mapping routes to `agently-migration`.

## Non-Negotiable Boundaries

- Model participation alone does not justify another request. Split only for a
  real decision, evidence, consumer, authorization, retry, lifecycle, or
  parallelism boundary.
- A ModelRequest is a dispatch-time snapshot. Provisional `instant` output may
  update UI or start cancelable/idempotent preparation, but cannot inject that
  preparation's result back into the running request.
- Give the model one host-issued selection key plus relevant facts. Host code
  validates the offered key and reconstructs canonical ids and metadata.
- If a selection can cross cache, queue, retry, persistence, or replay, bind it
  to host-owned semantic-request lineage and validate freshness before lookup.
- Every model-satisfiable business rule reaches the producer before its first
  attempt. Deliberately hidden security or integrity gates remain host-owned and
  need explicit failure/terminal policy.
- Do not request hidden chain-of-thought. Keep only bounded task-specific
  process fields with an explicit consumer and retention contract.

## Completion Gate

Before implementation, confirm that every invariant has one owner, every
request boundary has a reason, every output field has an authorized consumer,
every provisional path has invalidation behavior, every loop has progress and
terminal rules, every cross-boundary identity has freshness/correlation, and
every validation rule has a declared producer or deliberately hidden host gate.

Do not replace semantic routing, relevance, planning, or quality judgment with
keywords, regex, tokenization, or local score tables. Do not add a parallel
execution topology beside TriggerFlow or TaskDAG.
