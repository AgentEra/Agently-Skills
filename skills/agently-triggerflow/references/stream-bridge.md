# Structured Stream Bridge

Use this pattern when a model step emits structured partial updates and the UI or downstream consumer should receive stable business events instead of raw parser paths.

## When To Use It

- the model already returns structured output and you want progressive UI updates
- the frontend should render blocks such as `summary_ready`, `judge_item_ready`, or `report_section_ready`
- a TriggerFlow step should translate model parser events into workflow-owned stream items

## Core Rule

Do not couple the UI directly to raw `instant` paths such as `judge_items[0].comment` or `meta.risk_flags[1]`.

Instead:

1. consume model-side `instant` or `streaming_parse`
2. accumulate partial state in the workflow step
3. detect when a business block is complete enough to emit
4. call `async_put_into_stream(...)` with a stable workflow event
5. close the execution with `async_close()` so the runtime stream receives its stop signal

## From field updates to business events

Use the [runnable stream bridge](../examples/stream_bridge.py) as the
implementation reference. The caller supplies the material, criteria and
allowed identifiers. The model evaluates the material. The host checks
coverage, identity and value constraints without prescribing the judgment.

For a list of structured results, wait for the complete item at its canonical
path. The presence of all field names does not establish that their values
are complete. Emit a provisional event for each eligible item using its stable
identity. Reconcile the preview with the validated result from the same
request, including replacements and omissions. Consumers should be able to
handle an accepted result even when no preview was available.

## Recommended Event Shape

Prefer stream items that describe business readiness, not parser mechanics:

- `summary_ready`
- `judge_item_ready`
- `annotation_ready`
- `report_ready`
- `warning`

Avoid exposing:

- raw parser paths
- low-level partial tokens that the UI cannot interpret
- unstable field names that may change when the prompt contract evolves

## Placement Rule

- model contract stays in prompt config or output control
- path-to-state accumulation stays inside the workflow step or a small workflow-owned helper
- UI event naming belongs to TriggerFlow, because the workflow owns the delivery contract
- stream shutdown belongs to execution close, not to ad hoc UI timeout logic

The current local transport gives each runtime-stream reader an independent,
ordered replay cursor. Treat that as process-local delivery only: it is not
durable replay, backpressure, acknowledgement, or exactly-once delivery.

## Validation Rule

A good bridge layer lets you change the model schema details without forcing the frontend to rewrite its event consumer, as long as the business event contract stays the same.

Vary the input while keeping the event contract fixed. Check that the
consumer handles partial input, repeated delivery and final reconciliation
without relying on a particular score, wording or arrival order.

## Provisional Downstream Fan-Out

The same bridge can start independent work before the full model result exists,
but only with a start/cache/reconcile contract:

1. require a complete canonical `instant` item;
2. compute a host-owned key from its task-relevant payload;
3. call `await data.async_emit_nowait(...)` once for that key and continue the
   stream loop;
4. let the TriggerFlow execution own concurrency, close, and task draining;
5. read final validated data from the same result;
6. reuse matching work, emit missing accepted items, and cancel or discard
   provisional extras before the final join.

Do not await each retrieval inline in the model stream loop, and do not use a
partial string delta as an external request. Repeated deltas, provider replay,
and validation replacement attempts must converge on the same host key rather
than repeat work. Only read-only or otherwise idempotent/cancelable preparation
may start provisionally. See
[`../examples/instant_retrieval_overlap.py`](../examples/instant_retrieval_overlap.py).
