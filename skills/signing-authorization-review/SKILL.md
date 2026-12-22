---
name: signing-authorization-review
description: Use when designing or reviewing who may sign what, how a signature or grant authorizes an action, and how it is revoked, retried or replayed, in wallets, signing services, delegated agents or OAuth-style grants. Not for plain login sessions with no authority over value. Custody, fees and usability of the whole product belong to money-system-safety-gate.
---

# Signing and authorization review

A signature or a grant is a piece of authority that outlives the moment it was given. Most failures come from what it does not bind, from checks done at one point but not another, and from retries that skip the checks.

## Input needed

- The signed or granted object: its fields, its encoding and its domain.
- Every party: the owner, the signer or signing service, the requester (an app or an agent), the verifier, the executor.
- Every check point where authority is tested: request, signing, submission, execution, status reads, retries.
- The revocation and rotation events: key change, mode change, permission change, expiry.

## Steps

1. Binding. List what the signature or grant binds: domain (verifying contract or audience), chain or environment, account, nonce, deadline, scope (assets, amounts, direction), version of the permission set. For each field it does not bind, write the replay or substitution case it allows.
2. Nonces and replay. Who chooses the nonce, how uniqueness is enforced, whether a nonce space is tied to the signer, what happens to a nonce reserved for a request that failed.
3. Check points. Make a table: check point × check (signer valid, grant valid, scope covers the action, permission set version current, mode expected). Every cell is either enforced, with its source, or a written gap with its reason.
4. Revocation and rotation. For each event, list what stops working at once, what keeps working and why, and what a stale grant returns. Read-only access and trading authority usually need different rules: write both.
5. Retries and stored answers. A retry that returns a stored receipt or stored refusal must run the authorization check again first; otherwise a revoked requester reads results it no longer may.
6. Mode and identity checks. When several signing modes or signers exist, the component that uses a signature checks that the answer came from the mode and signer it expected; a mismatch returns nothing signed and raises an alert.
7. Uncertain outcomes. After a timeout or a lost answer from a signer or provider, reconcile against the original request and nonce before any retry: resubmit the identical stored request where the provider is idempotent, or look the operation up by its recorded id or fingerprint; never sign the same intent again with a new nonce or new fields.
8. Finality and reads. If a check reads state that can change between blocks or replicas, state which finalized read it uses and the window it leaves; disclose that window to the decision owner.
9. Secrets in transit and logs. Raw signatures, full signed requests and keys never appear in logs, traces or monitoring.
10. Tests: one per cell of the table in step 3, one per revocation event, one per retry path, one for each uncertain outcome.

## Hard rules

- A check enforced at one point and not at another is a gap until written otherwise.
- Never return signed bytes to a party that is not supposed to hold them, including on retries and status reads.
- Rotation never revives old grants or old registration proofs.
- The platform never gains the power to sign for the user beyond what the user approved; document every path where it could.
- Test the negative cases first: wrong signer, wrong domain, expired, revoked, replayed, wrong mode.

## Known errors and how to avoid them

These are failure patterns stated as practice.

- An authorization change is applied to one component while others keep checking the old rule. Avoid: every authorization change lists every component with a check point, and each is amended or explicitly unaffected.
- A fix written for one signing mode assumes state that only exists in that mode. Avoid: write each failure path separately per mode.
- A retry is answered from a stored receipt before the grant is checked. Avoid: step 5.
- Crash recovery assumes the provider always returns a durable operation id. Avoid: step 7, with the provider's idempotency checked through vendor-evidence-check.

## Stop criterion

Stop when the check-point table has no empty cell, every revocation event has its effect written, every retry path re-checks authority, and every uncertain outcome has a reconciliation that never signs a new intent.

## Generic example

A third-party app holds an access token with the scopes "read" and "write" on a user's documents. The user removes "write" in the settings page. The review finds that the token binds the user and expiry but not the scope version, so the old token still writes until it expires. Fix: tokens carry the scope version; every resource server compares it with the current version on each request; a mismatch refuses the request and the app must ask for a new token. A retry of a write that the server had already accepted returns the stored result only after the same check.
