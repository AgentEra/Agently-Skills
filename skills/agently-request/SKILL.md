---
name: agently-request
description: "Use for Agently request-side setup and contracts: model settings, Prompt/input/output design, effect tuning, missing or redundant context, structured output, LongContent, auto_continue, response reuse, streaming, TTS/STT audio, session memory, embeddings, and retrieval within one request family. Use agently-agentic-design for cross-node data flow and model/Host ownership."
---

# Agently Request

## Quick index

- One request or a sequence of dependent steps → [choose the owner](#scope), then check the [request contract](#request-contract).
- Designing, explaining or reviewing a process → read [diagram guidance](../agently-product-design/references/diagram-and-board.md) separately if installed.
  Even for a simple sequence, render, inspect and show an SVG or native diagram in this response.
  Honor the requested format. Use Mermaid or text diagrams only on explicit request. Show the relevant inputs, events and consumers. An isolated parameter definition is not a flow.
- Independent model roles, image modes/direct output, audio task input, say or embed:
  [model-capabilities.md](references/model-capabilities.md); development API, check installed support.
- Independent TTS/STT, Agent audio binding, continuous audio bytes, or output
  blocks: [audio.md](references/audio.md). AudioModelRequest is a separate
  plugin capability, not the text Prompt pipeline.
- Provider, endpoint, environment, settings namespace, or connectivity:
  [model-setup.md](references/model-setup.md).
- Request responsibility, effect tuning, input/output sufficiency or redundancy,
  collaborative review, Prompt config/references, reusable contracts or inheritance:
  [prompt management](references/prompt-management.md) and an optional [worked example](references/prompt-collaboration-example.md).
- Structured output, Pydantic, ensure/validation, streaming formats, or direct
  long-output delivery: [output-control.md](references/output-control.md).
- Reusing one request result as text/data/meta or consuming its streams:
  [model-request-result.md](references/model-request-result.md).
- Session continuity and durable memory:
  [session-memory.md](references/session-memory.md).
- Embeddings, rerank models, RecordStore, ContextSource, retrieval, and grounded
  citations: [knowledge-base.md](references/knowledge-base.md).
- Cross-source progressive disclosure and real-world Skills:
  [context-and-skills.md](../agently/references/context-and-skills.md).

## Scope

Use this Skill when the work can be owned by one ModelRequest family. Use
`agently-triggerflow` when a later semantic step needs a tool result, system
lookup, approval, artifact readback, or host computation produced after the
first request, or when branching, concurrency, retry, or pause/resume must stay
visible in the application lifecycle.

For multi-round Prompt collaboration, use
[Conversation and Collaboration](../agently-collaboration/SKILL.md) for task
context, progress, decisions and handoffs; this Skill owns request execution
and validation.

## Request Contract

- For model duties, execution effects or missing/redundant data, review even
  without an explicit “Prompt review”. Show complex flows and Host handoffs
  first, then related Prompt tables. Group up to three logical nodes ordinarily,
  more if tightly coupled. Confirm consequential changes without per-node gates.
  Separate design findings from measurements. See `references/prompt-management.md`.
  When the answer depends on what passed between requests, first use the
  [existing-flow review](../agently-agentic-design/SKILL.md#review-an-existing-flow-or-evaluate-a-change)
  to reconstruct the handoffs. Keep each current request and observed return
  distinct from the proposed changes. Handle isolated request mechanics here.

- After measured schema/ensure/length failures, consider a shallower model-facing
  projection or coherent request splits with Host reconstruction and unchanged
  final validation. See `references/output-control.md`.
- Keep a one-off fluent request readable as one chain: `.input(...)`,
  `.info(...)`, `.instruct(...)`, `.output(...)`, then its result call. Split
  only for actual reuse, independently owned configuration, or dynamic
  composition.
- Derive general rules and test contrasts. Never encode a fixture, expected
  answer, incident, entity literal or transient environment as a prompt branch.
  Examples may only illustrate stated rules. Keep them collectively shorter
  than the rendered normative instructions.

- Put runtime facts in `input`, authoritative evidence/API/schema material in
  `info`, behavior and transformation rules in `instruct`, and the exact
  downstream-consumed shape in `output`.
- Define each consumed field's type, meaning, requiredness, enum/format/range,
  nullability, and cross-field constraints where applicable.
- Give the model every non-sensitive satisfiable validator rule before the
  first attempt. Deterministic validation remains authoritative; retry feedback
  repairs a declared contract and must not become blind rule discovery.
- Use ModelRequest structured output for prose-derived intent, routing,
  relevance, grading, and acceptance. Host code owns schema/type checks,
  authorization, arithmetic, offered-key membership, and side effects.
- Combine semantic fields in one ordered response only when they share the same
  request-time evidence snapshot and later fields need no post-dispatch fact.
  Streaming cannot inject a tool or host result into an in-flight request.
- Validate schema, offered keys, authorization, and deterministic constraints
  before a real call or side effect.

For VLM requests, prefer
`.image(question=..., file=...|url=...|files=[...]|urls=[...])`
(the model-capabilities development API also accepts a positional file, optional
question and mode, and appends repeated groups). Use
`.attachment(...)` only when the caller owns provider-style mixed content or
exact content ordering.

## Results, Context, and Memory

- In 4.1.4.8, `.auto_continue()` is a conditional output-delivery setting;
  `.ensure_long_output()` remains its compatibility alias. Neither selects an
  Execution mode. `LongContent` declarations select proactive long-form
  production. Read [output-control.md](references/output-control.md) for
  plain-text and structured-string support, completion evidence and limits.
- Direct ModelRequest calls return `ModelRequestResult`; Agent quick chains
  return `AgentExecutionResult`. Reuse the same result facade for text, parsed
  data, metadata, and streams instead of issuing the request again.
- When no consumer needs progress, await the final getter directly. Treat
  `instant` fields as provisional UI or cancelable/idempotent preparation and
  reconcile them against the final validated result.
- Session memory is not workflow state. `SessionMemory` owns extraction and
  compression policy; `RecordStore` owns durable records and retrieval;
  TriggerFlow execution state owns workflow progression.
- Keep raw retrieval records cold. Give the model bounded task-relevant facts
  and one host-issued key per candidate, then validate and reconstruct canonical
  identities in host code.
- For retrieval-backed answers, offer trusted `ref_id` values, require
  `[[ref:<ref_id>]]`, and resolve approved source cards/links host-side.

## Avoid

- Handwritten provider HTTP, prompt templating, JSON repair, or retry loops
  before checking Agently settings and output contracts.
- Splitting one-use prompts for cosmetic brevity or repeating calls for other
  views of the same result.
- Using retrieved records, memory, provisional fields or model prose as proof
  of authorization or completed effects.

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
