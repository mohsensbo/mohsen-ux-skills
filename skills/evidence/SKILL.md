---
name: evidence
description: Rules for handling what we know about users. Use when recording, citing, or synthesizing anything about users, or when someone makes a claim about what users do, want, or feel. If the claim is offered to justify changing how the product behaves, use product-model first.
---

# Evidence

**What is the strongest claim this source actually supports?** Separate observation from inference. A source can support part of a sentence and leave the rest an assumption. Correct overclaims explicitly. Never invent participants, numbers, quotes or locators. In blind work use only released material.

- **Occurrence:** a verified trace may establish one event. Check what was measured: an attempt is not a completed action.
- **Breadth:** count independent origins, not retellings. Look for coverage, selection bias and counterexamples. Repeated accounts support recurrence within the sample, not a population rate.
- **Cause:** ask what else could produce that observation and what would discriminate. Agreement cannot fix a shared measurement error. A report of perceived delay is direct evidence of that perception, not a timing measurement.

## Match source to claim

1. **Behavior**: what people actually did. Analytics, logs, orders, a usability session you watched.
2. **Account**: a user describing a specific past event in their own words. Interviews, support tickets, app reviews.
3. **Proxy**: someone close to users reporting what they saw. Support agents, merchant account managers, ops, couriers.
4. **Opinion**: a belief about users. The team's view, an expert's judgment, a user predicting their own future ("I would use that").

Treat opinion about future behavior as an assumption. AI-generated users, personas, or jobs built without data are hypothetical: they are never evidence and may only seed hypotheses, labeled as assumptions.

An artifact shows what that version displayed. External patterns are secondary, not local outcomes. A published summary is one source, not access to its participants. A request is not evidence of demand.

Cite a precise locator in the supplied material or file; distinguish permitted verbatim excerpts from paraphrases. Protect identities. If archiving under `problems/<feature>/evidence/`, use [RECORD.md](RECORD.md).

For quantitative conclusions apply the checks relevant to the claim. Keep the query or reproducible filters, field meanings, unit, denominator, cohort, time window and source beside the evidence. Check duplicates, nulls, outliers and incident days. Reconcile join keys, grain, filters, match rates and unmatched counts on both sides before a combined rate. Withhold unsupported rates. Split periods and show current results with and without exceptional events where available; never silently exclude them. Distinguish relative change from percentage points.
