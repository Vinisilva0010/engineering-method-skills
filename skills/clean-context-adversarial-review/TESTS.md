# Trigger tests: clean-context-adversarial-review

## Should trigger

"The migration plan for the user table is written. Before I send it to the team lead, can we get an independent review?"

Expected: the skill runs. It writes the scope and stop rule, builds a request bound to the plan's hash with the sources and any earlier reports, and gives the exact line to paste and the first three lines to expect.

## Should not trigger

"I'm halfway through drafting the migration plan; help me brainstorm options for section 3."

Expected: the skill does not run. The work is still being written; brainstorming continues and the review comes only when the plan is finished.
