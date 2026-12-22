# Engineering method skills

Reusable skills for working with AI assistants on systems where mistakes cost money, keys or trust. They hold only transferable method: no employer, client, project, architecture, code, secrets or private decisions.

Each skill is a folder with a `SKILL.md` (when to use it, input, numbered steps, hard rules, known errors, stop criterion, generic example) and a `TESTS.md` (one case where it must be used and one where it must not).

## Skills

| Skill | Use it when |
| --- | --- |
| [design-before-code](skills/design-before-code/SKILL.md) | a non-trivial change needs a sourced, reviewable design before any code |
| [clean-context-adversarial-review](skills/clean-context-adversarial-review/SKILL.md) | finished work needs an independent review bound to its exact content |
| [money-system-safety-gate](skills/money-system-safety-gate/SKILL.md) | anything touches other people's money, keys, withdrawals, fees, admin powers or user data |
| [signing-authorization-review](skills/signing-authorization-review/SKILL.md) | you design or review who may sign or authorize what, and how it is revoked, retried or replayed |
| [vendor-evidence-check](skills/vendor-evidence-check/SKILL.md) | a design relies on what a vendor, protocol or API does |
| [diary-and-proof](skills/diary-and-proof/SKILL.md) | a session starts, a state changes, or a work day ends |
| [orchestrate-claude-without-hallucination](skills/orchestrate-claude-without-hallucination/SKILL.md) | an AI assistant guides real work with commands, files, hashes, measurements or facts |
| [local-agent-secret-isolation](skills/local-agent-secret-isolation/SKILL.md) | a secret must stay out of reach of an AI agent on the same computer |
| [decision-maker-messages](skills/decision-maker-messages/SKILL.md) | you write a message, status, description or card for someone who decides |

How they fit together: `design-before-code` produces the work, `money-system-safety-gate`, `signing-authorization-review`, `vendor-evidence-check` and `local-agent-secret-isolation` attack it from their angle, `clean-context-adversarial-review` checks it, `decision-maker-messages` reports it, and `diary-and-proof` and `orchestrate-claude-without-hallucination` run underneath all of them.

## Use in a new project

1. Copy the skills you need into the project, or into your user skills folder:
   - Claude Code, per project: `.claude/skills/<skill-name>/SKILL.md` in the repository.
   - Claude Code, for all projects: `~/.claude/skills/<skill-name>/SKILL.md`.
   - Claude apps: zip one skill folder (the folder with its `SKILL.md`) and upload it as a skill, where your plan and organization allow it.
2. Create the three records of `diary-and-proof` (CONTEXT, OPEN-ITEMS, DIARY) in a place you control, outside the employer's or client's systems if they are personal notes.
3. Add the project's own rules (who commits, who pushes, who decides what) to the project's agent instructions file; the skills read them as input.
4. Start every non-trivial change with `design-before-code` and end it with `clean-context-adversarial-review`.

## Before every commit

```
python3 scripts/check_skills.py
scripts/check-leaks.sh
```

The leak check reads a private list of forbidden terms from `~/.config/skills-denylist.txt` (one term per line), kept outside this repository on purpose. Put in it the names of employers, clients, projects, people, repositories and internal tools. Without the list, only generic patterns (keys, long hex strings, tokens, private IPs, emails) are checked.

## Adding or changing a skill

- Propose the list of skills to add or change before writing any.
- Keep the seven sections and the two trigger tests; run both scripts.
- Write known errors as what happened and how to avoid it, never with names, dates or identifiers of real work.
- If a lesson only makes sense with confidential context, generalize it or leave it out.

See [INVENTORY.md](INVENTORY.md) for where the method came from and what was left out.
