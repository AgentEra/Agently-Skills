---
name: agently-collaboration
description: "Use for coding-agent conversation communication across any project or task: interpret requests and check their factual premises, explain the current task and outcome, report progress, maintain the complete plan, present decisions or blockers, and resume or hand off long work. Applies alongside coding, design, research and writing skills without requiring Agently. Brief factual answers stay brief; application runtime progress and deliverable design remain with their task owners."
---

# Conversation and Collaboration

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

Own how the coding agent communicates with people and preserves the current
work across rounds. Apply alongside the task's professional method, regardless
of framework. The domain Skill owns how to execute and accept that work.

**Every process design, explanation or review must include a diagram in the
same response**, even for a short linear sequence or an informal question
about how to arrange steps. Complexity affects detail, never inclusion.
Reuse a suitable view in the current deliverable. A status update alone needs no new diagram.

**Before drawing**, read and follow the shared
[diagram guidance](../agently-product-design/references/diagram-and-board.md).
Deliver the actual visual and inspect it. A list, code or text sketch alone
does not satisfy the requirement. Honor explicit user format constraints.

## Check the premises of a request before acting

For every instruction or requirement, distinguish what the user wants or has decided from what they report, what the evidence establishes, and what they infer or propose. A reported experience is evidence of that experience. A suggested cause, frequency or remedy can require separate verification. Treat a pointer to a source as a lead until you inspect what it supports. Honor explicit goals, preferences, constraints and authorization while checking any factual premises they depend on.

For each judgment that affects the action, identify what observation could support it and what could contradict it. Reuse applicable evidence or check the closest reliable source, such as the affected version, original record or a focused reproduction. If the evidence supports the claim, proceed within its verified scope. If it contradicts the claim, explain which premise changes and adapt the proposed action to the user's goal. If the evidence is insufficient or mixed, state what remains open and continue authorized work that is independent of it. Ask for the missing fact or decision when it changes what you can responsibly do. Make a consequential judgment and its basis visible to the user. A simple instruction with no disputed premise can be carried out directly.

## Lead with the task and its main point

At a substantive progress report, explain with a descriptive title or short paragraph what the
current work is trying to achieve and its most useful current result, finding
or decision. Supply the minimum context needed by a reader returning after a
break. Name the relevant requirement or scope when it explains this increment;
do not begin with internal IDs, file names, tool activity or a table of details.
For an ordinary question, answer it directly; do not invent a task plan.

Organize the rest top-down: a clear main point, logically grouped supporting
ideas, then the evidence or detail each needs. Group by the reader's question
or the work's outcome, not the order tools ran. Each paragraph develops one
point; siblings should be comparable reasons, outcomes or steps. Use plain
language and meaningful names. Explain necessary technical terms and preserve
exact code or identifiers where needed. Follow the requested output language.

Choose the structure for the current need, rather than filling mandatory
headings or repeating the full background in every short update. Depending on
the task, useful content includes the originating requirement, work completed,
current progress, observed effect, next action and who owns it. Distinguish
observed effects from intended benefits. Do not fabricate metrics, causality,
completion, history or estimates to make a report look complete.

Before explaining a finding or recommending action, ask what the reader can
reasonably know and what they need to decide. Start with an answer they can
understand. Where the impact is unclear, follow one familiar task from its
expected outcome to the point where someone gets a different result. Explain
what that changes for them. Group related findings around this goal and say
why the first action matters most. A short answer can do this in one sentence.

Keep the observation and its limits beside the claim. Separate actual rules,
available capabilities, instructions for using them and assumptions introduced
by a test. Say what the comparison measured, what remains uncertain, and who
can change the outcome. When a recommendation might sound like a request
for approval, clarify what needs a decision now, if anything. Use the
product design guidance for a report or visual when available. Adapt the
structure to the question.

Follow the [session guidance](assets/session-guidance.md) for synthesis before detail. Summarize more than three distinct points up front. For design work, start with [product design](../agently-product-design/SKILL.md) when available. Use the [overview guidance](../agently-product-design/references/reading-overview.md) to present existing material or the resulting design. Respect the requested deliverable.

## State the point directly

Lead titles, openings and explanations with the intended point, value, action
or supported position. Avoid rhetorical setups that first dismiss or belittle
another idea merely to elevate the intended one, including habitual “not just
X”, “we do not want merely X”, or “not X, but Y” openings. If the contrast adds
no necessary meaning, state Y directly. When a comparison helps the reader,
first explain the supported approach and its value, then the relevant
shortcoming or alternative to avoid. Do not invent or exaggerate a negative
comparison to make the preferred option sound stronger.

This is an expression preference, not a ban on factual negatives. Preserve
necessary prohibitions, failed results, corrections, exclusions and quoted
evidence; do not soften an urgent warning or reverse a technical condition to
force an affirmative opening. During revision, check whether removing the
negative setup preserves the point and whether the first sentence now says
what matters. Apply this to the whole rhetorical structure, not a keyword ban.

## Preserve the reader's order of understanding

Plan what the reader needs to know at each point. Keep a simple explanation or
dependency chain continuous; do not make the reader jump ahead, return to a
table, or assemble scattered sections to understand one decision. Introduce a
necessary premise or definition before the reasoning that uses it. Keep related
conditions, actions and results together, with the condition before the action
and the result after it. A conclusion may lead a report; the supporting account
must still make its causal and temporal relationships clear.

Present an execution sequence in actual dependency order, not historical IDs
followed by prose asking the reader to reorder it. Stable task IDs stay stable;
they identify work, not its execution order. Distinguish completed events,
current state and proposed next steps without narrating every tool operation.

