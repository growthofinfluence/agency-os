<p align="center">
  <img src="docs/assets/banner.svg" alt="agency-os: run your agency on a shared brain. Claude Code plus Obsidian, one vault that every session reads and writes." width="100%">
</p>

<h3 align="center">Run your agency on Claude Code and Obsidian.</h3>

<p align="center">
<b>agency-os is a free, open source Claude Code plugin and command line tool that gives a small agency one shared
Obsidian vault as its company memory.</b> Every Claude Code session reads the vault before it works and writes back
as it goes, and a linter keeps it clean, so every teammate and every session starts knowing the clients, the open
loops and the decisions. Standard library Python, no dependencies.<br>
Built by <a href="https://chrisfountoulis.com">Chris Fountoulis</a> at <a href="https://growthofinfluence.com">Growth Of Influence</a>.
</p>

<p align="center">
  <a href="https://github.com/growthofinfluence/agency-os/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/growthofinfluence/agency-os/ci.yml?branch=main&style=for-the-badge&label=CI&labelColor=0D1B4B" alt="CI status"></a>
  <a href="https://github.com/growthofinfluence/agency-os/tags"><img src="https://img.shields.io/github/v/tag/growthofinfluence/agency-os?style=for-the-badge&label=release&labelColor=F5A623&color=0D1B4B" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/growthofinfluence/agency-os?style=for-the-badge&labelColor=F5A623&color=0D1B4B" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/python-3.9%20to%203.13-0D1B4B?style=for-the-badge&labelColor=F5A623&logo=python&logoColor=0D1B4B" alt="Python 3.9 to 3.13">
  <img src="https://img.shields.io/badge/dependencies-none-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="No runtime dependencies">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="Claude Code plugin">
  <br>
  <a href="https://growthofinfluence.com"><img src="https://img.shields.io/badge/built%20by-Growth%20Of%20Influence-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="Built by Growth Of Influence"></a>
  <a href="https://chrisfountoulis.com"><img src="https://img.shields.io/badge/chrisfountoulis.com-Chris%20Fountoulis-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="chrisfountoulis.com"></a>
</p>

<p align="center">
  <a href="#quick-start-60-seconds">Quick start</a> ·
  <a href="#demo">Demo</a> ·
  <a href="#before-and-after">Before and after</a> ·
  <a href="#why-this-exists">Why</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="docs/README.md">Docs</a>
</p>

---

## Contents

