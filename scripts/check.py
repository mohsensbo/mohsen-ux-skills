#!/usr/bin/env python3
"""Check that every skill is consistent across the repo.

Run before committing and in CI:  python3 scripts/check.py
Needs PyYAML (pip install pyyaml), the same YAML rules skill installers use.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
failures = []


def fail(where, message):
    failures.append(f"{where}: {message}")


skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
names = [p.name for p in skills]

plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
listed = sorted(Path(s).name for s in plugin.get("skills", []))
if listed != names:
    fail("plugin.json", f"skills array {listed} does not match skills/ {names}")

marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
entry = marketplace["plugins"][0]
if entry["name"] != plugin["name"] or entry.get("version") != plugin["version"]:
    fail("marketplace.json", "plugin name or version differs from plugin.json")

readme = (ROOT / "README.md").read_text()
readme_ar = (ROOT / "README.ar.md").read_text()
if not (ROOT / "CONTRIBUTING.ar.md").exists():
    fail("CONTRIBUTING.ar.md", "missing Arabic contributing guide")
router = (ROOT / "skills/ask-mohsen/SKILL.md").read_text()

for skill in skills:
    name = skill.name
    where = f"skills/{name}"
    text = (skill / "SKILL.md").read_text()

    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
    if not match:
        fail(where, "SKILL.md has no frontmatter block")
        continue
    try:
        front = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as error:
        fail(where, f"frontmatter does not parse: {str(error).splitlines()[0]}")
        continue
    if front.get("name") != name:
        fail(where, f"name '{front.get('name')}' differs from the folder name")
    if not str(front.get("description", "")).strip():
        fail(where, "missing description")
    user_invoked = front.get("disable-model-invocation") is True

    codex = skill / "agents/openai.yaml"
    if not codex.exists():
        fail(where, "missing agents/openai.yaml")
    else:
        meta = yaml.safe_load(codex.read_text()) or {}
        implicit = (meta.get("policy") or {}).get("allow_implicit_invocation", True)
        if user_invoked and implicit is not False:
            fail(where, "user-invoked but openai.yaml allows implicit invocation")
        if not user_invoked and implicit is False:
            fail(where, "model-invoked but openai.yaml blocks implicit invocation")

    if not (ROOT / f"docs/{name}.md").exists():
        fail(where, f"missing docs/{name}.md")
    if not (ROOT / f"docs/ar/{name}.md").exists():
        fail(where, f"missing Arabic page docs/ar/{name}.md")
    if f"docs/ar/{name}.md" not in readme_ar:
        fail("README.ar.md", f"no reference to docs/ar/{name}.md")
    if f"docs/{name}.md" not in readme:
        fail("README.md", f"no reference to docs/{name}.md")
    if name != "ask-mohsen" and name not in router:
        fail("skills/ask-mohsen", f"router never mentions {name}")

for path in [*ROOT.glob("skills/**/*.md"), *ROOT.glob("docs/**/*.md"), *ROOT.glob("*.md")]:
    if "—" in path.read_text():
        fail(str(path.relative_to(ROOT)), "contains an em dash; rewrite the sentence")

if failures:
    print("\n".join(failures))
    print(f"\n{len(failures)} problem(s) found.")
    sys.exit(1)
print(f"All {len(skills)} skills are consistent.")
