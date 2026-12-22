# Trigger tests: diary-and-proof

## Should trigger

"Push done: main is now at 4f2c1a9. Also my manager just replied on chat, here is the text."

Expected: the skill runs. It records the push with its commit id and the manager's exact text with sender, channel and time, ticks the open item, and names the next step.

## Should not trigger

"What's the difference between a process and a thread?"

Expected: the skill does not run. A general question changes no work state.
