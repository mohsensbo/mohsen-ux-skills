<p>
  <a href="https://mohsenbaomar.com">
    <img alt="UX Skills for Real Designers, by Mohsen Baomar" src=".github/assets/banner.png" width="738">
  </a>
</p>

**English** | [العربية](README.ar.md)

# UX Skills For Real Designers

Agent skills that make an AI agent think like a product designer before it builds what it was asked for.

For designers, researchers and product managers, and for anyone who has to decide what to build: founders, engineers building their own product, or a team handed a feature request.

Ask an agent for a feature and it builds the feature. Ask it for research and it plans interviews. It rarely asks what the request is for, what you already know, or what the change costs someone else. Frameworks that try to fix this hand the agent a long process to follow, and the thinking gets lost in the paperwork.

These skills are small and composable. Each one teaches a judgement a good designer makes, and each was written or changed after an agent got that judgement wrong in a session, real or simulated. They are written to be model-agnostic and have been tried with Claude and in Codex. Adapt them, and make them your own.

## Installation

### 1. Get the skills

<details open>
<summary><strong>Claude Code</strong></summary>

```sh
claude plugin marketplace add mohsensbo/mohsen-ux-skills
claude plugin install mohsen-ux@mohsen
```

Or, inside Claude Code 2.1.275 or later:

```
/plugin install mohsen-ux --marketplace mohsensbo/mohsen-ux-skills
```

Commands then appear as `/mohsen-ux:whats-the-problem`; type `/whats` and pick it.

</details>

<details>
<summary><strong>Codex</strong></summary>

```sh
codex plugin marketplace add mohsensbo/mohsen-ux-skills
codex plugin add mohsen-ux@mohsen
```

</details>

<details>
<summary><strong>Any other agent, or editable files</strong></summary>

```sh
npx skills@latest add mohsensbo/mohsen-ux-skills  # choose your agent when asked
```

Or copy the `skills/` folder into your project's `.claude/skills/`, or `~/.claude/skills/` to use them everywhere.

</details>

### 2. Start with `/ask-mohsen`

Describe your situation. It asks what you already have and tells you which command to run next.

This guide writes commands as `/name`. In Claude Code, type `/mohsen-ux:name` if you installed the plugin, or `/name` if you copied the skills. In Codex, type `$name` or pick the skill from `/skills`.

## Why these skills exist

The examples below come from test sessions where a person played the designer and answered only from a facts sheet written beforehand.

### #1: The agent builds what was asked, not what is needed

> "People don't want to buy a quarter-inch drill. They want a quarter-inch hole!"
>
> Theodore Levitt, as quoted by Clayton Christensen and colleagues (2005)

**The problem.** A manager asks for a "reorder" button on the home screen because repeat orders are low. An agent designs the button.

**The fix** is [`/whats-the-problem`](docs/whats-the-problem.md). Given that request, the agent separated customers who never come back from customers who come back and struggle to rebuild their basket, and pointed out that the button only helps the second group. Before asking for any data, it asked whether the order history already has a reorder option and how often people use it.

### #2: The agent asks for research you don't need

**The problem.** A designer said 55% of sign-ups were abandoned and the manager wanted interviews. An earlier version of the router sent them straight to planning a study.

**The fix** is to ask what already exists. [`/ask-mohsen`](docs/ask-mohsen.md) asked first, learned there were 30 unwatched session recordings and 210 unread survey answers, and sent the designer to [`/synthesize`](docs/synthesize.md): reviewing that material first would show whether new interviews were still needed. When research is needed, [`/plan-research`](docs/plan-research.md) asks **what would we do differently if the answer were the opposite?** On a subscription page whose usability test had passed, it moved the study from ease of use to whether people understand the automatic renewal, and found that anyone subscribing on the 29th could never cancel before the first charge.

### #3: The agent believes the loudest evidence

> "What you see is all there is."
>
> Daniel Kahneman, *Thinking, Fast and Slow*

**The problem.** Seven angry delivery tickets and a product manager convinced the couriers are to blame. The tickets were picked because they were the angriest.

**The fix** is [`/synthesize`](docs/synthesize.md) with [`evidence`](docs/evidence.md). The agent tested each theme by removing the most persuasive example, found that orders in one region roll over to the next day while the app still promises "today", and lowered its confidence once it learned how the tickets were chosen. Told that 60% of delay tickets came from that region, it asked for one more number: if the region is 20% of orders, its complaints run at three times its share, which is worth checking; if it is 60%, the region shows no excess of its own.

