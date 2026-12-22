---
name: clean-context-adversarial-review
description: Use when a design, assessment, important message or code change is ready and needs an independent review by a reviewer that never saw how it was written, bound to the exact content reviewed. Not for drafts still being written or for one-line confirmations.
---

# Clean-context adversarial review

The author is biased toward what they wrote. A reviewer in a fresh context, given only the work, the sources and the earlier reports, catches what the author cannot. The report is bound to the exact bytes reviewed, so a pass cannot be reused for a changed file.

## Input needed

- The work under review, as files.
- Every source the work cites, in the current version.
- Every earlier review report of this same work.
- A reviewer with no access to the author's conversation: a fresh session of another model, a fresh session of the same model, or a colleague.

## Steps

1. Before round 1, write the scope and the stop rule: what PASS means for this work, in two to five checkable parts (fidelity to sources, adversarial attempts by category, completeness against the request, usability).
2. Build the request file: the instruction to start with three fixed lines (the content hash of the work, the revision or "none", and the verdict PASS or NEEDS_FIX), the context in a few neutral sentences, the parts of PASS, and the rule to report each finding with severity, exact sentence, source line, concrete case and fix, and not to invent problems.
3. Number the lines of every attached file, mark each file's end with an END line, and attach the earlier reports. Do not include your own conclusions as facts; the reviewer must check them.
4. Keep the attachments under the reviewer's size limit. Split sources into several files when needed.
5. Give the person who runs the review the exact line to paste and the exact first three lines the report must show.
6. When the report comes back, check that its first lines match the hash and revision you sent. A report for another hash does not count.
7. Check every finding in the source before accepting it. Accept what is right. Reject what is wrong, quoting the source line, and say so in the next request.
8. Fix the accepted findings with the least text possible, then run the self-check of the work again (search every changed term everywhere).
9. Next round: new request with a short response to each finding, all earlier reports attached, and the new hash.
10. After PASS: freeze the content, commit it once, then run one final review bound to that exact committed content and its revision. Only after the final PASS: publish, push, describe, announce.

## Hard rules

- Correction rounds produce no commits, no merge requests, no announcements.
- One review at a time. Never run two rounds in parallel on versions of the same work.
- Every round attaches every earlier report.
- A pass is valid only for the hash it names. Any change after it, even one word, needs a new review or an explicit delta round.
- The reviewer's findings are information to weigh, not orders: verify each in the source.
- Write full hashes only by copying them from a hashing tool's output, never from memory.

## Known errors and how to avoid them

- A full hash was written partly from memory in a message; only the first characters were real. Avoid: copy hashes only from tool output; when unsure, give the short prefix.
- The reviewer silently ignored attachments when the total was too large. Avoid: keep the total and each file under the limit you observed, and split.
- A merge request was opened before the review passed. Avoid: step 10 order.
- The same finding came back twice after patching. Avoid: on the second failure of the same point, stop patching and redesign that part before resubmitting.
- The person resent the previous round's report by mistake. Avoid: compare the report's first lines with the expected hash before reading it.
- A minor finding was fixed after PASS without noticing the hash changed. Avoid: any edit after PASS goes into the final review, which is bound to the committed content.

## Stop criterion

Stop when the final review, bound to the committed content and revision, says PASS. If a round has no findings but the hash does not match, the round does not count. If two rounds fail on the same point, stop and redesign.

## Generic example

A design for a rate limiter is reviewed. Round 1 returns two findings: one correct (no behavior defined when the clock goes backwards), one wrong (it claims the design lacks a burst limit, but section 4 defines it). The author fixes the first, quotes section 4 for the second, attaches the round 1 report and sends round 2, which passes. The author commits, sends the final review bound to the commit, and publishes only after it passes.
