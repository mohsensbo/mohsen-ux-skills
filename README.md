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

AI agents are fast, and they often do exactly what they are told. In product design, building the wrong thing quickly can cost weeks of work that does not solve the problem.

Four examples from test sessions (simulated: a person answered only from facts written beforehand).

### #1: You ask for a button, it designs a button

> "People don't want to buy a quarter-inch drill. They want a quarter-inch hole!"
>
> Theodore Levitt, as quoted by Clayton Christensen and colleagues (2005)

**The request:** customers don't reorder, so add a "reorder" button to the home screen.

**The risk:** designing the button straight away.

**With [`/whats-the-problem`](docs/whats-the-problem.md):** the agent first asked why customers don't reorder. There are two possibilities:

- They come back but find rebuilding their basket tedious: the button helps.
- They never come back: they will never see the button, and the problem is elsewhere.

Then it asked: is there already a reorder option, and how often is it used?

**Why it matters:** if the second reading is true, the button is wasted work. One question before designing reveals it.

### #2: It plans new research when the answer is already on file

**The request:** 55% of sign-ups are abandoned, and the manager wants user interviews.

**Before:** in the same test, an earlier version of [`/ask-mohsen`](docs/ask-mohsen.md) recommended planning a study straight away.

**After:** the current version first asked what the designer already had: 30 session recordings and 210 survey answers nobody had reviewed. It sent her to [`/synthesize`](docs/synthesize.md) to analyse them first.

**Why it matters:** interviews take weeks. The answer may already sit in data nobody has opened.

### #3: It believes the loudest complaint

> "What you see is all there is."
>
> Daniel Kahneman, *Thinking, Fast and Slow*

**The request:** the product manager blames couriers for late deliveries and wants a live courier map. He brings seven angry tickets.

**The risk:** summarising the tickets and confirming the need for a map.

**With [`/synthesize`](docs/synthesize.md):** the agent reread the tickets and noticed most came from one region, where afternoon orders roll over to the next day while the app tells customers "today". Once it learned the tickets were picked for being the angriest, it called the finding a hypothesis to check, not a fact.

**Why it matters:** a map does not fix this. Those orders never left for delivery.

### #4: It decorates the problem instead of fixing it

**The request:** insured customers cancel 35% of orders while waiting for insurance approval. The product manager wants a progress bar to reassure them.

**Before:** in the same test, an earlier version of [`/explore-solutions`](docs/explore-solutions.md) assumed the insurer caused the delay and recommended improving what the customer sees.

**After:** the wait averaged 14 hours and most orders arrived after 4pm, so the current version asked: does our team submit claims after 4pm? In that simulation, the team sent them twice a day, and the insurer usually replied within ten minutes.

**Why it matters:** a progress bar does not shorten the wait. The fix is how claims are sent, not the screen.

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
