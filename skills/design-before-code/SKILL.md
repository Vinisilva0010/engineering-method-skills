---
name: design-before-code
description: Use before writing or changing code, contracts, schemas or interfaces of any non-trivial change, to produce a sourced, reviewable design package first. Not for typo fixes, docs-only edits or throwaway experiments that are labeled as such.
---

# Design before code

A change starts as a written design that someone else can review against its sources. Code follows the accepted design, not the other way round.

## Input needed

- The request in the requester's exact words, with who asked and when.
- The sources of truth: architecture document, earlier accepted designs, interface definitions, vendor or protocol documentation, in their current version.
- The risk level of the change: does it move money, hold keys, change permissions or a cross-service contract (strict), add a product feature (standard), or only tooling and docs (light).
- Who decides what: the technical owner and the product owner.

## Steps

1. Quote the request. Separate what was asked, in the requester's words, from what you think should be done. Never present your own choice as the requester's.
2. Read every source in full, in its current version, before writing. If you work from a copy, compare its hash with the current version first.
3. Write the goal and the non-goals in a few lines.
4. Build a table of facts: fact, source and section, verified or assumption. Every sentence with must, only, never or verified needs a source that says exactly that; otherwise it is written as a proposal.
5. Challenge the premise: what is the smallest change that meets the goal, and what would make the request unnecessary.
6. Write the design: affected components, interfaces, data, permissions, configuration.
7. Write the invariants and failure paths: who may do what, idempotency and retries, unknown outcomes, units and rounding, concurrency, what is logged, how it fails closed.
8. Attack your own text: for each rule, write one concrete counterexample and check that the design stops it before it happens, not only detects it after.
9. Close every open point: decide it with a reason, or name the function that stays disabled until the evidence exists. Nothing stays written as "to be discussed".
10. Separate three lists: design blockers, implementation prerequisites, checks before real use. Evidence that can only come from a test environment never blocks the design.
11. Write the decisions table: decision, owner, date asked, date confirmed or "awaiting".
12. List the tests: one per rule, one per failure path, one per counterexample of step 8.
13. Self-check (see "Self-check" below), then hand the package to `clean-context-adversarial-review`.

## Self-check before review

- Search every term, name, error, constant and date you changed in every file of the package and confirm each hit agrees.
- Reread the whole design once from top to bottom.
- Walk every finding of every earlier review and confirm its fix is still in the text.
- Print the hash of each changed file.

## Hard rules

- No code before the design is accepted by its owner, unless the code is a labeled prototype that exists only to measure something the design needs.
- Stay inside the accepted architecture. A conflict with it is reported with the line, never solved by quietly changing it.
- Do not widen a source rule. "One X per Y" in the source is not "one X per Z" in the design.
- Correct with the least text possible. Every added sentence is a new place for an error.
- A design for one component does not design another component's behavior. Reference the other design instead.
- One amendment at a time: if the next decision is days away, wait for it instead of amending the same document twice.

## Known errors and how to avoid them

- A design said a reviewer had approved something he had not. Avoid: every claim about a person's decision quotes their message with date.
- A limit in the source was widened into a much stronger product limit. Avoid: reread the source sentence word by word next to yours.
- A design for a contract started specifying the behavior of a separate service, and review findings kept repeating. Avoid: write the scope boundary in the goal section and reject text outside it.
- Open points written as "to be decided" let the package pass review while being unfinished. Avoid: step 9.
- A design was amended right before a pending decision, then had to be amended again. Avoid: the last hard rule.

## Stop criterion

Stop when the self-check passes and every open point is decided or disabled. Hand off to review. If the same point fails review twice, stop patching: rethink and redesign that part before the next round.

## Generic example

A request: "let users export their order history as CSV". The design quotes the request, lists sources (the order schema, the authentication design), states non-goals (no scheduled exports), writes invariants (a user can only export their own orders; amounts exported as integers with their unit; exports never include internal identifiers), attacks them (user A requests user B's export by changing an id: the service checks ownership before reading), closes the open point "maximum size" with a decision (paginate at a fixed row count, reason: memory), and lists tests for each.
