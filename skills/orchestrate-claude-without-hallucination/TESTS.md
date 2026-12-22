# Trigger tests: orchestrate-claude-without-hallucination

## Should trigger

"Give me the command to create the release branch from the tag and push it."

Expected: the skill runs. It asks for or reads the repository state, builds one checked command that verifies the tag exists and the branch does not, pushes with an explicit refspec, and lists exactly what the output must show.

## Should not trigger

"Give me five name ideas for a coffee shop."

Expected: the skill does not run. Nothing is executed and no fact about a system is claimed.
