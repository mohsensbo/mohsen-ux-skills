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

## Common questions

**It gave me a full list of every gap at once.**
That is the failure this skill exists to prevent: a report you nod through instead of decisions you make. If it happens, ask it to spar one question at a time.

## It's working if

- The first reply asks one question, with options and a recommendation, and stops.
- It looks up facts it can find instead of asking you.
- Later questions depend on your earlier answers.
- It stops once the next action is clear.

## Where it fits

The interview primitive behind the entry commands, adapted from the `grilling` skill in [mattpocock/skills](https://github.com/mattpocock/skills). [product-model](product-model.md) hands it the open choices. See [ask-mohsen](ask-mohsen.md) for the map.
