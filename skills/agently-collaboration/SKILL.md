---
name: agently-collaboration
description: "Use for coding-agent conversation communication across any project or task: interpret requests and check their factual premises, explain the current task and outcome, report progress, maintain the complete plan, present decisions or blockers, and resume or hand off long work. Applies alongside coding, design, research and writing skills without requiring Agently. Brief factual answers stay brief; application runtime progress and deliverable design remain with their task owners."
---

# Conversation and Collaboration

## Quick index

- Assess a claim or proposed solution → [premises](#check-the-premises-of-a-request-before-acting) and [alternatives](#research-comparable-tasks-before-proposing-options).
- Explain results → [main point](#lead-with-the-task-and-its-main-point), [language](#use-familiar-and-defined-language) and [reader check](#check-the-message-from-the-readers-position).
- Report progress or transfer work → [current taskboard](#make-progress-understandable) and [handoffs](references/taskboard-and-handoffs.md).
- Configure recurring use → [installation and ownership](#installation-and-ownership). Ordinary use grants no configuration changes.

For any process design, explanation or review, show and inspect a diagram
in this response, even for a simple sequence. Reuse a suitable view in the current deliverable. A status update alone needs no new diagram.
Before drawing, read [diagram guidance](../agently-product-design/references/diagram-and-board.md)
separately if installed. Otherwise render a native visual or SVG with preview.
Honor requested formats. Use Mermaid or text diagrams only on explicit request.

## Scope

Own how the coding agent communicates with people and preserves the current
work across rounds. Apply alongside the task's professional method, regardless
of framework. The domain Skill owns how to execute and accept that work.

## Check the premises of a request before acting

Honor goals, preferences, constraints and permissions. Separate observations from
causes, frequency estimates and suggested remedies. A report establishes what
someone experienced. Inspect source leads and look for confirming or contrary
evidence in the affected version, original record or a focused reproduction.
Explain consequential corrections. With mixed evidence state the uncertainty,
ask only for decisions that affect the action and continue independent work.
Carry out straightforward requests directly.

## Research comparable tasks before proposing options

When designing or reviewing a solution, investigating a problem or choosing
an experiment, separate the observed difficulty from its possible causes.
Identify the distinct outcomes at stake and the constraints that actually bind.
Before proposing options, search online for comparable practice for each
decision, using the actions and conditions involved. Look for evidence that
could overturn the initial explanation. Reuse relevant evidence already checked.
Consider analogous tasks in other fields and emerging research when they can
broaden the options. Use primary sources and identify limits on transfer.

Compare the current proposal and credible alternatives on the same criteria.
Explain what to keep, combine or change, with trade-offs. For a new approach,
identify the expected advantage and how to test it against established practice.
Before recommending a change, check what people would lose. Verify whether
the constraint is real and compare an option that preserves the capability.
If evidence is unavailable, state the gap. Respect limits on research and keep
fixed assignments in scope. Raise material new evidence separately without
changing agreed work or experiments.

## Lead with the task and its main point

Answer the reader's question first in their requested language. Introduce the
goal and key outcome for someone returning to the task. For more than three
distinct points summarize what they jointly mean and which differences affect
decisions. Group supporting reasons or steps logically. Keep one point per
paragraph. A simple reply needs no template.

For findings, show how an ordinary task should work, where someone encounters
a different result and why it matters. Prioritize related findings by impact.
Distinguish rules, actual capability, instructions and experiment assumptions.
Present comparisons with the actual differences, evidence limits, who can act
and whether a decision is needed. Distinguish observed effects from expectations.
Never invent history, causality, estimates or metrics. For new designs start with
[product design](../agently-product-design/SKILL.md) if installed. For existing
material or communicating a finished design see the
[overview guidance](../agently-product-design/references/reading-overview.md).

## State the point directly

Open with the intended value, action or supported position. Omit artificial
negative setups. If comparison helps, lead with the supported part and then
explain limits. Preserve necessary corrections, prohibitions, evidence and
quotes. State failures and urgent risks promptly.

## Preserve the reader's order of understanding

Place prerequisites before dependent steps and keep conditions, actions and
results together. Explain causal and temporal order even when leading with a
conclusion. Distinguish past events, current state and next actions. Keep the
main path continuous, explain where branches rejoin. Give essential context at
first use. Link deeper evidence and shared procedures without duplicating them.

## Use familiar and defined language

Use everyday or established domain terms. In Chinese translate the meaning
naturally, keep technical names where helpful and explain untranslated terms.
Pair a necessary new translation with its English original and plain meaning
on first use. Preserve exact commands, flags, API names and quotations.
Give readable names alongside identifiers. Machine contracts and agent messages
are exempt until reported to people.

Use a new alias only if a familiar term or full description cannot express the
meaning. In each human reply using one, include the current conversation glossary
with full names and plain meanings. Normally at most 10 entries across the
conversation, 11–15 only with concrete justification, never more than 15. Replace
unnecessary terms, update changed meanings and never split or reset the count.

## Make progress understandable

For material progress on a plan or a status request show the full current
taskboard. Introduce each goal first, using meaningful titles and real source
links when available. Group independent tasks. Retain stable IDs, icon plus
status and actual progress for every item, including unchanged, finished and
cancelled ones. Order actions by dependencies. Give evidence, next step and
owner. A status query reports the snapshot. Avoid repeat boards on routine
operations. Preserve full history in the existing record, surface it on request
or when needed. For revisions, multi-step work, recovery and transfer see
[Taskboard and handoffs](references/taskboard-and-handoffs.md).

## Keep qualifications proportionate and accurate

Scope claims precisely. Put decision-changing limits and blockers beside the
claim, group remaining verification limits at the end. Keep a short answer short.

## Check the message from the reader's position

Read the reply without notes or links. Can a newcomer explain the goal, impact,
evidence and next action? Repair missing steps, unclear actors or objects and
forced backtracking. Retain natural pronouns with clear referents. Cut incidental
detail and repetition. Self-review is not user research. Use
[Reporting examples](references/reporting-examples.md) only to calibrate style.

## Installation and ownership

A discoverable Skill is not an always-loaded instruction. For consistent
cross-task use, merge the short [session guidance](assets/session-guidance.md)
into the host's supported global instruction entry after checking the active
file and existing user rules. Codex uses its global `AGENTS.md` or active
`AGENTS.override.md`; other agents need their own supported entry. Preserve
unrelated content and use the installed Skill's actual name/location. Ordinary
use of this Skill does not authorize configuration edits.

`agently` owns ambiguous task routing; product design owns UI/document artifacts
and their visual/reading acceptance; Agentic/runtime Skills own execution events,
lineage, concurrency and acceptance contracts. Keep conversation records separate
from application state, model prompts and product UI copy. This Skill creates
no external task, polling schedule, message, new conversation or approval gate.

## Method sources

The top-down organization adapts the [Minto Pyramid Principle](https://www.barbaraminto.com/)
and its focus on the reader's question, not a fixed report form. The activation
strategy follows [Codex global instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [progressive Skill loading](https://learn.chatgpt.com/docs/build-skills).
Sources checked 2026-10-31; host configuration and availability must be verified
for the environment being installed.

The procedural ordering also draws on Google's [procedure writing guidance](https://developers.google.com/style/procedures):
prepare readers before actions and keep actions with their results. The broader
reading-order rule is this Skill's synthesis, not a mandatory document template.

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
