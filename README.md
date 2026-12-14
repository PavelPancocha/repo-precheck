# repo-precheck

repo-precheck is a small read-only checker. It lists everything in a repository (or in your
user-level tool settings) that can run on its own or act as a hook: AI agent hooks and configs,
always-on editor rules, folder-open tasks, install scripts, git hooks, MCP servers, direnv, mise,
Python startup files and symlinks. You get a traffic-light inventory, a plain-language explanation
of each finding, and one verdict, `OK` or `REVIEW`.

It's built for supply-chain attacks on AI coding setups. In those, a cloned or opened
repository carries agent or editor configuration that runs a command on your machine. Cloning alone
runs nothing. Opening the folder in an editor or an AI coding agent can.

> **Early version.** An independent review found ways a malicious repo can get past some checks,
> so an `OK` result is not a guarantee. Fixes are coming in v1.1.0. Until then, treat `OK` as
> "nothing obvious found" and still read the hook files yourself.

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
  S --> F["Look for autorun items and hooks<br/>AI tool hooks and configs, agent rules, VS Code tasks,<br/>install scripts, git hooks, MCP, symlinks,<br/>known malicious files and strings"]
  F --> I["Inventory table<br/>one row per item"]
  I --> C1["🟢 safe / nothing to do"]
  I --> C2["🟠 warning / potential danger"]
  I --> C3["🔴 danger"]
  C1 --> V{"Verdict"}
  C2 --> V
  C3 --> V
  V -->|"only 🟢 or nothing"| OK["OK"]
  V -->|"any 🟠, no 🔴"| PR["REVIEW"]
  V -->|"any 🔴"| P["REVIEW"]
