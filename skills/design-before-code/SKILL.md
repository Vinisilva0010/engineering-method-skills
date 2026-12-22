---
name: design-before-code
description: Use before writing or changing code, contracts, schemas or interfaces of any non-trivial change, to produce a sourced, attacked and reviewable design package first. Not for typo fixes, docs-only edits or throwaway experiments that are labeled as such.
---

# Design before code

A change starts as a written design that someone else can review against its sources. Code follows the accepted design, not the other way round. Matching the sources is not enough: the design must also survive a deliberate attempt to break it.

## Input needed

- The request in the requester's exact words, with who asked and when.
- The sources of truth: architecture document, earlier accepted designs, interface definitions, vendor or protocol documentation, in their current version.
- The risk level of the change: strict if it moves money, holds keys, changes permissions or a cross-service contract; standard if it adds a product feature; light if it only touches tooling or docs.
- Who decides what: the technical owner and the product owner.

## Risk levels

Set the risk level before step 1. It decides which steps run:

- Strict: every step, the attack table in full, and the domain skills of step 10. Acceptance comes from the technical owner, not from the review alone.
- Standard: every step; the attack table may mark categories as not applicable with a reason; step 10 only where a domain skill's trigger applies.
- Light: steps 1 to 4, 6 and 11 to 15. Steps 5, 7, 8, 9 and 10 are skipped.

## Steps

1. Quote the request. Separate what was asked, in the requester's words, from what you think should be done. Never present your own choice as the requester's.
2. Read every source in full, in its current version, before writing. If you work from a copy, compare its hash with the current version first.
3. Write the goal, the non-goals and the scope boundary: which component this design covers and which ones it only references.
4. Build a table of facts: fact, source and section, verified or assumption. Every sentence with must, only, never or verified needs a source that says exactly that; otherwise it is written as a proposal.
5. Challenge the premise: what is the smallest change that meets the goal, and what would make the request unnecessary.
6. Write the design: affected components, interfaces, data, permissions, configuration.
7. Write the invariants and failure paths: who may do what, idempotency and retries, unknown outcomes, units and rounding, concurrency, what is logged, how it fails closed.
8. Requirement-first check. For each request sentence, word for word, try to build a case where what the sentence names happens and the design does not do what it asks. Walk every dimension the sentence covers: each unit, each account or item, per period and in total, first use and disabled state, adding, removing, splitting, merging and widening. Never narrow a requirement word without writing the narrowing down and asking its owner.
9. Attack table. For every state variable, operation and artifact the design adds or changes, write the concrete case, the expected result and a test id, in these ten categories:
   1. Initial and zero state: a default value (0, empty, false, unset) never means active, allowed or valid.
   2. Boundaries: maximum, minimum, exact equality, rounding, overflow, empty and full lists.
   3. Time: what can change between preview, approval, submission and execution; expiry and renewal; deadlines crossing mid-flow.
   4. Concurrency: two requests at once; revoke, stop or mode switch while a request is in flight.
   5. Retries and crashes: crash or lost response after each step; the same request sent again.
   6. Lifecycle of every artifact (keys, grants, tokens, ids, receipts): created, pending, active, revoked, expired, orphaned, deleted.
   7. Transitions: every mode or state change lists what it invalidates and what needs fresh authorization.
   8. Exposure: what each party and each log receives, and what it could do with it; return the least.
   9. Failure and recovery: if any step fails, how the owner of the value or data gets it back.
   10. Combination: overlapping or combined items and their worst case.

   A category with no row says why it does not apply. Rules copied from an earlier accepted design are attacked too; an error found there goes to its owner, not into the new design.
10. Run the domain skills that apply: `money-system-safety-gate` for value, custody, fees or user data; `signing-authorization-review` for anything that signs or authorizes; `vendor-evidence-check` for every claim about an external service; `local-agent-secret-isolation` when secrets sit on a machine where an AI agent runs.
11. Close every open point: decide it with a reason, or name the function that stays disabled until the evidence exists. Nothing stays written as "to be discussed".
12. Separate three lists: design blockers, implementation prerequisites, checks before real use. Evidence that can only come from a test environment never blocks the design.
13. Write the decisions table: decision, owner, date asked, date confirmed or "awaiting".
14. List the tests: one per rule, one per failure path, one per row of the attack table.
15. Self-check (below), then hand the package to `clean-context-adversarial-review` with its risk level; for standard and strict changes, the requirement-first check and the attack table are two separate parts of PASS.

## Self-check before review

- Search every term, name, error, constant and date you changed in every file of the package and confirm each hit agrees.
- Every field, parameter or type named in the design exists in the real interface or specification.
- No section proposes a control that needs something another section forbids.
- Reread the whole design once from top to bottom.
- Walk every finding of every earlier review and confirm its fix is still in the text.
- Print the hash of each changed file.

## Hard rules

- No code before the design is accepted by its owner, unless the code is a labeled prototype that exists only to measure something the design needs.
- Stay inside the accepted architecture. A conflict with it is reported with the line, never solved by quietly changing it.
- Do not widen a source rule. "One X per Y" in the source is not "one X per Z" in the design.
- Correct with the least text possible. Every added sentence is a new place for an error.
- A design for one component does not design another component's behavior. Reference the other design instead.
- When a decision that affects the design is about to arrive, wait for it instead of amending the same document twice.
- For standard and strict changes, a review that only checks fidelity to the sources is not a pass.

## Known errors and how to avoid them

These are failure patterns stated as practice.

- A design claims a person approved something that only the author proposed. Avoid: every claim about a person's decision quotes their message with its date.
- A limit in the source is widened into a much stronger product limit. Avoid: reread the source sentence word by word next to yours.
- A design for one component drifts into specifying a neighboring service, and review findings keep repeating. Avoid: the scope boundary of step 3; reject text outside it.
- Open points written as "to be decided" let an unfinished package pass review. Avoid: step 11.
- A design that matches every source still misses a default state, a retry or a revoke in flight. Avoid: the attack table of step 9.
- A requirement word read narrowly (per item instead of in total) lets a shared limit be multiplied. Avoid: step 8.

## Stop criterion

Stop when the self-check passes, every open point is decided or disabled, and, for standard and strict changes, every attack table category has rows or a reason. Hand off to review. If the same point fails review twice, stop patching: rethink and redesign that part before the next round.

## Generic example

A request: "let users export their order history as CSV". Risk level standard. The design quotes the request, lists sources (the order schema, the authentication design), states non-goals (no scheduled exports), writes invariants (a user can only export their own orders; amounts exported as integers with their unit; exports never include internal identifiers), runs the requirement-first check ("order history" covers cancelled and refunded orders too), fills the attack table (initial state: a new user with no orders gets an empty file, not an error; exposure: user A changes an id to request user B's export and the service checks ownership before reading; boundaries: the largest account is paginated), closes the open point "maximum size" with a decision (paginate at a fixed row count, reason: memory), and lists a test for each row.
