---
name: research-methods
description: Reference for choosing a UX research method by question, stakes, and access to users. Use when picking, planning, or critiquing a research method, or when users can't be reached.
---

# Research methods

The **question** picks the method, never the reverse. Start from what you need to know, then find the cheapest method that answers it with enough confidence.

## Rigor matches risk

The cost of being wrong sets how deep to go. State which path you chose and why; the user may overrule, with the reason recorded.

- **High stakes** (new feature, revenue or trust at risk, hard to reverse): Debbie Levitt and Erika Hall. Understand the problem with real users before designing; opinion never stands in for research.
- **Medium stakes** (existing feature, money or several actors involved, reversible): the same order, lean size. Data first, then a handful of short sessions per actor.
- **Low stakes** (local, reversible, cheap): Nielsen Norman Group. Heuristic review plus a quick test with ~5 users, then iterate.

## Question → method

| The question asks | Method | Reference |
|---|---|---|
| What rule actually runs? | Ask the responsible team for configuration, version and an exception; verify against the flow | `product-model` |
| What happens in context? | Contextual inquiry (Beyer & Holtzblatt), with consent during real work; ask about observed exceptions | [WALKTHROUGH.md](WALKTHROUGH.md) |
| Can they complete and recover? | Moderated usability task | [WALKTHROUGH.md](WALKTHROUGH.md) |
| **Why** do people do it? **How** do they go about it? | Interviews about specific past events | [INTERVIEWS.md](INTERVIEWS.md) |
| **Where** does it break? **How much**? | Product data and funnels | [DATA.md](DATA.md) |
| **How many** people have this need or attitude? | Short survey, only after qualitative work defines the answer options | [SURVEYS.md](SURVEYS.md) |
| **How do others solve** it? | Competitive and analogous teardown | [COMPETITORS.md](COMPETITORS.md) |

Qualitative methods answer why and how; quantitative methods answer how many and where (NN/g). A finding the decision depends on should be reached by two methods of different kinds: **triangulate**.

## No access to users

Lack of access changes the method, never the standard. Climb down this ladder only as far as you must, and grade what comes back with the `evidence` skill:

1. **Proxies**: support, account managers, ops, couriers. Ask what they _observed_, never what they think users want. See the proxy branch in [INTERVIEWS.md](INTERVIEWS.md).
2. **What users already wrote**: tickets, app reviews, social posts, chat logs.
3. **Walk the flow yourself** using [WALKTHROUGH.md](WALKTHROUGH.md) on each relevant side, without live transactions.
4. **Data**: see [DATA.md](DATA.md).
5. **Small reversible experiments**: propose a limited test with a stop rule. Deployment requires separate authorization.
