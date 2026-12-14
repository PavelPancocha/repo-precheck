# repo-precheck

repo-precheck is a small read-only checker. It lists what in a repository (or in your
user-level tool settings) is known to run on its own or act as a hook: AI agent hooks and configs,
always-on editor rules, folder-open tasks, install scripts, git hooks, MCP servers, direnv, mise,
Python startup files and symlinks. You get a traffic-light inventory, a plain-language explanation
of each finding, and one verdict, `OK` or `REVIEW`.

It's built for supply-chain attacks on AI coding setups. In those, a cloned or opened
repository carries agent or editor configuration that runs a command on your machine. Cloning alone
normally runs nothing from the repository. Opening the folder in an editor or an AI coding agent can.

> **Early version.** Version 1.1.1 fixes cases where the checker missed commands or lost
> execution details. An `OK` verdict means the checker found no known trap. The scan is
> heuristic and cannot guarantee safety. Read the listed hooks and commands before trusting
> a project. See [Known limitations](#known-limitations).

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

The generic fallback checks unknown tool configs and unfamiliar fields in recognized agent settings.
A hook-like key such as `hooks`, `SessionStart`, `mcpServers` or `postCreateCommand` in an unknown
tool config can trigger a warning (🟠).
[docs/coverage.md](docs/coverage.md) lists the paths for each tool, their sources and the known
gaps.

### What it looks for

- hooks, settings and plugin scripts of AI coding tools (see above)
- always-on agent rules and instruction files with prompt injection or hidden Unicode
- Claude Code status line commands, API key and telemetry helpers, and authentication refresh or export commands
- VS Code tasks with a `runOn` value of `folderOpen` in any letter case
- `package.json` install scripts and project scripts called by hooks or other automatic commands
- devcontainer commands
- `.envrc`
- mise hooks
- Python startup modules (`sitecustomize.py` and `usercustomize.py`) and possible site configuration (`*.pth`)
- husky, `.githooks` and `.git/hooks`
- settings in `.git/config` that make git run programs
- MCP server commands, arguments and environment settings
- GitHub workflows with known delivery actions
- symlinks that leave the repository
- known malicious files and strings (file hashes, strings, loader paths) from published supply-chain campaigns
- deletion of your home folder or of sensitive folders in it (`rm -rf ~`, `rm -rf ~/.ssh`, ...)

A few cases are handled differently:

- Login and credential files are not opened, also not through a symlink. A plain one selected by a check appears as
  🟢 "login or credential file: not opened on purpose". One in a hook or settings location, or a
  symlink to one, is 🟠, because its content was not checked.
- The checker never opens or downloads `.npmrc` because it may contain credentials. Its name
  alone adds no finding. If a command delegates to a project script through npm, pnpm or Yarn,
  the checker flags the command because `.npmrc` can change how the script runs.
- A file that can't be read, or that is not a normal file, is 🟠 "file could not be checked".
- A watched JSON settings file that isn't valid JSON is 🟠 "could not be parsed as JSON".
- A folder that can't be read is 🟠 "folder could not be read". In `tree` mode, a folder that can't be searched for checkouts prints `REVIEW` and exit code 1.
- A config of an unknown tool over 512 KB is 🟠 "too large to check".
- A target that doesn't exist, isn't a folder or can't be read gives `REVIEW` with
  "could not complete the check", never `OK`.

The full list is in the manual checklist in [SKILL.md](SKILL.md).

### Traffic light

| Color | Level | Meaning |
|---|---|---|
| 🟢 | safe / nothing to do | a `.sample` hook, a symlink inside the repository, or a Git hook that only prints text or runs a bare lint/test command such as `eslint .` or `vitest run` (no flags) |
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

For a pinned copy, download `repo-precheck.py` from the v1.1.1 release. Check the download
against the matching SHA-256 in [docs/RELEASE.md](docs/RELEASE.md) before running it.

Remote mode pins GitHub CLI requests to the public GitHub service even when `GH_HOST` is set.
Without the CLI, the checker calls
api.github.com over HTTPS (public repositories only, 60 requests per hour unless `GITHUB_TOKEN` or
`GH_TOKEN` is set). Supply the repository name or root URL and use `--ref` for a branch or commit.
Missing tree data and blobs that fail validation give exit code 2.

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
| `tests/` | offline regression suite, temporary fixture generator and GitHub API simulator |
| `.github/workflows/tests.yml` | runs the regression suite and the self-check on push and pull request |
| `docs/usage.md` | how to use it with different AI tools |
| `docs/coverage.md` | which AI coding tools and paths are checked, with sources |
| `docs/RELEASE.md` | release and tag plan, SHA-256 |
| `docs/how-it-works.svg`, `.png` | diagram |

## Regression tests

Run `PYTHONDONTWRITEBYTECODE=1 python3 tests/run_tool_tests.py` from the project root.
The suite generates temporary repositories and home folders, scans them as data and simulates
GitHub responses offline. Permission tests require a non-root account.

## Known limitations

repo-precheck is a heuristic. It reads files and matches known file locations, keys and command
patterns. It doesn't run the tools it knows about, so it can't see everything they would do.

- **It only knows what is listed.** It checks the paths in [docs/coverage.md](docs/coverage.md) plus
  a generic fallback for config files in dot-folders and agent-named top-level files. A tool, path or
  trick it doesn't know can be missed, and then the result is `OK`. `OK` means no known trap was found.
- **Command checks are static.** The checker keeps arguments, environment settings, script language,
  interpreter and resolved file path together. An incomplete extraction, an unrecognized interpreter
  or a change to how programs are found or loaded (such as `PATH`, `LD_PRELOAD`, `DYLD_*`,
  `NODE_OPTIONS` or `PYTHONPATH`) needs review. Python startup modules always need review, including
  those outside the project root. The checker cannot see which executables or plugins a runner loads.
- **Agent events always need review.** A configured agent hook stays orange even for `echo hi`,
  `eslint .` or a project script that resolves to a formatter. Danger indicators still make it red.
- **Bare runners can be green in Git hooks and package scripts.** The list is `eslint`, `prettier`, `pytest`, `jest`, `vitest`,
  `ruff`, `black` and `tsc`. It allows `ruff check`, `ruff format`, `vitest run` and plain paths
  containing a dot or slash, such as `.`, `src/` and `tests/test.py`. Flags, `--` and other arguments
  need review. Simple `echo`, `printf`, `true`, `:` and `exit` commands can also qualify.
  Chains, redirects, background commands, substitutions and line continuations need review.
  A long base64-like string alone is a warning.
- **Package scripts are followed within the snapshot.** For example, `npm run lint` in a Git hook can be
  green when `lint` runs `eslint .` and no project `.npmrc` or execution override is present.
  The checker follows named scripts for npm, pnpm, yarn and bun
  through the project's `package.json`, including npm's implicit `pre<name>` and `post<name>` scripts.
  A missing or unreadable definition, a cycle or more than eight levels of delegation needs review.
  Global mode has no project manifest. Workspace selection and custom working directories are
  outside this check. Install lifecycle scripts that delegate to project scripts always need review,
  even when the final command is a bare runner. Unreferenced lint and test scripts alone do not trigger a finding.
- **Package manager settings can change what runs.** A custom shell, startup code, Yarn binary or
  plugin, or a pnpm hook file needs review even without an install script. The checker names the
  config in calls through that manager anywhere in the snapshot. It checks selected
  [execution settings](docs/coverage.md#command-checks) and does not simulate workspace selection.
- **Remote links** are followed component by component, including directory links before `..`.
  Unresolved targets, cycles and chains longer than eight links need review.
- **Known indicators are a fixed list.** The malicious file hashes and strings come from published
  reports (see [Sources](#sources)). New variants with other names or contents are not recognized by
  those rules.
- **Login files are not opened.** That keeps your secrets out of the output, but a hook hidden in such
  a file is not seen. A file with a login-file name in a hook or settings location, or a symlink to a
  login file, is a warning (🟠). Hard links to login files can't be detected. Private SSH
  keys (`id_rsa`, `id_ed25519`, `id_ecdsa`, `id_dsa`) and `.env` files such as `.env.local` count too.
- **Size and time limits.** Local reads stop at 2 MB per file. Remote checks skip larger downloads.
  Oversized watched files get a danger finding, or a warning for Markdown and `.pth` files.
  Python processes `.pth` files in site directories. Data files can share that extension.
  The run stops after 120 seconds
  (`REPO_PRECHECK_TIMEOUT`) with `REVIEW` and exit code 2. The time limit needs `SIGALRM`, so it
  doesn't apply on Windows.
- **Skipped folders.** Dependency folders (`node_modules`, `vendor`, `.venv`, ...) are skipped. `tree`
  mode doesn't look for checkouts inside `node_modules`, `.cache` and `.npm`. In `local` mode the git
  metadata of nested checkouts is not checked (use `tree` for that), and submodules are not checked.
- **git config.** The checker reads `.git/config`, worktree configuration and hooks, plus
  `~/.gitconfig` and `~/.config/git/config` in global mode. An inaccessible worktree or submodule
  Git directory needs review. A Husky `core.hooksPath` is quiet only when the scanner visited
  the configured directory. Files pulled in with `[include]` are not followed (that is a
  warning in a repository), and the system-wide git config is not read. External Git directories
  must match a linked worktree or submodule layout. Global settings and hook folders outside the
  selected home directory are reported and skipped.
- **Settings stored elsewhere.** `global` mode doesn't follow `COPILOT_HOME`, `XDG_CONFIG_HOME` or other
  variables that move config folders, and it doesn't read Roo Code or Cline settings kept in VS Code's
  extension storage.
- **TOML.** On Python 3.11 and newer, TOML files are parsed. On 3.9 and 3.10 they are checked with line
  patterns only, so unusual TOML spellings can be missed.
- **YAML.** The checker recognizes common block and inline command keys. It cannot verify all argument
  lists and environment mappings, so commands found by line matching always need review.
  YAML anchors, aliases and tags are not resolved.
- **Output.** Values that look like tokens or passwords are masked, but masking is best effort. Read
  the output before you share it.
- **Tested on Linux.** The checker is tested on Linux with Python 3. macOS and Windows should work but
  are not tested.

## Sources

- Known malicious files and strings: the AIR Research Lab report on the AI Hulud campaign
  (https://www.air.security/blog-posts/ai-hulud, 10 Dec 2026), one source of the indicators.
- Paths and settings of the AI coding tools: the tool documentation linked in [docs/coverage.md](docs/coverage.md).

## License

[MIT](LICENSE) © 2026 Pavel Pančocha
