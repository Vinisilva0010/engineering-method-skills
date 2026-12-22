---
name: local-agent-secret-isolation
description: Use when a key, signer or other secret must stay out of reach of an AI agent or other untrusted program running on the same computer, to design the isolation and attack-test it. Not for secrets kept only on a server the agent never runs on. What the secret may authorize belongs to signing-authorization-review.
---

# Local agent secret isolation

An AI agent on your computer runs with whatever your account can do. If a secret lives on the same machine, the only real boundary is a different operating-system account the agent cannot become. Everything else (encryption at rest, a separate process, a prompt) is not isolation.

## Input needed

- The asset: the secret, what it can do, and what the agent may legitimately ask of it (for example, request a signature inside limits).
- The operating system and how the agent is started.
- The tools the person must keep using (containers, editors, browsers), so isolation does not break daily work.

## Steps

1. Threat model. Assets (the secret, its rules and configuration, its decision record, the integrity of its inputs, what the owner's tools display). Zones (the secret's service account, the agent's account, the person and every administrator). Adversaries (the agent, another program in the agent's account, a malicious release, a disk copy, a lying network source). Out of model, written as limits: administrators and root, agents started outside the launcher, kernel exploits, a person approving a bad action.
2. Separate two goals and test them separately: key protection (the agent cannot read, export or tamper) and request prevention (a valid connection still cannot get anything outside the rules).
3. Service account. The secret runs in a dedicated account with no login, private state directory, no core dumps, no secrets in arguments or environment, nothing secret in logs.
4. Interface. The agent reaches the service only through a local socket whose permissions allow exactly one group, whose only member is the agent's account; the service checks the peer's identity on every connection. A separate administrative interface is reachable only by an administrator.
5. Agent account. A dedicated non-administrator account with an allowlist of groups (one: the client group). Groups that equal administrator power (for example a container-engine group) are never in it.
6. Pre-start check. Before the service starts, a check run with full privileges refuses to start if the agent's account has any forbidden privilege: administrator groups, a usable password, elevation rules, policy rules that allow privileged actions, readable homes of other users.
7. Launcher. The agent starts only through a launcher that drops privileges and sandboxes it (no new privileges, private temporary files, no access to shared host mounts, network restrictions as needed). Any restriction that can silently do nothing (for example a network filter without kernel support) is self-tested at launch; if the test reaches what it should not, the agent does not start.
8. Side exits. Close and verify scheduled jobs, per-user service managers, user namespaces, display and session sockets, shared temporary file systems and host-integration sockets; each is checked by the pre-start check and by the launcher.
9. Attack tests, run as the agent: read the secret's files, process memory and environment, dumps and logs; elevate through every known path; reach every local socket and network address; write to the service's code, configuration and state; stop or signal it; plant files where sockets or state are created. Then the request set: every way a valid request could exceed the rules, each refusal checked for the right reason and for no side effect.
10. Record raw outputs with machine, versions and date. Summaries must match the raw counts exactly.

## Hard rules

- Administrators are trusted computing base; the design never claims to protect against them.
- Prevent before, not only detect after: for every control, ask what happens if it silently does nothing.
- Probe before writing: a mechanism is tried on the real machine with a short, mostly read-only probe before the design describes it.
- One machine is an observation, not a universal fact; write the environment and date.
- Never push an exploit far enough to risk the person's real data; reaching an administrator-equivalent interface is enough evidence.
- Usability is a requirement: the person keeps one action to start the agent and keeps their tools working.

## Known errors and how to avoid them

These are failure patterns stated as practice.

- A group-id collision makes a container engine's socket reachable by the agent, which equals administrator power. Avoid: step 5 allowlist and step 9 socket sweep.
- A network restriction looks active but silently does nothing on a kernel without the needed support. Avoid: the launch-time self-test of step 7.
- A test passes because the service refused for the wrong reason, or ran before the service finished starting. Avoid: check the refusal reason and wait for the service's own start log line.

## Stop criterion

Stop when every permission the agent must not have has a control and a passing test, every silent-failure control has a self-test, and the limits are written. If a gate fails, record it as a result, design the control, probe, review and test again.

## Generic example

A developer wants a coding agent to request code-signing from a local service holding the signing key. The key moves to a service account; the agent account joins only the client group; the pre-start check refuses to run if the agent can elevate; the launcher blocks the agent from host shared mounts; the attack tests show the agent cannot read the key file or process memory and that a valid request to sign an unapproved file is refused with the intended reason.
