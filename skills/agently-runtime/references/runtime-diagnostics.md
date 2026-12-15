# Runtime diagnostics

Start with the project's existing logs and built-in debug output. For a specific
run, correlate available RuntimeEvents by run, request and attempt. If evidence
is missing, identify the exact gap before suggesting additional instrumentation.
Keep sensitive inputs out of shared logs. For comparisons and reviewer feedback,
see [Evidence review](evidence-review.md).

## Local Console Profiles

Keep the built-in console and complete observation surfaces distinct:

- `debug=True` is exactly the `simple` profile. It shows a readable Prompt,
  compact provider/model request summary, one useful response or AgentTask
  progress stream, Action purpose/target/result previews, semantic phases,
  warnings, and terminal state. It does not expand provider request JSON.
  Every successful model response retains at least one complete console
  projection: its complete rendered stream, or its complete authoritative
  materialized result when no full stream was rendered. Diagnostic and Action
  previews may remain bounded.
- `debug="detail"` is a selected high-information diagnostic view. It adds the
  full readable Prompt, sanitized provider request JSON, attempt/validation/
  telemetry facts, full Action details, selected route/stage metadata, and
  final materialization.
- Neither profile means every RuntimeEvent. Compatibility aliases,
  `runtime.progress.*` mirrors, heartbeats, nested structured-field leaves, and
  already displayed character projections are suppressed only in the console.
  Use EventCenter hooks for event-level observation. Verify persistence and
  retention before relying on historical events.
- In both profiles, the normalized `model.streaming` event owns direct response
  characters so they remain before `model.completed`; delayed AgentExecution
  projections of the same characters stay available to observation consumers
  but do not repeat or reopen the console stream after Done.
- Overlapping ModelRequests keep their execution concurrency. ConsoleSink gives
  the first response that emits a delta the foreground display, emits one
  background notice for each later response, keeps only a bounded
  response-local presentation buffer, and promotes responses in first-delta
  FIFO order. A queued response that is still running loads its buffer and
  continues live; one that already completed prints its final materialized
  result. If the replay buffer overflows, ConsoleSink does not present the
  partial replay as complete; it waits and prints the complete authoritative
  terminal result instead. While a foreground stream is active, ordinary
  Prompt, provider request, process, and successful lifecycle diagnostics use
  a separate bounded console-only queue and appear under a labeled deferred
  section after every FIFO response display finishes. Only the compact
  background notice normally interrupts response text; warnings, failures,
  cancellation, blocked/unhealthy, interrupt, and approval-required events
  remain immediate. This display policy never blocks, throttles, cancels,
  retries, serializes, or reorders ModelRequest, AgentExecution, or EventCenter
  events.
- Both profiles expose the `execution_resource.*` environment self-check,
  selected provider, authorized image preparation progress, readiness, and
  actionable failure. Simple mode uses human-readable environment/image stages
  and compact translated Docker layer lines, without exposing internal
  `provider=`/`phase=` fields. Detail leads with the same explanation and then
  shows the bounded sanitized payload under `Diagnostics`.

Agent-scoped debug settings apply across the complete AgentExecution lifecycle;
do not require a duplicate global setting. Debug output remains diagnostic and
does not replace the public `type="delta"` business/process stream.

## Runtime events and telemetry

Model request RuntimeEvents may include `payload.model_request_telemetry` on
`model.request_started`, `model.requesting`, `model.status`, `model.completed`, `model.meta`,
`model.request_failed`, and `model.requester.error`. Treat it as compact
diagnostic material for local logs: response id, attempt index, run
ids, provider/model, request URL, duration, raw usage, normalized/estimated
`usage_summary`, side-channel, and normalized error facts. When provider usage
is unavailable, display token counts as unknown (for example `NaN`) and use
estimated input/output character lengths only as diagnostics. When aggregating
usage, count each model request once within the selected run branch. Terminal
`model.status` events may carry
estimated input/output character lengths without exposing the raw request
payload. Do not feed telemetry back into route selection, retries, budget caps,
verifier judgment, quality scoring, planner context, or prompts.

Provider reasoning observations use high-frequency `model.reasoning.delta` and
terminal `model.reasoning.completed`. Mark absent provider observations as unavailable.
`usage_summary.provider.reasoning_tokens` is nullable, displayed
and aggregated independently, and must come from explicit provider usage such
as completion/output token details or an equivalent thinking-token field. Never
estimate it from text or add it again to provider output/completion/total values.

`model.status` is a compact attempt-outcome observation. A `failed` payload
with `retry=True` means partial stream output was replaced; `cancelled` is
distinct from a provider failure. Keep retry and execution decisions with the
execution owner.
Each attempt outcome should contribute at most one `model.status`; a terminal
provider error should contribute one `model.requester.error`. Event publication
must not rethrow into AttemptRunner or create a duplicate outcome. Provider
status/detail stays in the error message, while structured
`model.requester.error.payload.request_data` remains protected cold evidence
that may contain sensitive prompt data.

Plain `delta` consumers receive a standalone `"<$retry>{reason}</$retry>"`
chunk at the same replay boundary. Consumers of structured RuntimeEvents should
clear replaced partial text on the retry signal in `model.status` without
depending on a text-stream marker. Artifact or UI
consumers that intentionally choose plain delta for freeform document bodies
must handle the marker at the consumption boundary instead of forcing those
bodies through `.output()` only to obtain instant fields.

AgentExecution projects process stream items to `agent_execution.stream`
RuntimeEvents. Flat AgentTask iterations and TaskBoard card/tick progress
remain AgentExecution-owned execution facts. Correlate them through run
lineage and payload fields such as
`execution_id`, `path`, `task_id`, `execution_strategy`, and
`effective_execution_strategy`.
The terminal result stream item and terminal lifecycle event carry the same
bounded projection. Do not reconstruct the full business result from
those events; resolve `terminal_retained_refs` when durable content is needed.
Optional diagnostics such as `action_artifact_release` are additive payload
fields and should remain fail-open for older consumers.
Programmatic Action planning may add
`action.plan_ready.payload.decision.planning_observation`; settled outer Action
records may add `meta.programmatic_observation`. Treat their primitive size,
count, outcome, and peak-active fields as observation-only accounting. Do not
turn them into route, retry, policy, budget, or acceptance controls, and do not
require older consumers to know every additive field. Display missing
provider facts as unavailable, not zero.
Cancellation is a distinct `agent_execution.cancelled` terminal event. Treat it
as an additive terminal type, keep the payload fail-open, and do not collapse it
into `agent_execution.failed`; its bounded close snapshot reports cancellation,
while TaskWorkspace terminal file cleanup remains an internal file-owner concern.

AgentTask action observations may appear as `agent_task.action.started`,
`agent_task.action.completed`, and `agent_task.action.failed`. Render them
as factual action timeline records grouped by iteration when
metadata is present. Recovered `success` or `partial_success` Action records
project as completed observations; failed observations are reserved for failed,
blocked, timed-out, or unrecovered error records. They are not route decisions,
verifier results, quality scores, semantic relevance judgments, budget gates,
or completion acceptance.

Required Skill lifecycle observations may appear as
`skills.revisions.bound` and `skills.context.bound`. Treat them as distinct
revision-availability and concrete ModelRequest-consumption facts.
`skills.context.bound.request_id` is
the actual ModelRequest response identity, not a synthetic phase or child
execution id; overrides and non-model child routes emit no consumption record.
Correlate their host-issued ids, phases, bounded allocation, and diagnostic
refs. Do not infer authorization, Action
success, planner capability, or task acceptance from them. Revision binding
alone must not be rendered as context consumption.
