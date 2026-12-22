# Trigger tests: vendor-evidence-check

## Should trigger

"The payment processor says refunds are idempotent, so our retry logic can just call refund again, right?"

Expected: the skill runs. It finds the processor's own page on idempotency, records whether it is keyed by a header or by body, writes a sandbox test, and adds a fallback if the property does not hold.

## Should not trigger

"How do I reverse a list in Python?"

Expected: the skill does not run. It is a stable language feature, not a vendor property the design depends on.
