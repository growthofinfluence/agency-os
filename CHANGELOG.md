# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- README landing page: one sentence answer at the top, 60 second quick start, before and after table, FAQ,
  Troubleshooting and a "Growth Of Influence open source family" section.
- Self-contained SVG banner and flow diagram in `docs/assets/` (system font stack, navy and gold), and a
  1280 by 640 `docs/assets/social-preview.png`.
- `docs/README.md` (docs index) and `docs/REPO-METADATA.md` (recommended description, homepage, topics).
- `ruff` configuration in `pyproject.toml` and a `ruff` CI job (installed in CI only).
- Python 3.13 in the CI test matrix, a CODEOWNERS file and a ruff checkbox in the pull request template.
- Unit tests for the configuration loader (`config.py`) and the terminal helpers (`term.py`).

### Changed

- CONTRIBUTING lists the ruff step and the Python 3.13 CI entry.
- Removed one unused import in `tests/test_cli.py`.
- README: the command table now lists every flag the CLI accepts (`init --vault-dir --force`, `lint --quiet --ignore`, `index --stdout`, `loops --today --format`, `spinout --deny --denylist --depth --force`).
- Documentation: American English throughout, test counts updated, stray spaces before commas and colons removed, one misspelling fixed.

## [0.2.0] - 2026-11-30

### Added

- `agency-os lint --fix`: before linting, adds every note missing from its folder's MOC to that MOC, under one
  marked heading. Running it twice adds nothing; notes are linked by path when their name is ambiguous.

### Changed

- Every repository URL, badge, install command and citation now points at `growthofinfluence/agency-os`.
- README: added "Learn more and references" with links to the Growth Of Influence guides, the sources this is built on, and agency-guardrails.
- Package and citation metadata list Growth Of Influence as an author and link to the website.

## [0.1.0] - 2026-10-30

First public release.

### Added

- Template vault for a fictional agency, Northwind Studio: numbered folders, a company node
  above four hubs (Management, Product, Sales, Marketing), MOCs, a Vault Guide for Claude Code
  sessions, an open loops register, decision records, example clients, projects, meetings and
  session logs, seven templates, and Obsidian settings with a navy and gold CSS snippet.
- `CLAUDE.md` template and `vault-autopilot.md`, the capture protocol.
- `agency-os` CLI, standard library only, Python 3.9 to 3.13:
  - `init` scaffolds a vault, `CLAUDE.md` and the protocol, optionally without examples or with
    project hooks;
  - `lint` checks broken links, orphans, hub links, empty and generic notes, frontmatter,
    duplicates, MOC membership and an optional dash rule, with text, JSON or GitHub Actions
    annotation output and exit codes;
  - `index` generates a deterministic All Notes Index, with `--check` for CI;
  - `stats` reports size, link density, orphan rate, hub coverage and activity;
  - `loops` lists open and overdue loops;
  - `spinout` builds a standalone sanitized client vault and fails on any leak;
  - `session-log`, `checkpoint` and `context` back the Claude Code hooks.
- Claude Code plugin: SessionStart briefing, Stop session log, PreCompact checkpoint, and the
  `capture`, `open-loops` and `vault-health` skills, and a plugin icon. The repository is also a
  single-plugin marketplace.
- `sync/`: git sync script that holds back large files and credential-shaped lines and resolves
  conflicts that only touch the generated index, with launchd and systemd templates and an
  installer.
- Documentation: architecture, team setup, client vaults, FAQ.

[0.1.0]: https://github.com/growthofinfluence/agency-os/releases/tag/v0.1.0
[Unreleased]: https://github.com/growthofinfluence/agency-os/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/growthofinfluence/agency-os/compare/v0.1.0...v0.2.0
