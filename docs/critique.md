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

**The risk:** notes on colour and layout while the real problem goes unnamed.

**With the skill** (test session): it named one problem that outweighs the rest: the price changes after the person commits. It rated how serious that is by what happens after the tap, from a charge the person never saw to a new total they can still back out of. It noted that "Pay" misleads someone paying cash on delivery, kept the screen's strengths, and said it judged from a description, not the screen.

**Why it matters:** one finding can outweigh twenty small ones. It found that one first, and said what it could not know.

## It's working if

- Findings name the step, what was expected, what happened and the possible harm.
- It keeps strengths, not only problems.
- It separates design problems from gaps in product knowledge.
- It recommends the next check with the highest consequence, not an automatic redesign.

## Where it fits

A standalone you can reach for anytime; [ask-mohsen](ask-mohsen.md) routes screen reviews here. [prototype](prototype.md) builds what you test next.
