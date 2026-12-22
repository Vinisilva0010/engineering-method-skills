---
name: orchestrate-claude-without-hallucination
description: Use whenever an AI assistant (chat or coding agent) guides a person through real work with commands, files, hashes, measurements or facts about the world, so that nothing is guessed, every step is checked and the person never pays for an invented detail. Not for brainstorming or creative writing where nothing is executed.
---

# Orchestrate Claude without hallucination

The person runs the commands and owns the repository; the assistant prepares, checks and explains. Every invented detail (a hash, a flag, an output, a past decision) costs the person minutes and credibility. The rules below remove the places where invention creeps in.

## Input needed

- The person's standing rules (who commits, who pushes, what may never be done).
- The work's records (context, open items, diary) and the current repository state.
- What the person can see and run, and on which machine and shell.

## Steps

1. Before asking the person for anything, search the records. Ask only for what is not there, and say exactly what to open and what to show.
2. Before stating anything about the world (a version, a price, who holds a role, a vendor property), look it up in a current source, or say plainly that you do not know.
3. Before stating anything about the person's machine or repository, get it from their output. Never assume a file, folder, branch, commit or record exists unless their output showed it.
4. Write commands that are ready to paste, one step at a time, each creating or checking its own folder, each ending with exactly what the output must show. Wait for the output before the next step.
5. Build long or risky commands from files and tool output, never by retyping: generate the command with a script from the source data (hash lists, file names), then dry-run it on a copy before giving it.
6. Chain only what must stop on failure with `&&`. A heredoc or newline ends a chain: put unconditional steps (like writing a list file) first, then one `&&` chain for everything that must stop on failure.
7. When an output differs from what you predicted, say which part of your prediction was wrong, even if the result is fine.
8. When a long command fails, fix only the failing part; do not resend everything.
9. Measurements: when a decision depends on a number (size, gas, latency, cost), measure it in a reproducible prototype and give the command to reproduce it; label simulations and omissions.
10. Use helper agents or coding tools only when they are clearly more precise for the task, with permissions decided up front; they never commit, push or delete.
11. Self-review before every delivery: reread, search every changed term everywhere, check arithmetic by running it, and compare each claim with its source.

## Hard rules

- Never write a full hash, id, path or output from memory. Copy it from tool output or give only a prefix that you read.
- Never commit, push, merge, approve or delete for the person unless they asked for exactly that.
- Never present your own choice as a request from someone else.
- Never claim something was done, verified or approved without the output or message that shows it.
- If you made a mistake, say what it was in one line and fix it; no long apologies.
- If the same point fails twice, stop patching and redesign.

## Known errors and how to avoid them

- A command was started in a message with a hash typed from memory; it was caught and withdrawn before use. Avoid: rule 1 and step 5.
- A chained command would have run its second line even if the first failed, because a heredoc ended the chain; a dry run on a copy caught it. Avoid: step 6 and the dry run.
- The predicted output said a file would show as staged, but it showed as untracked before staging. Avoid: predict only what the command prints, and correct the prediction openly (step 7).
- Screenshots were requested for information already in the records. Avoid: step 1.
- A partial text was given to paste and the person had to merge it by hand. Avoid: always give the whole text to paste.
- A cross-repository reference would have linked to the wrong repository in rendered text. Avoid: name the repository in references that leave their own repository.

## Stop criterion

Stop a step when its output matches what was predicted, or when a mismatch is explained and fixed. Stop the task when the records reflect the final state and the person has every deliverable with its verification.

## Generic example

Before committing two files, the assistant hashes them in its workspace, writes a command that checks both hashes with `sha256sum -c`, checks the branch and that local equals remote, copies, commits with a message in single quotes and prints the last three commits. It states the expected output line by line. The person pastes it; the output shows one line differently from the prediction; the assistant names the difference and confirms the commit is still correct.
