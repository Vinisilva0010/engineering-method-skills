---
name: vendor-evidence-check
description: Use before a design or a decision relies on what a vendor, protocol, library or API does (idempotency, limits, pricing, security properties, availability), to turn claims into cited evidence and test plans. Not for stable language features or facts already verified in the same work with a source.
---

# Vendor evidence check

Designs break when they rely on what a vendor seems to promise. Every vendor fact a design depends on gets a source, a date and, when it matters, a test.

## Input needed

- The design sentences that depend on the vendor, quoted.
- The vendor's current documentation, changelog, pricing page and status or limits pages.
- A test environment or sandbox, if one exists.
- Who can contact the vendor, and who decides if the fact is missing.

## Steps

1. List the dependent facts. For each design sentence, write the vendor fact it assumes (for example "a resubmitted request with the same body returns the same operation").
2. Find the source. Open the vendor's own page; a search snippet is not a source. Record the URL, the exact sentence (short), and the date you read it.
3. Classify each fact: documented (the page says exactly this), inferred (it follows from documented facts; write the reasoning), or unknown.
4. For inferred and unknown facts that carry money, security or availability, write a test: the exact call, the expected result, and what the design does if the result differs.
5. Run the tests in a sandbox when you can; record the raw output, the vendor version and the date. One run on one account is an observation, not a guarantee.
6. Ask the vendor in writing only for what docs and tests cannot settle. Number the questions, one fact per question, each tied to the design sentence it decides.
7. Write the fallback: what the design does if the vendor fact turns out false or changes later (a feature disabled, a manual path, a second vendor).
8. Put the facts in the design's fact table with their class, source, date and test.

## Hard rules

- No vendor fact goes into a "must" or "verified" sentence without a documented source or a recorded test.
- Pricing, limits and availability change: re-check them before each decision that depends on them, and write the date.
- Do not let a vendor's marketing page outrank its API reference.
- Never run a vendor's or a stranger's script or binary on a machine with keys or funds just because a guide says so.

## Known errors and how to avoid them

- A design assumed a provider's operation id would always be available after a crash. Avoid: classify it, find that the docs only guarantee body-based idempotency, and design reconciliation on that.
- A limit measured once on one machine was written as a general fact. Avoid: write "observed on <environment>, <date>".
- A lookup relied on a remembered parameter name. Avoid: copy names from the current reference page.

## Stop criterion

Stop when every dependent fact is documented or tested, or the design names the function that stays disabled until it is, and every fact has a fallback.

## Generic example

A design depends on "the email provider retries webhooks for 24 hours". The docs say three days with exponential backoff; the design is corrected, a test sends a webhook to an endpoint that returns 500 and records the retry times, and the fallback is a daily reconciliation job that reads the provider's event list.