```

![How repo-precheck works](docs/how-it-works.svg)

### Inputs (modes)

| Mode | What it checks |
|---|---|
| `local DIR` | one repository (or folder) already on disk |
| `tree DIR` | every git checkout under a folder, for example `~/code` or `~` |
| `global [HOME]` | user-level configs of AI coding tools, VS Code / Cursor user settings, global git config and hooks, global MCP configs |
| `remote owner/repo [--ref REF]` | a GitHub repository before cloning, read through the GitHub API. Nothing is cloned or downloaded as an archive. |

"Check my whole computer" means `tree ~` **and** `global`.

### Supported AI coding tools

The checker knows the config files of many AI coding tools, in repositories and in `global` mode:
Claude Code, Codex, Cursor, Gemini CLI, Grok CLI, OpenCode, GitHub Copilot, Junie, Roo Code, Aider,
Kiro, Amp, Goose, Qwen Code, Zed, Warp, Kilo Code, Trae and Dev Containers. Cline, Continue, Crush,
Augment, Firebase Studio and Windsurf / Devin Desktop are only partly covered, because some of their
paths aren't documented. It also checks agent skill scripts, Cursor background agent settings
(`.cursor/environment.json`) and plugin manifests.

Tools it doesn't know are checked by a generic fallback. A config file in a dot-folder with
hook-like keys (`hooks`, `SessionStart`, `mcpServers`, `postCreateCommand`, ...) is at least 🟠.
[docs/coverage.md](docs/coverage.md) lists the paths for each tool, their sources and the known
gaps.

### What it looks for

- hooks, settings and plugin scripts of AI coding tools (see above)
- always-on agent rules and instruction files with prompt injection or hidden Unicode
- VS Code tasks with `"runOn": "folderOpen"`
- `package.json` install scripts
- devcontainer commands
- `.envrc`
- mise hooks
- Python startup files (`sitecustomize.py`, `*.pth`)
- husky, `.githooks` and `.git/hooks`
- settings in `.git/config` that make git run programs
- MCP server commands
- GitHub workflows with known delivery actions
- symlinks that leave the repository
- known malicious files and strings (file hashes, strings, loader paths) from published supply-chain campaigns
- deletion of your home folder or of sensitive folders in it (`rm -rf ~`, `rm -rf ~/.ssh`, ...)

A few cases are handled differently:

- Login and credential files are never opened. They show up as 🟢 "login or credential file: not opened on purpose".
- A folder that can't be read is 🟠 "folder could not be read". In `tree` mode, a folder that can't be searched for checkouts prints `REVIEW` and exit code 1.
- A config of an unknown tool over 512 KB is 🟠 "too large to check".
- A target that doesn't exist, isn't a folder or can't be read gives `REVIEW` with
  "could not complete the check", never `OK`.

The full list is in the manual checklist in [SKILL.md](SKILL.md).

### Traffic light

| Color | Level | Meaning |
|---|---|---|
| 🟢 | safe / nothing to do | declared but harmless or inert, for example a `.sample` hook, a symlink inside the repository, a lint/format/test command |
| 🟠 | warning / potential danger | runs automatically but looks legitimate (a normal build `postinstall`, a SessionStart hook running a repo script), or the content is unclear, hidden or could not be read |
| 🔴 | danger | downloads and runs code (`curl \| sh`), obfuscated code, sends secrets out, a symlink pointing outside the repository, or a file or string known to be malicious |

### Verdict

- Any 🔴 gives `REVIEW: <reasons>`.
- Otherwise, any 🟠 gives `REVIEW: <reasons>`. Something runs by itself, so read it once.
- Otherwise the verdict is `OK`.

Exit codes are 0 for `OK`, 1 for `REVIEW`, and 2 when the check could not be completed. That
happens when the target could not be checked, when the run hit its time limit of 120 seconds
(you can change it with `REPO_PRECHECK_TIMEOUT`, a whole number of seconds), or when the command line was wrong. Treat 2 as
`REVIEW` too.

## Quick start

Needs Python 3.9 or newer and nothing else.

```bash
python3 repo-precheck.py local  ~/code/my-project
python3 repo-precheck.py tree   ~/code
python3 repo-precheck.py global
python3 repo-precheck.py remote owner/repo
python3 repo-precheck.py local  ~/code/my-project --plain   # plain text instead of a Markdown table
```

Download a pinned release:

```bash
curl -fsSLO https://raw.githubusercontent.com/PavelPancocha/repo-precheck/v1.0.0/repo-precheck.py
```

Check the download against the SHA-256 in [docs/RELEASE.md](docs/RELEASE.md) before running it.
In `remote` mode, the checker uses `gh api` when the GitHub CLI is installed. Otherwise it calls
api.github.com over HTTPS (public repositories only, 60 requests per hour unless `GITHUB_TOKEN` or
`GH_TOKEN` is set).

**Run it from a neutral folder, not from inside the repository you're checking.** And don't open
an unchecked repository in an editor or start an AI agent in it before you've checked it.

## Use with AI coding agents

See [docs/usage.md](docs/usage.md) for Codex, Claude Code, Cursor, Grok CLI, Grok Bot, ChatGPT and
other tools. Agent instructions are in [SKILL.md](SKILL.md), and [AGENTS.md](AGENTS.md) points agents
there.

## Files

| File | Purpose |
|---|---|
| `repo-precheck.py` | the checker (Python standard library only) |
| `SKILL.md` | instructions for AI agents, with the same checker embedded |
| `AGENTS.md` | short pointer for agents |
| `docs/usage.md` | how to use it with different AI tools |
| `docs/coverage.md` | which AI coding tools and paths are checked, with sources |
| `docs/RELEASE.md` | release and tag plan, SHA-256 |
| `docs/how-it-works.svg`, `.png` | diagram |

## Sources

- Known malicious files and strings: the AIR Research Lab report on the AI Hulud campaign
  (https://www.air.security/blog-posts/ai-hulud, 10 Dec 2026), one source of the indicators.
- Paths and settings of the AI coding tools: the tool documentation linked in [docs/coverage.md](docs/coverage.md).

## License

[MIT](LICENSE) © 2026 Pavel Pančocha
