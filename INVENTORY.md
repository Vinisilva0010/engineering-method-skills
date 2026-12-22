# Inventory

Where the method in these skills came from, what was duplicated, what was missing and what was deliberately left out. It lists categories only; nothing here identifies an employer, client, project or person.

## Sources used

| Source (private, not in this repository) | What it contributed |
| --- | --- |
| A personal skill for starting engineering from zero | design packages, review gates, risk levels |
| A personal skill for product usability of security rules | user sentence, origin, comparable products, step count, owner decision |
| A personal fraud-awareness skill | fraud patterns, evidence rules, written objections, exit plan |
| A personal skill for isolating keys from local agents | threat model, OS-account boundary, launcher and attack-test method |
| Three work-specific skills (package workflow, team messages, work diary) | review flow, requirement-first check, attack table, service-default audit, command rules, message rules, diary format |
| Standing preferences given to the assistant over months | command, commit, message, research and no-guessing rules |
| Error records kept during real work (private, not attached to reviews) | most "Known errors" entries, rewritten as general failure patterns without names, dates or identifiers; each must hold as generic practice on its own |

## Duplicates found and merged

- Rules for writing commands, copying hashes and who commits appeared in three places; they now live in `orchestrate-claude-without-hallucination`. The review flow keeps only its own rule on when a commit happens.
- The review flow appeared in three places; it now lives in `clean-context-adversarial-review`.
- Message rules appeared in two places; they now live in `decision-maker-messages`.
- Usability rules appeared in two places; they now live in `money-system-safety-gate`.
- The attack categories and the requirement-first check now live in `design-before-code`; the review skill refers to them.
- Each known error appears in one skill only; other skills refer to it by step.

## Gaps filled

- No skill for checking vendor claims: `vendor-evidence-check`.
- No skill for running an AI assistant without guessing: `orchestrate-claude-without-hallucination`.
- Almost no stop criteria: every skill now has one.
- No trigger tests: every skill now has `TESTS.md`.
- No leak check: `scripts/check_leaks.py`, with the denylist kept outside the repository.

## Left out, and why

| Left out | Why |
| --- | --- |
| Names of employers, clients, projects, people, repositories, boards and chat channels | confidential |
| Merge request numbers, commit ids, file hashes, review report names, links | identify real work |
| Product architecture, contract designs, signing modes, vendor choices, measured costs of real systems | confidential design |
| Exact text of team messages and decisions | belongs to the people who wrote them |
| Content of the private context, open-items and diary records | confidential and personal |
| Operating-system measurements taken during employed work | kept only as general principles, without the measured values |
| Personal skills unrelated to this method (trading tools, design style, opportunity search, hackathon judging, a general developer skill) | out of scope |
| Implementation gates, team structure files and code templates from the engineering-from-zero skill | project setup, not method for a single change; may become a separate skill |
| Personal data of the author | not needed for the method |