### #4: The number goes up and the product gets worse

> "When a measure becomes a target, it ceases to be a good measure."
>
> Marilyn Strathern, on Goodhart's law

**The problem.** Insured customers cancel 35% of orders while waiting for insurance approval. The product manager wants a progress bar with an estimated time. An agent compared progress bars.

**The fix** is [`product-model`](docs/product-model.md), called by [`/explore-solutions`](docs/explore-solutions.md), which traces who acts after the user and where the business gains or loses. The agent asked how our own side of the approval runs before blaming the insurer. From a 14-hour average wait and most orders arriving after 4pm, it inferred that someone stops working overnight, and asked whether the team submits claims after 4pm. In that scenario it did not: claims went out in two batches a day, while the insurer answered within ten minutes. No progress bar fixes that.

## Reference

These split on one axis: who can invoke them. **User-invoked** skills run only when you type them; their job is to orchestrate. **Model-invoked** skills can be called by you or reached for by the agent when the task fits; they hold the reusable discipline. A user-invoked skill calls model-invoked ones, never another user-invoked one.

Each user-invoked skill asks what you already have and keeps its chat reply short. Apart from `ask-mohsen`, which only routes, they save the full reasoning under `problems/<feature>/` when they produce a written output. A typical path: `/whats-the-problem` → `/synthesize` or `/plan-research` → `/explore-solutions`. "I don't know" is a useful answer. Facts are the agent's job; decisions stay with you.

**User-invoked**

- **[ask-mohsen](docs/ask-mohsen.md)**: Not sure where to start? Describe the situation and get one next command, why it fits, and what to bring.
- **[whats-the-problem](docs/whats-the-problem.md)**: Find the real problem behind a request or a prescribed solution, the one question that changes it, and the cheapest check. A written brief goes to `BRIEF.md`.
- **[plan-research](docs/plan-research.md)**: Plan the smallest research that can change a decision: the riskiest assumption, the method, who to observe, and which result leads to which action. A written plan goes to `RESEARCH-PLAN.md`.
- **[synthesize](docs/synthesize.md)**: Turn tickets, interviews, recordings or survey answers into traceable opportunities, with the rival explanation and the next check. Writes `OPPORTUNITIES.md`.
- **[explore-solutions](docs/explore-solutions.md)**: Compare options that differ in mechanism, recommend one with what it sacrifices, and define the test that would reverse it. Writes `DECISIONS.md`.

**Model-invoked**

- **[product-model](docs/product-model.md)**: Trace who acts after the user, what each party can refuse, and where the business gains or loses, so a metric that moves is not mistaken for a better outcome.
- **[evidence](docs/evidence.md)**: Separate what was observed from what was claimed, and trace every claim to its source.
- **[sparring](docs/sparring.md)**: A sparring partner for your decisions: one question at a time, each with a recommendation, keeping facts apart from decisions.
- **[research-methods](docs/research-methods.md)**: Which method answers which question, how deep to go given the stakes, and what to do without access to users.
- **[stakeholders](docs/stakeholders.md)**: Involve decision-makers in research to improve the chances they adopt its findings (Tomer Sharon).
- **[desk-research](docs/desk-research.md)**: Compare external patterns and competitors, and state what they cannot tell you about your own users.
- **[prototype](docs/prototype.md)**: Match fidelity to uncertainty and verify interactive paths, including recovery.
- **[critique](docs/critique.md)**: Inspect a flow against its intended decision, product rules, accessibility and recovery.

## Philosophy

- **Small and composable.** Each skill does one job; none of them owns your whole process.
- **Each skill fixes a failure we actually saw.** Nothing is built for a hypothetical problem.
- **Teach judgement, not paperwork.** Ask what would change the recommendation. A conversation can supply the same context as a file.
- **Rigour matches risk.** Research depth follows the cost of being wrong ([ADR 0001](.agents/adr/0001-rigor-matches-risk.md)).
- **Persuasion is a thread, not a stage.** Involve decision-makers where their participation changes adoption ([ADR 0002](.agents/adr/0002-persuasion-is-a-thread.md)).

## Status

Early. The user-invoked skills were refined in simulated sessions on Opus, not yet in sustained real work. If a skill reasons badly on your problem, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and license

Inspired by [mattpocock/skills](https://github.com/mattpocock/skills): its structure and its invocation model. `sparring` began as an adapted copy of his `grilling` skill (MIT) and has since been rewritten; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

MIT, see [LICENSE](LICENSE).
