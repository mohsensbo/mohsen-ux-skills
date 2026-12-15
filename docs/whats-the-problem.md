**English** | [العربية](ar/whats-the-problem.md)

## What it does

`whats-the-problem` finds the problem behind a request before anyone designs or researches it. It treats the requested feature as a hypothesis, not a constraint: if we delivered exactly what was asked and nothing improved, what would still be wrong?

## When to reach for it

You invoke this by typing `/whats-the-problem`; the agent won't reach for it on its own. Reach for it whenever you are handed a solution ("add a reorder button", "send a daily reminder", "redesign the status screen") or a vague goal ("improve onboarding") and nobody has agreed what problem it solves. If the problem is already agreed and you are choosing between fixes, use [explore-solutions](explore-solutions.md) instead.

## Following the request past the screen

Before judging the request, the agent follows it through the product: who acts after the user, what each party can refuse or run out of, and where the outcome actually counts for the customer and the business. Then it sets the leading explanation against a credible rival and names the observation that would tell them apart.

## Example

**The request:** repeat orders are low, so add a "reorder" button to the home screen.

**The risk:** designing the button straight away.

**With the skill** (test session): the agent first asked why customers don't reorder.

| Reading | What the button does |
| --- | --- |
| They come back but find rebuilding the basket tedious | Helps |
| They never open the app again | Nothing; they never see it |

Then it asked whether a reorder option already exists and how often it is used.

**Why it matters:** if customers never come back, the button is wasted work. One question before designing reveals it.

## It's working if

- The reply states a framing in a couple of sentences that is not a restatement of the request.
- It names a rival explanation and the observation that would rule one out.
- It asks what you have already seen before proposing to pull data.
- The success measure it proposes sits where value is recognised (a paid, delivered second order), not on the feature itself (button clicks).

## Where it fits

The usual first step: `/whats-the-problem` → [synthesize](synthesize.md) or [plan-research](plan-research.md) → [explore-solutions](explore-solutions.md). It calls [product-model](product-model.md), [evidence](evidence.md) and [sparring](sparring.md). If you are unsure this is the right start, [ask-mohsen](ask-mohsen.md) routes you.
