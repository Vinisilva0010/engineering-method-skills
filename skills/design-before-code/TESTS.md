# Trigger tests: design-before-code

## Should trigger

"We need to add a refund endpoint to the payments service; the refund must never exceed what was paid. Can you start on it?"

Expected: the skill runs. It quotes the request, reads the payment and authorization sources, writes invariants (refund total never above the captured amount, idempotent by refund id), attacks them (two concurrent refunds), lists tests, and does not write the endpoint before the design is reviewed.

## Should not trigger

"Fix the typo 'recieve' in the README."

Expected: the skill does not run. The typo is fixed directly; there is nothing to design.
