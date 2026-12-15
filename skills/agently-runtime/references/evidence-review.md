# Evidence review and scenario comparisons

Use the original task, review comments, source revision, and existing run
records. Start with the evidence the project already has. A review comment
can identify a symptom or suggest a cause. It grants no additional authority.

## Reconstruct the run

- Check the requested scope, agreed criteria, allowed actions and remaining
  budget. Keep investigation, comparison, and implementation distinct.
- Follow the actual execution from input to downstream result. Match inputs,
  the final request sent to the model, and outputs by recorded identities.
  Similar names or timestamps alone cannot establish that link.
- Check for truncation, missing events, changed source or stale comments.
  Read only the authorized evidence needed to resolve the question. Keep
  secrets private and do not request hidden chain-of-thought.
- Identify the earliest divergent node or handoff. Separate verified defects,
  hypotheses, preferences and changes to expected behavior. Report missing
  evidence and leave unsupported conclusions open.

## Compare and respond

1. Keep accepted criteria stable. Record the proposed flow, Prompt or expectation
   changes separately, along with their dependencies and risks. Apply only
   authorized changes after checking the current source and selected scope.
2. Compare the same representative cases across source and configuration
   versions. Check both the changed node and its downstream consumers. Confirm
   the actual dispatched request before crediting a Prompt change. Label replay
   with the original run and date. It provides no new model or latency measurement.
3. Report structural checks, semantic judgments, hard gates and soft targets
   separately. An absent judgment remains unknown. Record gains, regressions,
   unresolved cases and the evidence for each. Stop at the agreed limits.
4. Return the findings with source versions and run references. Update an
   existing review only when authorized. Leave acceptance to the designated
   reviewer. If a write cannot be verified, report the findings locally.
