---
name: evidence
description: Rules for handling what we know about users. Use when recording, citing, or synthesizing anything about users, or when someone makes a claim about what users do, want, or feel.
---

# Evidence

Every statement about users is a **claim**. A claim is either **evidence** (it has a source) or an **assumption** (it doesn't). Both are allowed; an unlabeled claim is not.

## Strength

Keep requests in `STORY.md`. Outside the ladder: **artifact** proves only what a specific version displayed; **secondary** (competitor, published summary) informs hypotheses, not findings about our users. A summary is one source, not access to its participants. In chat and files separate observation, interpretation and uncertainty. Cite the exact locator; correct unsupported claims explicitly.

Grade user evidence on this ladder, strongest first:

1. **Behavior**: what people actually did. Analytics, logs, orders, a usability session you watched.
2. **Account**: a user describing a specific past event in their own words. Interviews, support tickets, app reviews.
3. **Proxy**: someone close to users reporting what they saw. Support agents, merchant account managers, ops, couriers.
4. **Opinion**: a belief about users. The team's view, an expert's judgment, a user predicting their own future ("I would use that").

Opinion is graded so it can be weighed, but it counts as an assumption. AI-generated users, personas, or jobs built without data sit below the ladder: they are never evidence and may only seed hypotheses, labeled as assumptions.

## Trace

Every insight cites its sources by path and, for accounts and proxies, a verbatim quote in the original language. An insight resting on a single source is a **signal**, not a finding. It becomes a **finding** when independent sources agree: two participants, or one behavior source plus one account.

When a claim has no source, write "no evidence yet" next to it. Invent nothing: no quote, number, participant, or percentage that doesn't exist in a source.

## Recording

Each source gets one file under `problems/<feature>/evidence/`, named `<date>-<type>-<slug>.md`:

```markdown
---
type: behavior | account | proxy | opinion | artifact | secondary
source: <where it came from: dashboard, ticket export, interview, …>
who: <role only, never a name: "sender, Riyadh", "perfume merchant">
date: <YYYY-MM-DD>
---

## Raw
<numbers with their query or definition; quotes verbatim>

## Notes
<what the recorder noticed, kept separate from the raw material>
```

Before quoting numbers anywhere, keep the query or reproducible filters, field meanings, unit, denominator, cohort, time window and source beside the evidence. Check duplicates, nulls, outliers and incident days. Reconcile join keys, grain, filters, match rates and unmatched counts on both sides before a combined rate. Withhold unsupported rates. Split periods and show current results with and without exceptional events where available; never silently exclude them. Distinguish relative change from percentage points.

Done when: every claim in the document you're producing is labeled, and every evidence label points at a file that exists.
