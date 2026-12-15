**English** | [العربية](ar/sparring.md)

## What it does

`sparring` is a sparring partner for your decisions: it challenges a plan, idea or design one question at a time, each with its own recommendation, until the decisions that change the next step are settled. Facts are its job to find; decisions are yours, and it waits for them.

## When to reach for it

Type `/sparring`, or the agent reaches for it when you ask to stress-test or poke holes in a plan, to be challenged, to think a decision through together, or before you present a plan to others. The entry commands also call it for the one choice only you can make.

## One question, the one that changes the most

It treats the plan as a **decision tree**. It asks first about the decision that changes the most downstream work, and skips any question whose answers would lead to the same next action. Each question comes with:

- a recommendation, and why it matters;
- what could change that recommendation;
- what depends on your answer.

It recomputes what to ask after each answer. Silence is never agreement, and a yes accepts only the stated recommendation.

## Example

**The request:** "My plan: a 29-riyal monthly subscription for free delivery, shown to everyone at checkout. Poke holes in it with me before I present it."

**Before:** with the skill's earlier description, the agent did not use it, and returned every gap in one long report.

**After:** in the trigger test, the agent asked one question: what is the subscription for? It recommended more orders, because the customers who order most may subscribe to save delivery fees without ordering more. Then it waited for the answer.

**Why it matters:** the subscription's goal decides its price and who sees it.

## Common questions

**It gave me a full list of every gap at once.**
Unless you asked for that, it is the failure this skill exists to prevent: a report you nod through instead of decisions you make. Ask it to go one question at a time.

## It's working if

- Unless you explicitly ask it to group independent questions, it starts with one question and a recommendation with its reason, and waits for your answer before anything that depends on it.
- It looks up facts it can find instead of asking you.
- Later questions depend on your earlier answers.
- It stops once the next action is clear.

## Where it fits

The interview primitive behind the entry commands. It began as an adapted copy of the `grilling` skill in [mattpocock/skills](https://github.com/mattpocock/skills) and has since been rewritten. [product-model](product-model.md) hands it the open choices. See [ask-mohsen](ask-mohsen.md) for the map.
