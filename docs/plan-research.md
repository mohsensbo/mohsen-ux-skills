**English** | [العربية](ar/plan-research.md)

## What it does

`plan-research` plans the smallest research that can change a decision, from a five-minute usability task to a full study with guides and recruitment requests. It starts from the decision, not the method, and asks: **what would we do differently if the answer were the opposite?** If nothing would change, or what you already hold settles it, it says more research would not help and stops.

## When to reach for it

You invoke this by typing `/plan-research`; the agent won't reach for it on its own. Reach for it when a decision needs an answer that nothing you hold can give. If you already have tickets, recordings or interviews nobody has read, use [synthesize](synthesize.md) first.

## Testing the riskiest assumption

The study targets the uncertain assumption whose failure would cost the most, which is often not the one in the request.

Before any session, it fixes which result leads to which action, and what an inconclusive result would mean.

## Example

**The request:** plan a usability test for the new subscription page.

**The risk:** testing ease of use again. The page had already passed a usability test, and the complaints were about an unexpected charge.

**With the skill** (simulated session): it moved the study to whether people understand that the subscription renews and charges automatically. It also found a policy problem no wording could fix: under that example's terms, anyone subscribing on the 29th could never cancel before the first charge.

**Why it matters:** the page could pass another ease-of-use test while the complaints continue.

## It's working if

- It asks what studies, tickets or analytics you already have before designing anything.
- It names one riskiest assumption and explains why that one.
- It picks participants by the situations that could produce different answers, not by who is easy to reach.
- The plan states what you will do with each possible result.
- It never sends invitations or recruits on its own, and its tests never trigger real transactions, publication or notifications.

## Where it fits

A chain step after [whats-the-problem](whats-the-problem.md), alongside [synthesize](synthesize.md). It calls [product-model](product-model.md) to decide who belongs in the sample and [research-methods](research-methods.md) to choose the method. [ask-mohsen](ask-mohsen.md) routes you if you are unsure.
