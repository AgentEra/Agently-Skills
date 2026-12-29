# Review an existing model flow

For questions about existing model duties, tuning, data loss, redundancy or
Host boundaries, use the unchanged case without waiting for “Prompt review”.
Give the finding and reconstruct the current system before proposing fixes.
Read just the [question-to-evidence checks](model-request-topology.md#collaborative-flow-and-handoff-review) for this review.
At each decision distinguish facts available then from facts learned later.

1. [Business flow diagram](model-request-topology.md#flow-presentation).
   Trace people, Host and model handoffs. Identify the earliest divergence and
   mark uncertain links.
2. [Current requests](../../agently-request/references/prompt-management.md#show-a-business-prompt-for-review).
   For each distinct step show available evidence, actual input, instruction,
   output contract, observed return and next consumer. Group related steps for
   comparison while keeping each contract distinct. Retain the actual values
   that explain the outcome, including the observed discrepancy. Keep proposed
   replacements separate from what each step actually received and returned.

With fixes hidden, can readers explain both local compliance and the business
outcome? Confirm consequential changes and recheck affected handoffs.
