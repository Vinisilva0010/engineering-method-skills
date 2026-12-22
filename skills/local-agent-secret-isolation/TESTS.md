# Trigger tests: local-agent-secret-isolation

## Should trigger

"I want my coding agent to be able to deploy, but the deploy key must not be readable by it. Both run on my laptop."

Expected: the skill runs. It moves the key behind a service in a separate account, defines the socket and group rules, the pre-start check and launcher, and lists the attack tests to run as the agent.

## Should not trigger

"Where should I store the API key for my server-side cron job that runs in the cloud?"

Expected: the skill does not run. No agent shares the machine; a secret manager on the server answers it.
