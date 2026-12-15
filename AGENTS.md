This repo is a library of agent skills for UX and product work. Every skill lives in `skills/<name>/`, flat, with no bucket folders.

Every skill is either user-invoked (`disable-model-invocation: true` in `SKILL.md`, plus `policy.allow_implicit_invocation: false` in `agents/openai.yaml`; reachable only by the human) or model-invoked (reachable by the model or the human). See [.agents/invocation.md](./.agents/invocation.md) for the rules, how one skill calls another, and when a skill may change.

## When you add, rename or remove a skill, or change what it does

Keep every one of these in step, in the same commit:

- `.claude-plugin/plugin.json`: the `skills` array lists exactly the folders in `skills/`. Bump `version` in `plugin.json` and `marketplace.json` together on release, and add an entry to `CHANGELOG.md`.
- `skills/<name>/agents/openai.yaml`: Codex display name, short description, and the policy line for user-invoked skills.
- `docs/<name>.md`: the human-facing page, following [.agents/writing-docs.md](./.agents/writing-docs.md). A rename moves the page; a removed skill keeps its page, marked archived.
- `docs/ar/<name>.md` and `README.ar.md`: the Arabic versions. Every change to an English page, `README.md` or `CONTRIBUTING.md` is carried into its Arabic counterpart in the same commit, in simple Modern Standard Arabic. Skill names and commands stay in English.
- `README.md`: the Reference section links the skill name to its docs page, grouped into User-invoked and Model-invoked.
- `skills/ask-mohsen/SKILL.md`: the router names every skill and when to reach for it. A skill it never mentions, or a stale one it still routes to, is a router that lies.
- Any `Call the Skill tool with "<name>"` line in other skills, after a rename.

Then run both checks:

```sh
python3 scripts/check.py            # needs pyyaml
claude plugin validate . --strict
```

The same checks run on every push in `.github/workflows/check.yml`.

## Local use while developing

`.claude/` is ignored. To try the skills from this checkout, link them with `scripts/link-skills.sh` (into `~/.claude/skills` and `~/.agents/skills` by default, or into the directories you pass). Re-run it after a rename; it removes stale links.

## Writing

- Skills and docs are written in English. Skills tell the agent to reply in the user's language.
- No em dashes in prose. Rewrite the sentence with a comma, colon, period or parentheses instead.
- Examples in docs come from sessions and describe what the agent did. A simulated session is never presented as real-world validation.
- Keep company names, customer data and private case details out of the repo.

Contributions are judged against [CONTRIBUTING.md](./CONTRIBUTING.md): a change needs a failure observed in a session.
