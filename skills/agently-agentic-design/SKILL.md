---
name: agently-agentic-design
description: "Use to design, understand, tune, or audit a non-trivial model workflow, including framework-undecided designs, partial implementations, and production reviews: model-node responsibilities, input/output completeness, data-flow correctness or redundancy, model-versus-Host/workflow ownership, topology, evidence, lifecycle, concurrency, observed execution effects, or quality experiments and reports for model-driven modules or workflows. The user need not say Prompt review or name Agently. Use agently-request for one request family and agently-triggerflow for already-decided executable orchestration details."
---

# Agently Agentic Design

## Quick index

- Designing a model system → [stage and scope](#project-stage-and-scope), then [core workflow](#core-workflow).
- Diagnosing an existing flow → [current requests and handoffs](#review-an-existing-flow-or-evaluate-a-change). Keep observed contracts separate from proposals.
- Planning a test or reporting results → [experiment evidence](references/observability-and-validation.md#experiment-and-ab-evidence).
- Choosing a mechanism or test → [research comparable tasks](../agently-collaboration/SKILL.md#research-comparable-tasks-before-proposing-options) before proposing options. Use [design references](#read-by-design-question) for the specific decision.
- Before delivery check the [completion gate](#completion-gate).

For any process design, explanation or review, show and inspect a diagram
in this response, even for a simple sequence. Keep request and Host handoffs visible. A single factual lookup is not a flow.
Before drawing, read [diagram guidance](../agently-product-design/references/diagram-and-board.md)
separately if installed. Otherwise render a native visual or SVG with preview.
Honor requested formats. Use Mermaid or text diagrams only on explicit request.

## Read by Design Question

- Owner matrix, project layers, terminology, state/storage, and stable flow
  versus submitted DAG: [system-boundaries](references/system-boundaries.md).
- Model-node definitions, effect tuning, data-flow correctness/redundancy,
  flow-first review, prompt/output contracts, same-response consumption,
  fan-out, joins, and `instant`: [model-request-topology](references/model-request-topology.md).
- Full planned-versus-observed value/signal audit:
  [execution-topology-validation](references/execution-topology-validation.md).
- TaskContext packages, TaskWorkspace/RecordStore evidence, trusted selection
  keys, refs, citations, snapshots, and fail-closed joins:
  [information-and-evidence-design](references/information-and-evidence-design.md).
- Concurrency, retries, repair, replan, approval, pause/resume, cancellation,
  close, pressure, and planned long-form section generation:
  [lifecycle-and-pressure-design](references/lifecycle-and-pressure-design.md).
- RuntimeEvents, lineage, request telemetry, model-quality review, and
  experiment comparison: [observability-and-validation](references/observability-and-validation.md).

## Product and collaboration boundaries

Use this for cross-owner contracts. Leave execution to its mechanism owner.
For mixed tasks share goals, role constraints, event meanings and evidence gaps
with `agently-product-design` for journeys, UI, writing or diagrams. Use one work
record and [collaboration guidance](../agently-collaboration/references/taskboard-and-handoffs.md)
for progress, decisions and handoffs. Verify request/stage completion, lineage,
retry convergence, provisional results and terminal acceptance from the system.

## Project Stage and Scope

Use [Project Stages](references/project-stages.md) to distinguish design,
partial implementation and production review by evidence. State the goal,
constraints and simplest sufficient mechanism. Ask only about material gaps.
Use exact queries or deterministic programs for exact work. Reserve semantic
judgment for a model. Respect the chosen stack, use neutral roles when undecided
and apply Agently mappings only when relevant. Review grants no migration
permission. Route unclear product ownership through `agently`.

## Review an existing flow or evaluate a change

For tuning, missing information or unclear responsibilities, first follow
[the existing-flow review](references/flow-review.md) using the unchanged case.
Show the observed business flow and each current request’s actual inputs,
instructions, returns and downstream use. Keep proposed changes separate.
Recheck affected handoffs after authorized changes.

For [quality evaluation](references/observability-and-validation.md#experiment-and-ab-evidence)
distinguish a plan, an authorized run and analysis of recorded results.
Separate the observed outcome from competing explanations. Use comparable
practice to find a test that distinguishes them. Keep the agreed baseline and
identify what observation would distinguish a proposed improvement from it.
Conclusions require observations.
Standalone metrics and factual answers do not need the whole audit.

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

Apply the shared collaboration language and record conventions.

For non-trivial flows reuse the project topology. Record each invariant and
owner, planned node and boundary reason, value/event edge with its producer,
validation and consumer, and why every node, field and artifact is needed.
Verify actual execution and quality independently of the drawing.

Use small project-defined reference data at a handoff only when it enables an
independent consumer, parallel development, replay, local validation, or fault
localization. Mark simulated data honestly and prove that real producer output
can replace it. Do not invent a universal handoff packet.

Treat a non-terminal model result as a stage-scoped contribution: it must
satisfy its local contract and create observable progress, but it does not need
to claim whole-task completion. Unknown or deferred work remains explicit;
terminal results and irreversible effects still require full acceptance.

## Implementation owners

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

Before recommending a change, replay affected tasks against the baseline.
Check which outcomes become harder or impossible and whether the trade-off
is required or avoidable.

Before implementation, confirm that every invariant has one owner, every
request boundary has a reason, every output field has an authorized consumer,
every provisional path has invalidation behavior, every loop has progress and
terminal rules, every cross-boundary identity has freshness/correlation, and
every validation rule has a declared producer or deliberately hidden host gate.

Do not replace semantic routing, relevance, planning, or quality judgment with
keywords, regex, tokenization, or local score tables. Do not add a parallel
execution topology beside TriggerFlow or TaskDAG.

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
