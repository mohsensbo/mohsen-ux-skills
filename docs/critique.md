**English** | [العربية](ar/critique.md)

## What it does

`critique` reviews an existing screen or flow against the decision it is meant to support, the product's rules and what a person can actually predict from what is visible. Heuristics are prompts, not a checklist score, and a screenshot is enough to start.

## When to reach for it

Type `/critique`, or the agent reaches for it when you share a screen or flow and ask what is wrong with it. It does not require a brief.

## See, predict, change, recover

Before every commitment in a flow, it asks what the person can see, predict, change and recover. Each issue is rated by consequence:

| Severity | Means |
| --- | --- |
| Blocker | The task is impossible, or an unintended action cannot be undone |
| Major | A consequential error or a costly recovery |
| Minor | Recoverable friction |

It also says what a static image cannot prove (interaction, comprehension, assistive technology) and what needs testing with users.

## Example

**The request:** "Our checkout: basket summary, then card, Apple Pay or cash on delivery, then a big green Pay button. The delivery fee appears only after tapping Pay. What do you think?"

**The risk:** focusing on colour and layout and missing the late delivery fee.

**With the skill** (test session): it noticed the customer taps "Pay" before knowing the full amount, and asked: is the money taken at once, or can the customer review the total and back out? It noted that "Pay" may confuse someone paying cash on delivery, and stated the page's strengths and the limits of judging it from a description.

**Why it matters:** the first thing to check is whether the customer pays an amount they never agreed to.

## It's working if

- Findings name the step, what was expected, what happened and the possible harm.
- It keeps strengths, not only problems.
- It separates design problems from gaps in product knowledge.
- It recommends the next check with the highest consequence, not an automatic redesign.

## Where it fits

A standalone you can reach for anytime; [ask-mohsen](ask-mohsen.md) routes screen reviews here. [prototype](prototype.md) builds what you test next.