- [Quick start (60 seconds)](#quick-start-60-seconds)
- [Demo](#demo)
- [Why this exists](#why-this-exists)
- [Before and after](#before-and-after)
- [Features](#features)
- [How it works](#how-it-works)
- [The vault](#the-vault)
- [Commands](#commands)
- [Configuration](#configuration)
- [Methodology](#methodology)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)
- [Documentation](#documentation)
- [Roadmap](#roadmap)
- [Part of the Growth Of Influence open source family](#part-of-the-growth-of-influence-open-source-family)
- [Learn more and references](#learn-more-and-references)
- [Contributing](#contributing)
- [License](#license)

## Quick start (60 seconds)

You need Python 3.9 or newer and git. Nothing else to install. These commands were run end to end on a
clean machine for this README.

```bash
git clone https://github.com/growthofinfluence/agency-os
python3 agency-os/scripts/agency-os init my-agency --name "Acme Agency"
python3 agency-os/scripts/agency-os lint my-agency/vault --strict
python3 agency-os/scripts/agency-os stats my-agency/vault
```

Expected: `init` prints `35 notes, lint clean`, and `lint` prints `agency-os lint: 35 notes, 196 links, clean`.
You now have `my-agency/vault/` (open it in Obsidian), `my-agency/CLAUDE.md` and
`my-agency/vault-autopilot.md`. Add `--no-examples` for an empty skeleton instead of the fictional agency.
Then inside Claude Code:

```text
/plugin marketplace add growthofinfluence/agency-os
/plugin install agency-os@agency-os
```

Start Claude Code in `my-agency/` and the first thing the session sees is the company. To preview that
briefing without Claude Code, run `agency-os context` from inside `my-agency/`.

> [!TIP]
> Prefer a command on your PATH? `pip install git+https://github.com/growthofinfluence/agency-os`
> and use `agency-os` everywhere below. Python 3.9 or newer, standard library only.

## Demo

<p align="center">
  <img src=".github/assets/demo.svg" alt="Terminal recording: agency-os context prints the session briefing, agency-os stats draws the vault in bars, agency-os lint passes on the example vault and lists planted errors on a broken fixture." width="100%">
</p>

What a session is told at startup (the SessionStart hook, on the bundled example vault):

```text
agency-os: this project's company memory is the Obsidian vault at `template-vault` (35 notes).
Read first: `01 - Company/Vault Guide for Claude Code Sessions.md`.

Open loops: 4 open, 1 overdue (`01 - Company/Open Loops Register.md`).
- OVERDUE Confirm the November ad budget in writing (Sam, due 2026-11-01)
- Send the homepage wireframe for sign-off (Lena, due 2026-11-03)
- Pick the reporting data source for paid social (Jonas, due 2026-11-07)
- Decide whether to restart local SEO in January (Alex, due 2026-12-15)

Recent sessions:
- 2026-10-28 16:05 sam: Added a history line to [[Bluebird Fitness]] and opened a loop in the [[Open Loops Register]], due 2026-11-01, owner Sam.
- 2026-10-27 10:42 jonas: Created [[Monthly Reporting Automation]] from the project template, listed it in the Projects MOC and opened a loop for the data source question.

Vault lint: clean.
```

<details>
<summary><b>Stats and lint output</b> (real output, checked by a test on every CI run)</summary>

`agency-os stats template-vault`:

```text
agency-os stats  template-vault  (Northwind Studio)

  Notes              35   Words            4,156
  Links             196   Link density     5.6 per note
  Orphan rate      0.0%   Hub coverage     100.0%
  Open loops          4   Session entries  2 (latest 2026-10-28)

  By folder
    00 - Home            █▋                   1
    01 - Company         ████████████████████ 12
    02 - Clients         ██████▋              4
    03 - Projects        █████                3
    04 - Knowledge Base  ██████████           6
    05 - Meetings        █████                3
    06 - Resources       █████                3
    08 - Sessions        ███▍                 2
    99 - Archive         █▋                   1

  By type
    hub       ████████████████████ 5
    moc       ████████████████████ 5
    resource  ████████████████████ 5
    sop       ████████████████████ 5
    client    ████████████         3
    decision  ████████             2
    meeting   ████████             2
    project   ████████             2
    session   ████████             2
    tracker   ████████             2
    home      ████                 1
    system    ████                 1

  Most linked
    Open Loops Register           ████████████████████ 17
    Management                    ██████████████████▉  16
    Sales                         ██████████▋          9
    Product                       █████████▍           8
    Monthly Reporting Automation  █████████▍           8
```

`agency-os lint` on the example vault, then on a fixture with planted mistakes:

```text
$ agency-os lint template-vault
agency-os lint: 35 notes, 196 links, clean

$ agency-os lint tests/fixtures/broken-vault
02 - Clients/Client A.md
    12  error    broken-link      [[Missing Project]] does not resolve to any note or file

02 - Clients/Client B.md
        warning  moc              not listed in Clients MOC
        error    no-hub           links to none of the hub nodes (Management, Product, Sales, Marketing)
        warning  orphan           no other note links here
     1  error    frontmatter      type 'customer' is not in the vocabulary

02 - Clients/Shared Name.md
        error    duplicate-title  same note name as 04 - Knowledge Base/Shared Name.md (links become ambiguous)
        warning  moc              not listed in Clients MOC

02 - Clients/Untitled.md
        error    generic-name     'Untitled' says nothing about the subject; rename it
     1  error    frontmatter      missing 'status'
     1  error    frontmatter      date '01/10/2026' is not YYYY-MM-DD

04 - Knowledge Base/Empty Procedure.md
        error    empty            note has no content; fill it or move it to the archive
        error    no-hub           links to none of the hub nodes (Management, Product, Sales, Marketing)

04 - Knowledge Base/Loose Thoughts.md
        warning  moc              not listed in Knowledge Base MOC
        warning  orphan           no other note links here
     1  error    frontmatter      no frontmatter block

04 - Knowledge Base/Shared Name.md
        error    duplicate-title  same note name as 02 - Clients/Shared Name.md (links become ambiguous)

agency-os lint: 15 notes, 23 links, 11 errors, 5 warnings
```

</details>

> [!NOTE]
> The stats and lint blocks are not mockups. `tests/test_readme.py` runs the same commands and fails
> the build if this README drifts from what the CLI prints.

## Why this exists

[Growth Of Influence](https://growthofinfluence.com) is a small digital marketing agency in
Thessaloniki, Greece. Most of its work now runs through Claude Code: client deliverables,
websites, reporting and internal tools. The expensive part was never the model. It was context.
Every new session started from zero and every teammate held a different slice of what the
company knew.

So the company memory moved into one Obsidian vault that every session reads at start and
writes to as it works. In production it holds about 900 notes across clients, projects, SOPs and
decisions, merged from several team members' vaults into one. Session logs are written
automatically on every turn. A linter keeps the graph honest. Client work can be spun out into
standalone scrubbed client vaults. A new session knows who the clients are, what was promised,
what is overdue and why each decision was made before it is asked anything.

Personal second-brain setups are everywhere. Company versions are rare: several people and
many sessions sharing one memory, with rules about what goes where. agency-os is that system
extracted and generalized. You get the vault structure, the protocol, the hooks and the tooling,
with a fictional agency (Northwind Studio) in place of the real one.

## Before and after

| Without a shared vault | With agency-os |
|---|---|
| Each session starts from zero and asks who the client is | The session opens with the vault location, what to read first and the latest sessions |
| A promise made in one chat is forgotten in the next | Open loops live in one register with an owner and a due date, and overdue ones are shouted at session start |
| Every teammate keeps a different slice of what the company knows | One vault in git, one session log file per person per day, so nothing conflicts |
| Notes rot: broken links, empty files, "Untitled" | `agency-os lint` fails the build on broken links, orphans and missing hubs |
| Sharing client work means hand scrubbing it | `agency-os spinout` builds a standalone vault and fails if any other client name survives |

The same example vault, one command each:

```text
$ agency-os loops template-vault --overdue --today 2026-11-05
OVERDUE Confirm the November ad budget in writing  Sam  due 2026-11-01  Bluebird Fitness
OVERDUE Send the homepage wireframe for sign-off  Lena  due 2026-11-03  Acme Bakery Website Relaunch

agency-os loops: 2 open, 2 overdue
```

## Features

| | |
|---|---|
| **A vault with a spine** | Numbered folders, a company node above four hubs (Management, Product, Sales, Marketing) with a tie-breaker order, a MOC per folder, an open loops register, decision records, seven templates, a Home dashboard and Obsidian settings (navy and gold CSS snippet, graph color groups, bookmarks) that look right on first open |
| **Instructions sessions follow** | A `CLAUDE.md` template (identity, hard rules, pointers, "update facts in place, never append") and `vault-autopilot.md`, the capture protocol: what to capture, where each kind goes, how to dedup, how to link |
| **A briefing at every session start** | Where the vault is, what to read first, open and overdue loops, the latest session summaries and the lint state |
| **Session logs that write themselves** | One structured entry per turn (prompt, files changed, summary) with credentials redacted, one file per person per day so teammates never conflict |
| **Checkpoints before compaction** | A long session's history survives the context reset |
| **Lint with real exit codes** | Broken links, orphans, missing hub links, empty and generically named notes, frontmatter schema, duplicate names, MOC membership and an optional no-dash rule. Text, JSON or GitHub annotations; exit `0` / `1` / `2` |
| **A generated index** | Every note with a one line summary, deterministic so CI can check it |
| **Client spinouts** | One client's notes and linked knowledge as a standalone vault. Every other client's name is scrubbed, a denylist applied and credentials redacted, then the output is re-scanned: any survivor fails the run |
| **Optional git sync** | Commit, pull and push every minute, holding back files over 50 MB and credential-shaped lines. launchd and systemd templates included |
| **Zero dependencies** | Standard library Python 3.9 to 3.13 |

## How it works

<p align="center">
  <img src="docs/assets/architecture.svg" alt="Flow: SessionStart briefing from the vault, work, capture, Stop session log, all feeding one Markdown vault in git that vault-sync shares with teammates and that feeds the next briefing." width="100%">
</p>

<details>
<summary>Same flow as a Mermaid diagram</summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#0D1B4B','primaryTextColor':'#ffffff','primaryBorderColor':'#F5A623','lineColor':'#F5A623','secondaryColor':'#FFF4E0','tertiaryColor':'#ffffff'}}}%%
flowchart LR
    A["SessionStart<br/>briefing from the vault"] --> B["Work<br/>CLAUDE.md, Vault Guide, notes"]
    B --> C["Capture<br/>/agency-os:capture"]
    C --> D["Lint and index"]
    D --> E["Stop<br/>session log"]
    B -. "context full" .-> F["PreCompact<br/>checkpoint"]
    E --> V[("Vault<br/>Markdown in git")]
    C --> V
    V --> G["vault-sync<br/>commit, pull, push"]
    G --> H[("Teammates")]
    V --> A
```

</details>

Three hooks do the work. Each reads the hook JSON on stdin and finds the vault by walking up from
the session's folder.

| Hook | Command | Effect |
|---|---|---|
| `SessionStart` | `agency-os context --hook` | Prints the briefing, which Claude Code adds to the session's context |
| `Stop` | `agency-os session-log` | Appends one redacted entry to `08 - Sessions/<date> Sessions, <person>.md` |
| `PreCompact` | `agency-os checkpoint` | Saves a checkpoint note before the context is compacted |

> [!IMPORTANT]
> Every hook exits `0`, even on failure. A broken hook must never stop a session; errors go to
> stderr.

The hook contract and the session log format are in [docs/architecture.md](docs/architecture.md).

## The vault

```text
vault/
├── 00 - Home/            Home dashboard, All Notes Index (generated)
├── 01 - Company/         company node, 4 hubs, Vault Guide, Open Loops Register, Decisions/
├── 02 - Clients/         one note per client + Clients MOC
├── 03 - Projects/        initiatives with an owner and an end + Projects MOC
├── 04 - Knowledge Base/  SOPs and playbooks, grouped by situation + MOC
├── 05 - Meetings/        one note per meeting + MOC
├── 06 - Resources/       tools, glossary, reference + MOC
├── 07 - Templates/       client, project, SOP, decision record, meeting, session log, open loop
├── 08 - Sessions/        written by the hooks, never by hand
├── 99 - Archive/         retired notes; nothing is ever deleted
└── agency-os.json        optional configuration
```

Every note has `tags`, `type`, `status` and `date` frontmatter, an arrow to exactly one hub
(`→ [[Sales]]`) under its title, a one line summary and a `## Related` section last.

## Commands

| Command | What it does |
|---|---|
| `agency-os init DIR [--name N] [--vault-dir D] [--no-examples] [--hooks] [--force]` | Scaffold a vault, `CLAUDE.md` and `vault-autopilot.md`. `--hooks` writes project hooks for use without the plugin; `--force` replaces existing files |
| `agency-os lint [VAULT] [--format json\|github] [--strict] [--quiet] [--ignore CHECKS] [--fix]` | Integrity checks; exit 1 on errors (warnings too with `--strict`). `--ignore` skips named checks, `--fix` first adds notes missing from their MOC |
| `agency-os index [VAULT] [--check] [--stdout]` | Regenerate the All Notes Index, or check it is current |
| `agency-os stats [VAULT] [--format json]` | Size, link density, orphan rate, hub coverage, activity |
| `agency-os loops [VAULT] [--overdue] [--owner NAME] [--today DATE] [--format json]` | Open loops from the register |
| `agency-os spinout VAULT --client NAME --out DIR [--deny TERM] [--denylist FILE] [--depth N] [--force]` | Standalone sanitized client vault, with a leak check |
| `agency-os session-log` | Stop hook: append a session log entry from the payload on stdin |
| `agency-os checkpoint` | PreCompact hook: save a checkpoint note |
| `agency-os context [--hook]` | SessionStart hook: print the briefing |

Plugin skills: `/agency-os:capture`, `/agency-os:open-loops` and `/agency-os:vault-health`.

## Configuration

Optional `agency-os.json` at the vault root. Unknown keys are rejected so a typo cannot quietly
switch a check off.

```json
{
  "name": "Acme Agency",
  "company_hub": "Acme Agency",
  "hubs": ["Management", "Product", "Sales", "Marketing"],
  "forbid_dashes": false,
  "spinout": { "denylist": ["internal margin", "Project Lighthouse"] }
}
```

<details>
<summary><b>Where the hooks look, and how logs are named</b></summary>

<br>

| Setting | Source |
|---|---|
| Every key and its default | [agency_os/config.py](agency_os/config.py) |
| Vault location | Walk up from the session's folder to one with `agency-os.json` (or one level down), or `AGENCY_OS_VAULT` |
| Person in the log file name | `git config user.name`, or `AGENCY_OS_PERSON` |

</details>

## Methodology

agency-os was not designed on a whiteboard. It was extracted from a production agency vault of
about 900 notes that a team uses every day through Claude Code, then generalized until no
business content was left.

| Question | Answer |
|---|---|
| Where the rules come from | Each lint check targets a failure mode seen in the production vault: orphans, broken links, generically named notes, empty notes, notes with no parent hub |
| How it is tested | 104 unit tests over the template vault plus a fixture vault with planted errors, asserted to the exact count (11 errors, 5 warnings) |
| How the hooks are tested | With realistic Claude Code hook payloads and a JSONL transcript that includes tool results, subagent turns and a planted credential |
| How sync is tested | Against a real bare git remote and two clones: rebase, index-only conflicts, real conflicts, held-back secrets |
| Where CI runs | Python 3.9, 3.12 and 3.13 on Ubuntu 24.04, Python 3.12 on macOS, a ruff job, plus a job that installs the package and lints the template vault, a fresh scaffold and a client spinout |
| What was measured | Lint takes about 1 s on a 935-note vault and about 0.2 s on the 35-note template vault |

> [!WARNING]
> Redaction and the spinout scrub are pattern based. They catch the shapes and names they know
> about. Read a client vault once before you share it.

The full write-up, with the limits, is in [docs/methodology.md](docs/methodology.md).

## FAQ

**What is agency-os?** A Claude Code plugin, a small command line tool and a template Obsidian vault that give a
team one shared company memory. It is not a hosted product: everything is Markdown in your own git repository.

**Who is it for?** Agencies and small teams of two to fifty people that already work through Claude Code and are
tired of every session, and every teammate, starting from zero.

**Do I need the plugin or Obsidian?** No to both. The CLI works on its own, and the vault is plain Markdown. The
plugin adds the hooks and skills; Obsidian is only how people browse the graph. See the [FAQ](docs/faq.md).

**Can it leak secrets into the vault or into git?** Session logs redact credential shapes before they touch disk,
and the optional sync holds back credential-shaped lines and files over 50 MB. These are pattern based, so they
catch what they know about. Read [the limits](docs/methodology.md).

**Does it work on Windows?** The CLI and tests are plain Python. The shipped hook commands and sync templates
assume `python3` and a POSIX shell, so Windows needs small edits. Details in the [FAQ](docs/faq.md).

**How is it different from a personal second brain template?** Those serve one person. This serves several people
and many sessions sharing one memory, with rules about what goes where and checks that enforce them.

More answers: [docs/faq.md](docs/faq.md).

## Troubleshooting

| Symptom | Fix |
|---|---|
| `python3: command not found` or Python older than 3.9 | Install Python 3.9 or newer from python.org or your package manager, then rerun |
| `agency-os: command not found` after `pip install` | The scripts folder is not on your PATH. Run `python3 -m agency_os ...` instead, or use `python3 agency-os/scripts/agency-os` from the clone |
| `init` says a file already exists | It never overwrites. Pick a new folder, or add `--force` to replace the files it would create |
| `lint` exits 1 | There are errors (broken link, missing frontmatter and so on). Run `agency-os lint --fix` to add notes missing from their MOC, then fix the rest by hand. Warnings only fail with `--strict` |
| `index --check` fails | The All Notes Index is stale. Run `agency-os index VAULT` and commit the result |
| The session briefing is empty | Start Claude Code inside the project folder, not above it, or set `AGENCY_OS_VAULT` to the vault path. Hooks exit 0 on failure and print errors to stderr |
| Session log file has the wrong person name | Set `AGENCY_OS_PERSON`, or `git config user.name` |

Still stuck? Open an issue with the command, the output and your Python version.

## Documentation

| Guide | What it covers |
|---|---|
| [Docs index](docs/README.md) | Every guide in one place, grouped by what you want to do |
| [Architecture](docs/architecture.md) | The loop, the hook contract, the session log format, the vault model and lint checks |
| [Methodology](docs/methodology.md) | How it was built, how it is tested, what was measured and where it stops |
| [Team setup](docs/team-setup.md) | Several people sharing one vault through git |
| [Client vaults](docs/client-vaults.md) | What a spinout selects, scrubs and verifies |
| [Sync](sync/README.md) | The background git sync and its safety rules |
| [FAQ](docs/faq.md) | Plugin or not, Obsidian or not, speed, secrets, Windows |

## Roadmap

- More `agency-os lint --fix` fixes (MOC membership is done): missing hub arrows on notes with an obvious
  parent, frontmatter defaults.
- A "since your last session" digest per person, built from the session logs.
- A PyPI release, so `pipx install agency-os` replaces the git URL.
- Hook commands that pick `python3`, `python` or `py` automatically, for Windows without edits.

## Part of the Growth Of Influence open source family

Small, dependency free tools from [Growth Of Influence](https://growthofinfluence.com) for running an agency
with AI agents.

| Project | What it does |
|---|---|
| **agency-os** (you are here) | Company memory: a shared vault every Claude Code session reads and writes |
| [agency-guardrails](https://github.com/growthofinfluence/agency-guardrails) | Checks what your agents write before it ships |
| [ai-search-market-map](https://github.com/growthofinfluence/ai-search-market-map) | A researched map of the AI search optimization market (repository going public soon) |

All repositories: [github.com/growthofinfluence](https://github.com/growthofinfluence).

## Learn more and references

**From Growth Of Influence**

- [Claude Code tutorial for marketers](https://growthofinfluence.com/claude-code-tutorial/): the workflow this plugin automates
- [How to build a digital marketing agency](https://growthofinfluence.com/build-digital-marketing-agency/)
- [Agency team structure and remote team management](https://growthofinfluence.com/agency-team-structure-remote-team-management-lean-agency/)
- [Agency scaling](https://growthofinfluence.com/agency-scaling/)
- [AI agents in marketing, 2026](https://growthofinfluence.com/ai-agents-marketing-2026/)

**Pairs with** [agency-guardrails](https://github.com/growthofinfluence/agency-guardrails): agency-os remembers what your company knows, agency-guardrails checks what your agents write before it ships.

**Built on**

- [Claude Code plugins](https://code.claude.com/docs/en/plugins), [hooks](https://code.claude.com/docs/en/hooks) and [skills](https://code.claude.com/docs/en/skills)
- [Obsidian Help](https://help.obsidian.md/), the vault format this uses
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), [Semantic Versioning](https://semver.org/) and the [Citation File Format](https://citation-file-format.github.io/) for this repository itself

**Cite it:** see [CITATION.cff](CITATION.cff), or use GitHub's "Cite this repository" button.
**More open source:** [github.com/growthofinfluence](https://github.com/growthofinfluence)

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. The test
suite runs with nothing to install (`python3 -m unittest discover -s tests`) and the template
vault must stay lint clean. Security reports go to the address in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)

---

<p align="center">
  <img src=".github/assets/footer.svg" alt="agency-os by Growth Of Influence" width="100%">
</p>

<p align="center">
Built by <a href="https://chrisfountoulis.com">Chris Fountoulis</a> at
<a href="https://growthofinfluence.com">Growth Of Influence</a>, where the system it was extracted from runs the company's memory.<br>
More from Growth Of Influence: <a href="https://growthofinfluence.com/website-hosting/">website hosting and care</a> · <a href="https://growthofinfluence.com/ai-agent-companies/">AI agent companies map</a> · <a href="https://growthofinfluence.com/ai-search-optimization-companies/">AI search optimization companies map</a>
</p>
