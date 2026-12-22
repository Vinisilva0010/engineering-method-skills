---
name: clean-context-adversarial-review
description: Use when a finished design, assessment, important message, card or code change needs an independent review by a reviewer that never saw how it was written, bound to the exact content reviewed. Not for drafts still being written, brainstorming, or one-line confirmations.
---

# Clean-context adversarial review

The author is biased toward what they wrote. A reviewer in a fresh context, given only the work, the sources and the earlier reports, catches what the author cannot. The report is bound to the exact bytes reviewed, so a pass cannot be reused for a changed file.

## Input needed

- The work under review, as files.
- Every source the work cites, in the current version.
- Every earlier review report of this same work.
- A reviewer with no access to the author's conversation: a fresh session of another model, a fresh session of the same model, or a colleague. Another model is preferred, because the same model tends to share the author's blind spots.
- Whether the work will be committed (designs, code, documents in a repository) or delivered as text without a commit (messages, task-board notes, form answers).

## Steps

1. Before round 1, write the scope and the stop rule: what PASS means for this work, in two to five checkable parts. For a standard or strict design, PASS always has two separate parts: fidelity to the sources with requirement coverage, and the attack table of `design-before-code` checked category by category, with the reviewer trying at least one breaking case per category. For a light design, PASS covers fidelity to the sources and completeness against the request. For a message, PASS covers fidelity of every claim to its source and the rules of `decision-maker-messages`.
2. Build the request file: the instruction to start with three fixed lines (the content hash of the work, the revision or "none", and the verdict PASS or NEEDS_FIX), the context in a few neutral sentences, the parts of PASS, and the rule to report each finding with severity, exact sentence, source line, concrete case and fix, and not to invent problems.
3. Number the lines of every attached file, mark each file's end with an END line, and attach the earlier reports. Do not include your own conclusions as facts; the reviewer must check them.
4. Keep the attachments under the reviewer's size limit. Split sources into several files when needed.
5. Before sending, run the request's own PASS parts against the work yourself and fix what you find.
6. Give the person who runs the review the exact line to paste and the exact first three lines the report must show.
7. When the report comes back, check that its first lines match the hash and revision you sent. A report for another hash does not count.
8. Check every finding in the source before accepting it. Accept what is right. Reject what is wrong, quoting the source line, and say so in the next request.
9. Fix the accepted findings with the least text possible, then run the self-check of the work again (search every changed term everywhere).
10. Next round: new request with a short response to each finding, all earlier reports attached, and the new hash.
11. After PASS, take the path that fits the work:
    - Committed work: freeze the content, commit it once, then run one final review bound to that commit's content and revision. Only after the final PASS: push, publish, describe, announce.
    - Text delivered without a commit: the PASS bound to the exact text hash is final. Deliver that exact text; any edit means a new round.

## Hard rules

- Correction rounds produce no commits, no merge requests, no announcements.
- One review at a time. Never run two rounds in parallel on versions of the same work.
- Every round attaches every earlier report.
- A pass is valid only for the hash it names. Any change after it, even one word, needs a new review or an explicit delta round.
- The reviewer's findings are information to weigh, not orders: verify each in the source.
- Write full hashes only by copying them from a hashing tool's output, never from memory.

## Known errors and how to avoid them

These are failure patterns stated as practice.

- A reviewer silently ignores attachments when the total is too large. Avoid: keep the total and each file under the limit you observed, and split.
- A merge request or announcement goes out before the review passes. Avoid: the order of step 11.
- The same finding comes back after patching. Avoid: on the second failure of the same point, stop patching and redesign that part before resubmitting.
- An old report is read as the new one. Avoid: compare the report's first lines with the expected hash before reading it.
- A small fix after PASS changes the hash without anyone noticing. Avoid: any edit after PASS goes into a new round or the final review.

## Stop criterion

Stop when the final PASS of step 11 names the exact hash, and revision for committed work, of what will be delivered. If a round has no findings but the hash does not match, the round does not count. If two rounds fail on the same point, stop and redesign.

## Generic example

A design for a rate limiter is reviewed. Round 1 returns two findings: one correct (no behavior defined when the clock goes backwards), one wrong (it claims the design lacks a burst limit, but section 4 defines it). The author fixes the first, quotes section 4 for the second, attaches the round 1 report and sends round 2, which passes. The author commits, sends the final review bound to the commit, and publishes only after it passes.
