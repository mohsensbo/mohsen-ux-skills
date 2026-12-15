# User-invoked vs model-invoked

Every `SKILL.md` in `skills/` is a skill. The one axis that splits them is who can reach it:

- **User-invoked**: reachable only by the human typing its name. Set `disable-model-invocation: true` in `SKILL.md` (Claude Code) and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (Codex); keep the two in sync. The `description` is human-facing: one line read by a person browsing commands. No trigger lists. These are the entry points (`ask-mohsen`, `whats-the-problem`, `plan-research`, `synthesize`, `explore-solutions`); their job is to orchestrate.
- **Model-invoked**: reachable by the model or the user. Omit `disable-model-invocation` and the `policy` block in `agents/openai.yaml`. The `description` is model-facing and says when to use it ("Use when the user asks to…"), so the agent reaches for it unprompted. Change a model-invoked description only after a trigger test shows it misfiring, and rerun the test with unrelated prompts to catch over-triggering.

A user-invoked skill may call model-invoked skills, never another user-invoked one. When a step needs a user-invoked skill, tell the user to run it (`/whats-the-problem`); do not call it.

## Calling another skill

Write the call as an explicit instruction: `Call the Skill tool with "product-model".` One skill per call; a step that needs two says so. Do not leave a bare skill name in prose for the model to interpret, and do not link into another skill's folder. Router prose that names skills for a human to pick (`ask-mohsen`, the README) uses `/name` labels and invokes nothing.

## Changing a skill

A skill changes only for a failure observed in a session: a real one, or a simulated one where a person answers only from a facts sheet written beforehand. Verify the failure in the session log before acting. Put a behavioural rule at the decision point it governs (for example, "ask what the user already has" belongs where the agent proposes collecting data, not in an opening step). Then rerun the same case in a fresh session.

Every skill also carries `agents/openai.yaml` with `interface.display_name` and `interface.short_description` for the Codex skill picker.
