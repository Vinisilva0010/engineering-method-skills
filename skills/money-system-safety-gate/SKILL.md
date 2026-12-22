---
name: money-system-safety-gate
description: Use before proposing, accepting or shipping any design, rule, code or deal that touches other people's money, keys, withdrawals, fees, admin powers or user data, to check custody, fraud paths and usability together. Not for systems that hold no value and no personal data.
---

# Money system safety gate

Systems that hold other people's money fail in two opposite ways: a path that lets the operator or an attacker move funds, and controls so heavy that nobody uses the product. This gate checks both, with evidence, and protects the engineer who builds it.

## Input needed

- The design, code, rule or offer under review.
- The custody model in one sentence: who can move funds, under which conditions, and who can withdraw.
- How comparable products handle the same need, from their own documentation.
- Who decides technical points and who decides product values.

## Steps

1. Custody check. For every path that moves value, write who can trigger it, what limits it, and whether the user can always exit (stop, cancel, withdraw) without the operator. Any path where the operator, an admin or a partner can move, freeze or withdraw user funds that the product says it cannot is a stop.
2. Fraud patterns. Look on purpose for: user funds mixed with company funds; accounts or flags exempt from limits; undisclosed admin, upgrade or pause powers; hidden fees or fee recipients; use of client order flow for own trades; requests to delete records or work without written trail; claims (non-custodial, audited, insured, guaranteed) the design cannot back; pay through personal wallets or third parties; pressure to skip review.
3. Usability gate. For every rule that limits the user or adds a step, write:
   - the user sentence: "a user who wants X must Y";
   - its origin: a source line that says exactly this, or "our proposal";
   - how three comparable products handle it;
   - whether it can be a parameter of one permission object (asset list with an "all" option, caps, expiry, revoke, kill switch) instead of a structural split (one account per asset, one device, one OS);
   - the step count before the first useful action (installs, accounts, signatures, transactions, screens);
   - the owner of the decision. A proposal with a product cost is not a rule until its owner decides.
4. Failure paths with value. For each: duplicate submission, unknown outcome after a timeout, partial fill, price moving between check and execution, clock and expiry, rounding direction. Each must fail closed and never pay twice.
5. Logging and data. Signatures, full signed requests, keys and secrets never appear in logs, traces or monitoring.
6. Report each finding with: the exact line or quote, the mechanism, likelihood and severity, the safe alternative, and the action: note, object in writing to the right owner, or stop.

## Hard rules

- Evidence, not paranoia: every finding names the exact line, message or document. Never accuse a person; describe the mechanism.
- Security wins over convenience only when a named attack requires it; write that attack next to the rule.
- A limit you would not want to explain to the product owner ("wait, really?") goes back to the drawing board before it goes to them.
- Never hold company or user keys on a personal device; never sign as an officer or move money for others without legal advice.
- Objections go in writing, in the official channel, with date, risk and safe alternative. Keep a copy.
- You are not a lawyer. When a finding may have legal weight, say so.

## Known errors and how to avoid them

- A safety control turned "one asset per permission" from the source into "one account per asset", so a user with several assets needed several accounts. Avoid: the user sentence and comparable products of step 3.
- A safe-looking setup required a dedicated machine, extra hardware and several signatures before first use, and was reversed as unusable. Avoid: count steps and compare before proposing.
- A limit was presented to the product owner as how the product works when it was only a proposal. Avoid: always mark origin.
- A design checked only the light case and missed the expensive worst case. Avoid: measure or reason about the worst combination of limits, not the average.

## Stop criterion

Stop when every value path has an owner-independent exit, every finding has an action, and every user-facing limit has its user sentence, origin, step count and owner. A "stop" finding ends the work until it is resolved; if it is ignored, plan a calm written exit.

## Generic example

A savings app proposes "withdrawals only to a bank account verified by support". User sentence: a user who changes bank must wait for support. Origin: our proposal. Comparable products verify the new account by a small deposit, with no human. Parameter instead of structure: a 24-hour delay on a new destination, cancellable by the user. Step count drops from a support ticket to one confirmation. Owner: product. The finding goes to the product owner as a choice, not as a rule.
