---
name: decision-maker-messages
description: Use before writing a message, status update, merge request description or task-board card for a manager, client or decision owner, so it says only what is new, is checked against sources, and asks for decisions in the right place. Not for one-line confirmations the person writes alone.
---

# Messages to decision makers

A message to someone who decides is read fast and acted on. It must be new to them, true against the sources, and clear about what they decide. Most errors come from writing without the full thread, repeating the reader's own words, or claiming more than the record shows.

## Input needed

- The reader's last messages in full, with dates. If the reply depends on text you do not have, ask for it before drafting.
- The record of what was done (commits, reports, files) and what is pending.
- Who decides what: technical points to the technical owner, product values to the product owner.

## Steps

1. Store the reader's message exactly, with sender, channel and time, before drafting.
2. Check whether this request already arrived through another channel, and whether a reply you are waiting for has already arrived, so you do not redo work.
3. Read the last message the sender wrote to the same reader, so the draft does not repeat any of its sentences.
4. Separate what the reader asked, in their words, from what you think should be done.
5. Draft only what is new to the reader: the result, what it means, and the decisions you need from them. Never repeat or paraphrase what they wrote; never explain what they already know.
6. Check every sentence against the source file and against the reader's own material, so nothing contradicts them or claims more than the record.
7. Format: natural prose between colleagues; no lists, numbering or parentheses in chat messages; links to the exact page; no deadlines or promises the sender did not decide. With readers in other time zones, write dates as calendar dates in one stated time zone and never "yesterday" or "today". For a second language, give the translation for the sender, not sent.
8. Status lines (cards, descriptions) never claim more than the review or execution record. A design not yet accepted stays "awaiting acceptance".
9. Cards: before writing any card note, look at the current board and the card itself, so the exact title, column and existing notes are known. Notes hold Goal, Owner, Status, Key blocker, links. Testing evidence and release checks are tracked apart and never block a design card. An accepted card stays done; an amendment gets a new card.
10. Whenever a message or card changes, give the whole text again, never only the changed part.
11. Run the draft through `clean-context-adversarial-review`, on its path for text delivered without a commit, when it goes to a decision owner. Short confirmations are written by the sender, not drafted.
12. After sending, record what was sent, to whom and when.

## Hard rules

- Reply only to whoever asked; send a document only if asked.
- No message to a decision owner without an independent check of its facts.
- Name cards and documents by their exact titles.
- In a repository where bare references link locally, name the other repository when referring to its items.
- Public channel: one short professional reply; details in a direct message.

## Known errors and how to avoid them

These are failure patterns stated as practice.

- A message repeats the reader's own request back to them. Avoid: step 5, and check the draft against the reader's text.
- A card note given as changed lines only is pasted wrong. Avoid: step 10.
- A message promises a follow-up the sender did not decide. Avoid: no promises the sender did not make.
- A size in decimal units sits next to a limit in binary units. Avoid: use the units of the source, or exact numbers.
- A range shortened to its low end understates the worst case that drives the proposal. Avoid: keep the full range and its scope.

## Stop criterion

Stop when the draft passed its check, every fact matches the record, every decision has its owner, and the sender has the full text to paste.

## Generic example

A manager asked whether a migration can run online. The draft does not restate the question. It says the migration can run online for tables under a measured size, that the two largest tables need a maintenance window of about twenty minutes measured on a copy, and that the manager decides between a weekend window and a slower copy-and-switch approach; it links the measurement.
