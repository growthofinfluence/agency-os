<p align="right"><a href="README.md">Back to the docs index</a></p>

# Repository metadata to apply

Settings that live in GitHub, not in the code. A maintainer applies these once in
Settings, General (or with `gh repo edit`).

## Description (350 characters max)

```text
Run your agency on Claude Code and Obsidian: one shared vault every session reads and writes, with lint, session logs, an open loops register and client spinouts. Claude Code plugin and CLI, standard library Python, no dependencies.
```

## Website

```text
https://growthofinfluence.com
```

## Topics (20)

```text
claude-code
claude-code-plugin
claude
anthropic
obsidian
obsidian-vault
second-brain
knowledge-base
knowledge-management
ai-agents
agency
marketing-agency
automation
cli
python
markdown
linter
hooks
developer-tools
open-source
```

Command line version:

```bash
gh repo edit growthofinfluence/agency-os \
  --description "Run your agency on Claude Code and Obsidian: one shared vault every session reads and writes, with lint, session logs, an open loops register and client spinouts. Claude Code plugin and CLI, standard library Python, no dependencies." \
  --homepage "https://growthofinfluence.com" \
  --add-topic claude-code,claude-code-plugin,claude,anthropic,obsidian,obsidian-vault,second-brain,knowledge-base,knowledge-management,ai-agents,agency,marketing-agency,automation,cli,python,markdown,linter,hooks,developer-tools,open-source
```

## Social preview

Upload `docs/assets/social-preview.png` (1280 by 640) at Settings, General, Social preview.

## Other settings worth checking

- Features: Issues on, Discussions optional, Wikis off, Projects off.
- Pin the repository on the organization profile.
- Branch protection on `main`: require the CI checks (tests, template vault lint, ruff) before merge.
- Security: private vulnerability reporting on, Dependabot alerts on, secret scanning and push protection on.
- Cut a release after merging so the release badge shows a version.
