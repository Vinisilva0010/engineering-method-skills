---
name: diary-and-proof
description: Use at the start of a work session, after every change of state (commit, push, review result, message sent or received, decision) and at the end of each work day, to keep a context file, an open-items file and a daily diary that prove what was done and decided. Not for casual chats with no work state.
---

# Diary and proof

Work survives between sessions, people and AI tools only if it is written down at the moment it changes. Three files do it: a context log of facts and exact messages, an open-items list with checkboxes, and a daily diary in your own words. Together they are the record that protects you and the raw material for interviews and reviews.

## Input needed

- Three documents in a place you control: CONTEXT (state and exact messages), OPEN-ITEMS (checklist with plans), DIARY (one entry per work day).
- The event that just happened: an output, a report, a message, a decision.

## Steps

1. Session start: read the current open item and the latest context entries. Check that the diary has an entry for every past work day the context mentions; if one is missing, draft it and say so.
2. Before asking anyone for anything (a screenshot, a command output, a confirmation), search the three files first. Ask only for what is not there.
3. On every change of state, write a context entry right away: date and time, what changed, identifiers (commit ids, file hashes, report verdicts), and what comes next.
4. When a message arrives or is sent, store the exact text with sender, channel, date and time. Never store a summary in place of the text; a summary goes under it, labeled as your reading.
5. Update the open-items file in the same turn: tick what is done with its evidence, add what was found wrong or incomplete as a new item.
6. If two files disagree or one is outdated, fix it now, not at the end of the day.
7. End of day: write the diary entry:
   - What I did.
   - What I decided, and why. This line matters most.
   - Problem that appeared, and how I solved it. Write mistakes as what happened and how it was caught, without blame.
   - What I learned.
   - What is left for tomorrow.
8. Last work day of the week: a three-line weekly summary (delivered, decided, next week).

## Hard rules

- Never put passwords, keys, seed phrases, tokens, server addresses or private code in any of the files. Commit ids and file hashes are fine.
- Exact text for messages; your reading is always labeled as yours.
- A state is recorded when it happens, not reconstructed later from memory.
- The diary is in your own words and your own language; the context may quote others.

## Known errors and how to avoid them

- Screenshots were requested that were already recorded in the files, wasting the person's time. Avoid: step 2.
- An open item kept old hashes after the work moved on, and a later step almost used them. Avoid: step 5 in the same turn as the change.
- A message was drafted from a summary instead of the recipient's exact text, and repeated what they had written. Avoid: step 4.
- A day's diary entry was written before the afternoon's work and never updated. Avoid: the end-of-day step rewrites the entry with the whole day.

## Stop criterion

Stop when the context entry, the open item and, at the end of the day, the diary all reflect the latest state, and nothing in them contradicts another file.

## Generic example

At 14:10 a review returns PASS. The context gets "14:10, review round 2 PASS on design <hash prefix>; next: commit". The open item gets "[x] review PASS (round 2)". At 14:25 the commit output arrives; the context gets the commit id; the item gets "[x] commit <id>". At the end of the day the diary says what was decided and why ("kept the retry limit at 3 because the provider's idempotency window is 24 hours"), the problem of the day and what is next.
