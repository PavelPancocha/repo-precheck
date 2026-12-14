# repo-precheck

A small, read-only checker that lists everything in a repository (or in your user-level tool
settings) that can run automatically or act as a hook: AI-agent hooks, always-on editor rules,
folder-open tasks, install scripts, git hooks, MCP servers, direnv, mise, Python startup files and
symlinks. It prints a traffic-light inventory and one verdict: `OK` or `POZOR` (Czech for "attention").

It was written with supply-chain campaigns such as **AI Hulud** in mind, where a cloned or opened
repository carries agent or editor configuration that runs a command on your machine. Cloning runs
nothing by itself; opening the folder in an editor or an AI coding agent can.

> **Disclaimer.** repo-precheck is a heuristic, read-only inventory. `OK` means "no known trap
> found", **not** a guarantee that the repository is safe. Always read anything it lists, and treat
> unknown code with normal care.

## How it works

```mermaid
flowchart LR
  subgraph Inputs
    L["local<br/>one folder on disk"]
    T["tree<br/>every git checkout under a folder"]
    G["global<br/>user-level configs of agents, editors, git, MCP"]
    R["remote<br/>GitHub repo via API, no clone"]
  end
  L --> S["Read only<br/>list, read, never execute"]
  T --> S
  G --> S
  R --> S
  S --> F["Look for autorun items and hooks<br/>agent hooks, Cursor rules, VS Code tasks,<br/>install scripts, git hooks, MCP, symlinks,<br/>known AI Hulud indicators"]
  F --> I["Inventory table<br/>one row per item"]
  I --> C1["🟢 inert or harmless"]
  I --> C2["🟠 runs automatically, looks legitimate or unclear"]
  I --> C3["🔴 known indicator, download-and-execute, exfiltration, escape"]
  C1 --> V{"Verdict"}
  C2 --> V
  C3 --> V
  V -->|"only 🟢 or nothing"| OK["OK"]
  V -->|"any 🟠, no 🔴"| PR["POZOR: review"]
  V -->|"any 🔴"| P["POZOR"]
```

![How repo-precheck works](docs/how-it-works.svg)

### Inputs (modes)

| Mode | What it checks |
|---|---|
| `local DIR` | one repository (or folder) already on disk |
| `tree DIR` | every git checkout under a folder, for example `~/code` or `~` |
| `global [HOME]` | user-level configs: `~/.claude`, `~/.gemini`, `~/.cursor`, `~/.codex`, VS Code / Cursor user settings, global git config and hooks, global MCP configs |
| `remote owner/repo [--ref REF]` | a GitHub repository before cloning, read through the GitHub API; nothing is cloned or downloaded as an archive |

"Check my whole computer" means `tree ~` **and** `global`.

### What it looks for

Agent hooks in `.claude/settings.json`, `.gemini/settings.json` and `hooks.json`; Cursor rules with
`alwaysApply` that tell the agent to run commands; VS Code tasks with `"runOn": "folderOpen"`;
`package.json` install scripts; devcontainer commands; `.envrc`; mise hooks; Python startup files
(`sitecustomize.py`, `*.pth`); husky, `.githooks` and `.git/hooks`; settings in `.git/config` that
make git run programs; MCP server commands; GitHub workflows with known delivery actions; prompt
injection in `AGENTS.md`, `CLAUDE.md` and similar files; symlinks that leave the repository; and
known AI Hulud file hashes and strings. The full list is in the manual checklist in [SKILL.md](SKILL.md).

### Traffic light

| Colour | Meaning |
|---|---|
| 🟢 | declared but harmless or inert, for example a `.sample` hook, a symlink inside the repository, a lint/format/test command |
| 🟠 | runs automatically but looks legitimate (a normal build `postinstall`, a SessionStart hook running a repo script), or the content is unclear, hidden or could not be read |
| 🔴 | an AI Hulud indicator, download-and-execute (`curl \| sh`), obfuscation, secret exfiltration, or a symlink pointing outside the repository |

### Verdict

- any 🔴 → `POZOR: <reasons>`
- otherwise any 🟠 → `POZOR: review -- <reasons>` (something runs by itself; read it once)
- otherwise → `OK`

Exit code: 0 = OK, 1 = POZOR, 2 = could not check (also treat as POZOR).

## Quick start

Needs Python 3.9 or newer and nothing else.

```bash
python3 repo-precheck.py local  ~/code/my-project
python3 repo-precheck.py tree   ~/code
python3 repo-precheck.py global
python3 repo-precheck.py remote owner/repo
python3 repo-precheck.py local  ~/code/my-project --plain   # plain text instead of a Markdown table
```

Download a pinned release (replace `<owner>`):

```bash
curl -fsSLO https://raw.githubusercontent.com/<owner>/repo-precheck/v1.0.0/repo-precheck.py
```

Check the download against the SHA-256 in [docs/RELEASE.md](docs/RELEASE.md) before running it.
In `remote` mode, `gh api` is used when the GitHub CLI is installed; otherwise the checker calls
api.github.com over HTTPS (public repositories only, 60 requests per hour unless `GITHUB_TOKEN` or
`GH_TOKEN` is set).

**Run it from a neutral folder, not from inside the repository you are checking**, and do not open
an unchecked repository in an editor or start an AI agent in it first.

## Use with AI coding agents

See [docs/usage.md](docs/usage.md) for Codex, Claude Code, Cursor, Grok, Grok Bot and ChatGPT.
Agent instructions are in [SKILL.md](SKILL.md); [AGENTS.md](AGENTS.md) points agents there.

## Česky

repo-precheck je malý nástroj, který **jen čte** a vypíše všechno, co se v repozitáři nebo v
uživatelském nastavení nástrojů může spustit samo nebo slouží jako hook: hooky AI agentů, stále
zapnutá pravidla editoru, úlohy spouštěné při otevření složky, instalační skripty, git hooky, MCP
servery a symlinky. Režimy: `local` (jedna složka), `tree` (všechny checkouty pod složkou),
`global` (uživatelská nastavení) a `remote` (repozitář na GitHubu přes API, bez klonování).
Každá položka dostane barvu 🟢 / 🟠 / 🔴 a celek verdikt `OK` nebo `POZOR`.

**Upozornění:** jde o heuristický, pouze čtecí výpis. `OK` znamená „nenašla se známá past“,
**nikoli** záruku, že je repozitář bezpečný.

## Files

| File | Purpose |
|---|---|
| `repo-precheck.py` | the checker (Python standard library only) |
| `SKILL.md` | instructions for AI agents, with the same checker embedded |
| `AGENTS.md` | short pointer for agents |
| `docs/usage.md` | how to use it with different AI tools |
| `docs/RELEASE.md` | release and tag plan, SHA-256 |
| `docs/how-it-works.svg`, `.png` | diagram |

## License

[MIT](LICENSE) © 2026 Pavel Pančocha
