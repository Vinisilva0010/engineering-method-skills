# Inventory

Where the method in these skills came from, what was duplicated, what was missing and what was deliberately left out. It lists categories only; nothing here identifies an employer, client, project or person.

## Sources used

| Source (private, not in this repository) | What it contributed |
| --- | --- |
| A personal skill for starting engineering from zero | design packages, review gates, implementation gates, team structure |
| A personal skill for product usability of security rules | user sentence, origin, comparable products, step count, owner decision |
| A personal fraud-awareness skill | fraud patterns, evidence rules, written objections, exit plan |
| A personal skill for isolating keys from local agents | threat model, OS-account boundary, launcher and attack-test method |
| A personal developer skill | production-first code, tests, security analysis |
| Three work-specific skills (package workflow, team messages, work diary) | review flow, command rules, message rules, diary format |
| Standing preferences given to the assistant over months | command, commit, message, research and no-guessing rules |
| Error records kept during real work | the "Known errors" sections, rewritten without names or identifiers |

## Duplicates found and merged

- Command and commit rules appeared in three places; now only in `orchestrate-claude-without-hallucination`.
- The review flow appeared in three places; now only in `clean-context-adversarial-review`.
- Message rules appeared in two places; now only in `decision-maker-messages`.
- Usability rules appeared in two places; now inside `money-system-safety-gate`.

## Gaps filled

- No skill for checking vendor claims: `vendor-evidence-check`.
- No skill for running an AI assistant without guessing: `orchestrate-claude-without-hallucination`.
- Almost no stop criteria: every skill now has one.
- No trigger tests: every skill now has `TESTS.md`.
- No leak check: `scripts/check-leaks.sh`, with the denylist kept outside the repository.

## Left out, and why

| Left out | Why |
| --- | --- |
| Names of employers, clients, projects, people, repositories, boards and chat channels | confidential |
| Merge request numbers, commit ids, file hashes, review report names, links | identify real work |
| Product architecture, contract designs, signing modes, vendor choices, measured costs of real systems | confidential design |
| Exact text of team messages and decisions | belongs to the people who wrote them |
| Content of the private context, open-items and diary records | confidential and personal |
| Operating-system measurements taken during employed work | kept only as general principles, without the measured values |
| Personal skills unrelated to this method (trading tools, design style, opportunity search, hackathon judging) | out of scope |
| Personal data of the author | not needed for the method |
