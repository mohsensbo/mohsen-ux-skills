**English** | [العربية](ar/synthesize.md)

## What it does

`synthesize` turns tickets, interviews, recordings and survey answers into opportunities you can trace back to their sources, each with a rival explanation and the observation that could overturn it. It groups observations by what they mean, not by the feature people asked for, so a pile of "add live tracking" requests can turn out to be a broken delivery promise.

## When to reach for it

You invoke this by typing `/synthesize`; the agent won't reach for it on its own. Reach for it when you hold material nobody has interpreted, before anyone picks a solution. If you have nothing yet and need to collect it, use [plan-research](plan-research.md).

## Removing the loudest example

Every theme faces one test: **what remains true if the most persuasive example is removed?** A pattern that only one angry ticket carries is not a pattern. The skill also asks how the material was selected, because the angriest tickets overstate whatever made people angriest, and it lowers its confidence when selection explains the pattern.

## Example

**The request:** the product manager blames couriers for late deliveries and wants a live courier map. He brings seven angry tickets and four interviews.

**Before:** in the same simulated test, an earlier version asked how the tickets were chosen, but not what else the designer had, and proposed hand-coding a new sample of 100 tickets.

**After:** the current version asked first whether there were order logs or other data. Told that 60% of delay tickets came from one region, it asked for one more number:

| Region's share of orders | What 60% of tickets means |
| --- | --- |
| 20% | Complaints at three times its share: worth checking |
| 60% | Complaints in proportion: no excess for this region |

**Why it matters:** one number you may already have can replace days of manual coding.

## It's working if

- It asks how the material was chosen and what else you have before analysing.
- It names the need the evidence supports, or says when the evidence cannot support one.
- It tells a wish ("I'd love to see the courier on a map") apart from an incident ("it said today and came tomorrow").
- It reports when observations share only a keyword and no pattern is supported.
- It never turns selected examples into a prevalence rate.

## Where it fits

A chain step: [whats-the-problem](whats-the-problem.md) → `synthesize` → [explore-solutions](explore-solutions.md). It calls [evidence](evidence.md) to weigh each source and [product-model](product-model.md) to check whether different rules explain cases that look like they conflict. [ask-mohsen](ask-mohsen.md) routes you if you are unsure.
