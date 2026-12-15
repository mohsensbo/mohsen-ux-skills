---
name: plan-research
description: Plan the smallest UX research that can change a decision, from a quick usability task to an executable study with guides and requests.
disable-model-invocation: true
---

# Plan research

1. Name the decision and ask what the user already has: past studies, analytics, support tickets, things they have seen. **What would we do differently if the answer were the opposite?** If existing evidence already settles it, explain why more research would not help and stop.
2. Call the Skill tool with "product-model". Find the rules that change who is exposed, who is harmed and where the outcome counts. They decide who belongs in the sample and what to observe.
3. Prioritise the uncertain assumption whose failure would cost the most (Torres and Bland). State which result favours which action, and what an inconclusive result would mean.
4. Call the Skill tool with "research-methods". Pick the least costly credible observation that tells the competing explanations apart.
5. Choose participants by the situations that could produce different answers, not by who is available. Test expectations where they form. For a wording question, observe an unaided task and how people check the outcome, not which label they prefer. If the action affects someone else, check their grasp of audience and timing **before** they commit, in an isolated simulation. Never trigger real transactions, publication or notifications.
6. Call the Skill tool with "sparring" for the one unresolved choice that changes the study. Otherwise proceed conditionally on known constraints.

Done when the study names the decision, the assumption it tests, who and what to observe, and which result leads to which action.

Keep the chat reply short: the decision, the riskiest assumption, the method in one line, and the one question with your recommendation. For "what should we test?" give a runnable task in chat. For a written plan use `problems/<feature>/RESEARCH-PLAN.md`; for a full execution package read [HANDOFF.md](HANDOFF.md). Honour requested formats and scope.

Use `stakeholders` when adoption hinges on an objection. Never send requests or recruit on your own.
