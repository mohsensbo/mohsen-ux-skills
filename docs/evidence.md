**English** | [العربية](ar/evidence.md)

## What it does

`evidence` holds the rules for what we know about users. Its one question is: **what is the strongest claim this source actually supports?** A source can support half a sentence and leave the rest an assumption, and the skill says which half.

## When to reach for it

Type `/evidence`, or the agent reaches for it when recording, citing or synthesising anything about users, or when someone claims what users do, want or feel. If the claim is offered to justify changing how the product behaves, [product-model](product-model.md) comes first.

## Matching the source to the claim

| Source | Can support |
| --- | --- |
| **Behaviour**: analytics, logs, orders, a session you watched | What people did |
| **Account**: a user describing a specific past event | What happened to them, as they experienced it |
| **Proxy**: support, account managers, ops, couriers | What they witnessed |
| **Opinion**: the team's view, an expert, "I would use that" | An assumption to test |

It also separates three kinds of claim: that something happened once (occurrence), how widespread it is (breadth), and why (cause). Repeated accounts support recurrence within the sample, never a population rate. AI-generated users and personas are never evidence.

## It's working if

- Claims in the output carry a source you can find.
- Overclaims are corrected out loud, not quietly softened.
- A wish is labelled as opinion, and a request is not treated as proof of demand.
- Quantitative claims state the unit, denominator, cohort and time window.

## Where it fits

A discipline called by [whats-the-problem](whats-the-problem.md) and [synthesize](synthesize.md). See [ask-mohsen](ask-mohsen.md) for the map.
