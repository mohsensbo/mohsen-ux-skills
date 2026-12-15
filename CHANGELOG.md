# mohsen-ux

## 0.1.0

First public release.

### User-invoked

- `ask-mohsen`: asks what you already hold, then routes you to one next command.
- `whats-the-problem`: finds the real problem behind a request or prescribed solution.
- `plan-research`: plans the smallest research that can change a decision.
- `synthesize`: turns tickets, interviews, recordings and survey answers into traceable opportunities.
- `explore-solutions`: compares options that differ in mechanism and defines the test that would reverse the choice.

### Model-invoked

- `product-model`, `evidence`, `sparring`, `research-methods`, `stakeholders`, `desk-research`, `prototype`, `critique`.

### Packaging

- Installs as a Claude Code plugin (`mohsen-ux@mohsen`) and, through the same manifests, as a Codex plugin. Every skill carries `agents/openai.yaml` so Codex keeps user-invoked skills behind their command.