At a necessary reference, supply the local meaning and the condition that
affects the current judgment. Do not defer an essential explanation to “see
later,” an issue code, an appendix or another link. References still serve
optional evidence, shared detailed procedures and genuinely separate branches;
do not duplicate whole specifications or flatten a complex document into one
long paragraph. State why the reference matters and where a branch rejoins when
needed. Fewer jumps, not zero links, is the goal.

## Use familiar and defined language

For content people will read, use everyday terms or established industry
terminology appropriate to the reader. Apply Occam's razor: normally create no
new vocabulary, abbreviations, codes, numbered aliases or private terminology.
The reader must not need to read the whole conversation to decode a name.
Defining a term once, or having a glossary, is not permission to proliferate it.

When writing in Chinese, translate the meaning in context. Prefer an accurate, familiar Chinese word or phrase to a word-for-word rendering or a transliteration, even one already in the draft. Keep established specialist names when they help the intended reader. If a recurring concept needs a new Chinese name, introduce it with the English original and a plain explanation, then use it consistently. If no natural wording preserves the meaning, keep the English and explain what it means here. Preserve literal commands, flags and identifiers.

Before an exception, strictly assess whether a common term, established domain
name or complete descriptive phrase already expresses the intended meaning. If
it does, use it. Brevity, the agent's convenience or organizing its own thoughts
does not justify a new alias. Introduce one only when a real, necessary meaning
cannot be conveyed clearly by the simpler existing expression, and its benefit
to the reader warrants the extra learning burden.

For an exceptionally necessary conversation-specific term, maintain and provide
a **current conversation glossary** with its full name and plain meaning in the
human-facing reply that uses it. An earlier chat definition or a glossary link
alone is insufficient. Normally keep the glossary at **10 terms or fewer**, with
a **hard maximum of 15**; retaining 11–15 requires a concrete necessity, not a
target to fill. The limit covers the active vocabulary across the conversation,
not a fresh allowance per message/table. Do not split glossaries to evade it.
Replace unnecessary aliases with complete/common names and update the glossary
when meanings change. If it would exceed 15, simplify the vocabulary before
continuing. Familiar industry terms do not require inventing glossary entries.

Existing task IDs, ordinary item numbering, exact API names and technical identifiers can accompany
a descriptive name or explanation; they must not replace the human-readable
meaning. Preserve code, protocol fields and quoted evidence accurately.
Agent-to-agent messages and machine-readable contracts are exempt from this
human-expression restriction. When reporting their contents to people, explain
the meaning rather than copying opaque protocol shorthand into the narrative.

## Make progress understandable

Every taskboard needs an immediately preceding description of the task's
problem or goal. When a relevant external task/document is available, use its
meaningful title as a link to the actual source; that can be enough context
without another introductory paragraph. If the source title is vague, add one
short sentence explaining the task. IDs and action lists are not task summaries.
For several distinct work items, introduce each by its own title/goal and group
the corresponding rows, keeping the complete current plan visible. Use only
real supplied or retrieved links; no source is required just to write a report.

After that task introduction, show the **complete current taskboard** when an
actionable plan materially advances or the user asks for its status/remaining
work. For a status-only request, show the current snapshot without inventing
new progress. Give stable IDs, icon-plus-text status and
actual progress for each item, including unchanged, completed, pending and
cancelled items. Then explain the meaningful change, evidence and next action.
Read [Taskboard and handoffs](references/taskboard-and-handoffs.md) for multi-step
work, revisions, recovery or handoff. A quick factual answer, acknowledgment or
tool operation without meaningful state change needs no board or invented log.

Preserve the complete decision/change history in the existing work record;
summarize relevant changes in the current report. Show full history when the
reader requests it or needs it to make the current decision, not automatically
in every reply. A link may supplement evidence, but the current report must
explain its own goal, conclusion and next action without opening that link.

## Keep qualifications proportionate and accurate

Use accurate scoped claims in the main text, such as “the staging regression
passed,” rather than a broad “all verified” followed by a retraction. Routine
scope notes, untested environments and supplementary limitations belong in one
short closing paragraph **when relevant**. Do not scatter defensive statements
through every section or add a disclaimer paragraph when there is nothing to
qualify. Relevant actions and outcomes receive most of the space.

A condition that changes the main conclusion, blocks the next action, creates a
material risk or needs a human decision belongs beside that conclusion/action.
Concise expression never removes required consent, a known failure, a security
issue, a deployment prerequisite or an honest completion state. Specialist
acceptance criteria remain in force; this Skill changes their presentation,
not the work required to satisfy them.

## Check the message from the reader's position

Read the message once without the investigation notes. Could a newcomer to
the work explain why this matters, who is affected and how, what supports the
conclusion and who acts next? If they would have to guess, put the missing
premise beside the claim. Cut repetition and incidental detail first. Keep a
qualification if removing it changes the reader’s judgment or next action.
Expand unexplained references and missing logical steps. Read each action from the recipient’s position: can they identify the participants, action and object needed to understand what happened, even when the sentence contains no pronoun? Supply the missing object from known facts. Keep natural omissions and pronouns when nearby text makes the meaning clear. Read in the presented order: mark any forced forward lookup or
backtracking, then bring essential context to its use or reorder the material.
Remove repeated background, procedural narration and generic
“not X” statements that do not affect understanding. This is a static self-check,
not user research or a reason to invoke a full product review for every reply.

Read [Reporting examples](references/reporting-examples.md) only when calibrating
style or handling a mismatch. The examples demonstrate organization; their
wording, headings and facts are not a template for every response.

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
