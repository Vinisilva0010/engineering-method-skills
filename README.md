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
| [orchestrate-claude-without-hallucination](skills/orchestrate-claude-without-hallucination/SKILL.md) | an AI assistant guides hands-on work on a machine or repository with commands, files, hashes and outputs |
| [local-agent-secret-isolation](skills/local-agent-secret-isolation/SKILL.md) | a secret must stay out of reach of an AI agent on the same computer |
| [decision-maker-messages](skills/decision-maker-messages/SKILL.md) | you write a message, status, description or card for someone who decides |

How they fit together: `design-before-code` produces the work, `money-system-safety-gate`, `signing-authorization-review`, `vendor-evidence-check` and `local-agent-secret-isolation` attack it from their angle, `clean-context-adversarial-review` checks it, `decision-maker-messages` reports it, and `diary-and-proof` and `orchestrate-claude-without-hallucination` run underneath all of them.

## Use in a new project

1. Copy the skills you need into the project, or into your user skills folder:
   - Claude Code, per project: `.claude/skills/<skill-name>/SKILL.md` in the repository.
   - Claude Code, for all projects: `~/.claude/skills/<skill-name>/SKILL.md`.
   - Claude apps: zip one skill folder (the folder with its `SKILL.md`) and upload it as a skill, where your plan and organization allow it.
2. Create the three records of `diary-and-proof` (CONTEXT, OPEN-ITEMS, DIARY). If they are personal notes outside the employer's or client's systems, keep in them only what you are allowed to keep personally; confidential material stays in their systems.
3. Add the project's own rules (who commits, who pushes, who decides what) to the project's agent instructions file; the skills read them as input.
4. Start every non-trivial change with `design-before-code` and end it with `clean-context-adversarial-review`.

## Before every commit

```
python3 scripts/check_skills.py
python3 scripts/check_leaks.py [denylist-file]
```

Both exit with a non-zero code on any problem: 1 when a check fails, and 2 when `check_leaks.py` cannot run (git unavailable, or a denylist named by the argument or `SKILLS_DENYLIST` does not exist).

`check_skills.py` checks that each skill has single-line `name` and `description` frontmatter (the name equal to the folder, the description saying "Use ..." and "Not for ..."), the six sections, numbered steps and a `TESTS.md` with both cases, and that no section is empty.

`check_leaks.py` scans every file git would commit, tracked or not, for private key blocks, hex strings of 40 or more characters, common token formats, private IP addresses and email addresses (example.com, .org and .net are allowed). Any binary file is reported, because this repository holds text only. It also reads a private list of forbidden terms, kept outside the repository on purpose: the file given as argument, else the `SKILLS_DENYLIST` environment variable, else `~/.config/skills-denylist.txt`. One term per line; blank lines and lines starting with `#` are ignored. A term matches in any letter case unless letters are glued to it (`acme` matches `acme_api`, `acme2` and `MyAcmeRepo`, not `acmeology`); start it with `~` to match anywhere. Put in it the names of employers, clients, projects, people, repositories and internal tools. Without the list, only the generic patterns are checked.

## Adding or changing a skill

- Propose the list of skills to add or change before writing any.
- Keep the frontmatter, the six sections and the two trigger tests; run both scripts.
- Write known errors as general failure patterns and how to avoid them, never with names, dates or identifiers of real work, and never close enough to a real event to reveal a confidential decision.
- If a lesson only makes sense with confidential context, generalize it or leave it out.

See [INVENTORY.md](INVENTORY.md) for where the method came from and what was left out.
