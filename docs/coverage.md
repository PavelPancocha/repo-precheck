# Tool coverage

repo-precheck finds autorun entries, hooks, MCP servers and agent instruction files of the AI coding
tools below. Each tool is one row of the `TOOLS` table in `repo-precheck.py`: project paths (checked
in `local`, `tree` and `remote`), user paths (checked in `global`) and, per path, a *kind* that picks
the check. Adding a tool means adding a row.

Status:

- **verified**: the paths come from the tool's current official documentation (for Grok CLI, from the
  user guide that ships with the CLI), read in December 2026.
- **partly verified**: the main paths are documented; paths marked *(unverified)* are not, and come
  from third-party write-ups or older docs.

Kinds: **hooks** (a file of hook commands), **settings** (a settings file; its `hooks`, MCP servers and
listed risky keys are checked), **autorun** (a script or config entry the tool runs by itself),
**plugin** (plugin or hook scripts loaded from a folder), **mcp** (MCP server list), **instructions**
(text the agent reads: checked for hidden Unicode, download-and-run commands and prompt injection).

| Tool | Project paths (kind) | User paths (global mode) | Status | Sources |
|---|---|---|---|---|
| Claude Code | `.claude/settings.json`, `settings.local.json` (settings); `.claude/**/hooks.json` (hooks); `.claude/hooks/`, `.claude/plugins/` (plugin); `CLAUDE.md`, `CLAUDE.local.md`, `.claude/**/*.md` (instructions); `.mcp.json` (mcp) | `~/.claude/settings.json`, `settings.local.json`, `CLAUDE.md`, `hooks/`, `skills/`, `plugins/`, `rules/`, `agents/`, `commands/`; `~/.mcp.json`; Claude Desktop `claude_desktop_config.json` | verified | https://code.claude.com/docs/en/settings, https://code.claude.com/docs/en/hooks |
| OpenAI Codex | `.codex/config.toml` (settings); `.codex/**/hooks.json` (hooks); `.codex/hooks/`, `.codex/plugins/` (plugin); `AGENTS.md`, `AGENTS.override.md`, `.agents/**/*.md`, `skills/*/SKILL.md` (instructions) | `~/.codex/config.toml`, `hooks.json`, `hooks/`, `skills/`, `AGENTS.md`, `AGENTS.override.md`; `~/.agents/skills/`, `~/.agents/AGENTS.md` | verified | https://developers.openai.com/codex/config-reference, https://developers.openai.com/codex/hooks, https://agents.md/ |
| Cursor | `.cursor/hooks.json` (hooks); `.cursor/rules/*.mdc`, `.cursorrules` (instructions, always-on check); `.cursor/hooks/`, `.cursor/plugins/` (plugin); `.cursor/mcp.json` (mcp); `.cursor/commands/*.md` (instructions) | `~/.cursor/hooks.json`, `mcp.json`, `rules/`, `hooks/`, `commands/`; Cursor editor `User/settings.json`, `tasks.json`, `keybindings.json` | verified | https://cursor.com/docs/agent/hooks, https://cursor.com/docs/context/rules, https://cursor.com/docs/context/mcp |
| Gemini CLI | `.gemini/settings.json` (settings); `.gemini/**/hooks.json` (hooks); `GEMINI.md`, `.gemini/commands/**/*.toml` (instructions; `!{...}` runs a shell command when the command is used); `gemini-extension.json` (settings) | `~/.gemini/settings.json`, `GEMINI.md`, `hooks/`, `commands/`, `extensions/` | verified | https://geminicli.com/docs/hooks/, https://geminicli.com/docs/cli/custom-commands/, https://geminicli.com/docs/extensions/ |
| Grok CLI | `.grok/hooks/*.json` (hooks); `.grok/config.toml` (settings: `[hooks]`, `[mcp_servers]`, `[plugins]`, `[env]`); `.grok/lsp.json`, `.grok/settings.json` (settings); `.grok/hooks/`, `.grok/plugins/` (plugin); `.grok/rules/*.md`, `.grok/agents/*.md`, `AGENT.md` (instructions). Grok CLI also reads the Claude Code, Cursor and `.mcp.json` files above | `~/.grok/config.toml`, `lsp.json`, `settings.json`, `AGENTS.md`, `hooks/`, `rules/`, `skills/`, `agents/`; plugin files (hooks, MCP, skills, commands, manifests) in `~/.grok/plugins/` and `~/.grok/installed-plugins/` | verified | user guide bundled with Grok CLI 1.0.100 (installed under `~/.grok/docs/`) |
| OpenCode | `opencode.json`, `opencode.jsonc` (settings: `mcp` local commands, `plugin`); `.opencode/plugins/` (plugin, loaded automatically); `.opencode/agents/`, `.opencode/commands/` (instructions); `AGENTS.md` | `~/.config/opencode/opencode.json(c)`, `AGENTS.md`, `plugins/`, `agents/`, `commands/` | verified | https://opencode.ai/docs/config/, https://opencode.ai/docs/plugins/, https://opencode.ai/docs/mcp-servers/, https://opencode.ai/docs/rules/ |
| GitHub Copilot (CLI, cloud agent, VS Code) | `.github/hooks/*.json` (hooks); `.github/copilot/settings.json`, `settings.local.json` (settings, inline hooks); `.github/copilot-instructions.md`, `**/*.instructions.md`, `.github/prompts/*.prompt.md`, `.github/chatmodes/*.md`, `.github/agents/*.md` (instructions); `.vscode/mcp.json` (mcp); `.github/workflows/copilot-setup-steps.yml` (workflow check; it runs on GitHub Actions, not on your machine) | `~/.copilot/copilot-instructions.md`, `instructions/`, `hooks/`, `mcp-config.json`, `settings.json`, `lsp-config.json`, `agents/`, `skills/`; plugin files in `~/.copilot/installed-plugins/` (`COPILOT_HOME` is not followed) | verified | https://docs.github.com/en/copilot/reference/hooks-reference, https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/use-hooks, https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment, https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference, https://code.visualstudio.com/docs/copilot/customization/custom-instructions, https://code.visualstudio.com/docs/copilot/customization/prompt-files |
| JetBrains Junie | `.junie/guidelines.md`, `.junie/guidelines/`, `.junie/rules/`, `.junie/playbook.md`, `AGENTS.md` (instructions); `.junie/mcp/mcp.json` (mcp) | `~/.junie/AGENTS.md`, `~/.junie/mcp/mcp.json` | verified | https://junie.jetbrains.com/docs/guidelines-and-memory.html |
| Cline | `.clinerules` (file or folder), `.cline/rules/`, workflows (instructions); `.clinerules/hooks/` *(unverified location)* (plugin); `cline_mcp_settings.json` (settings) | `~/.cline/rules/`, `workflows/`, `hooks/`, `data/settings/cline_mcp_settings.json`; `~/Documents/Cline/Rules`, `Hooks`, `Workflows` | partly verified | https://docs.cline.bot/features/cline-rules, https://docs.cline.bot/features/hooks |
| Roo Code | `.roo/rules/`, `.roo/rules-<mode>/`, `.roorules`, `.roorules-<mode>`, `.roomodes` (instructions); `.roo/mcp.json` (mcp) | `~/.roo/` (rules folders); the global MCP and mode files live in VS Code extension storage and are not read | verified | https://docs.roocode.com/features/custom-instructions, https://docs.roocode.com/features/mcp/using-mcp-in-roo |
| Continue | `.continue/rules/` (instructions); `.continue/mcpServers/*.yaml` (settings), `*.json` (mcp) | `~/.continue/config.yaml` *(unverified)*, `config.json`, `rules/`, `mcpServers/` | partly verified | https://docs.continue.dev/customize/deep-dives/rules, https://docs.continue.dev/customize/deep-dives/mcp |
| Aider | `.aider.conf.yml` (settings: `lint-cmd`, `test-cmd`) | `~/.aider.conf.yml` | verified | https://aider.chat/docs/config/aider_conf.html |
| Kiro | `.kiro/hooks/*` (hooks); `.kiro/steering/*.md` (instructions); `.kiro/settings/mcp.json` (mcp) | `~/.kiro/hooks/`, `steering/`, `settings/mcp.json` | verified | https://kiro.dev/docs/hooks/, https://kiro.dev/docs/steering/, https://kiro.dev/docs/mcp/configuration/ |
| Amp | `.amp/settings.json(c)` (settings: `amp.mcpServers`; workspace `amp.url`, `amp.proxy`, `amp.dangerously…` are reported); `AGENTS.md` | `~/.config/amp/settings.json(c)`, `AGENTS.md`; `~/.config/AGENTS.md` | verified | https://ampcode.com/manual |
| Goose | `.goosehints` (instructions) | `~/.config/goose/config.yaml` (settings: extensions with `cmd`), `~/.config/goose/.goosehints` | verified | https://goose-docs.ai/docs/guides/context-engineering/using-goosehints/ |
| Crush | `.crushrc`, `crushrc` (autorun: Bash that Crush runs); `crush.json`, `.crush.json` *(unverified names)* (settings: `$(...)` runs when the config loads; MCP; Claude Code compatible hooks) | `~/.config/crush/crushrc`, `~/.local/share/crush/crush.json` | partly verified | https://crush.charm.land/, https://github.com/charmbracelet/crush |
| Qwen Code | `.qwen/settings.json` (settings: `hooks`, `mcpServers`, `tools.discoveryCommand`, `tools.callCommand`); `QWEN.md` (instructions) | `~/.qwen/settings.json`, `QWEN.md`, `skills/` | verified | https://qwenlm.github.io/qwen-code-docs/en/users/configuration/settings/, https://github.com/QwenLM/qwen-code |
| Zed | `.zed/settings.json` (settings: `context_servers`); `.zed/tasks.json` (autorun: tasks with `hooks`, e.g. `create_worktree`); `.rules` and the other instruction files above | `~/.config/zed/settings.json`, `tasks.json`, `AGENTS.md` | verified | https://zed.dev/docs/tasks, https://zed.dev/docs/ai/mcp |
| Augment | `.augment/settings.json`, `settings.local.json` (settings: hooks); `.augment/rules/**` (instructions); `.augment-guidelines` *(unverified)* | `~/.augment/settings.json`, `rules/`, `user-guidelines.md` | partly verified | https://docs.augmentcode.com/cli/hooks, https://docs.augmentcode.com/cli/rules |
| Warp | `WARP.md`, `AGENTS.md` (instructions) | `~/.agents/AGENTS.md` | verified | https://docs.warp.dev/knowledge-and-collaboration/rules |
| Kilo Code | `kilo.json(c)`, `.kilo/kilo.json(c)` (settings: `mcp`); `.kilo/rules/`, `.kilocode/rules/`, workflows (instructions) | `~/.config/kilo/kilo.json(c)` | verified | https://kilocode.ai/docs/advanced-usage/custom-rules, https://kilocode.ai/docs/features/mcp/using-mcp-in-kilo-code |
| Trae | `.trae/rules/` (instructions); `.trae/mcp.json` (mcp) | `~/.trae/user_rules` | verified | https://docs.trae.ai/ide/rules, https://docs.trae.ai/ide/model-context-protocol |
| Firebase Studio (IDX) | `.idx/dev.nix` (autorun: `idx.workspace.onCreate` / `onStart`); `.idx/airules.md`, `airules.md` *(unverified)* (instructions); `.idx/mcp.json` *(unverified)* (mcp) | none | partly verified | https://firebase.google.com/docs/studio/devnix-reference |
| Windsurf / Devin Desktop | `.windsurf/**/hooks.json` *(unverified location)* (hooks); `.windsurfrules`, `.windsurf/rules/`, `.windsurf/workflows/`, `.devin/rules/`, `.devin/workflows/`, `.devin/global_rules.md` (instructions); `.devin/mcp_config.json`, `mcp_config.local.json`, `.windsurf/mcp.json` (mcp) | `~/.devin/rules/`, `global_rules.md`, `~/.config/devin/mcp_config.json`; *(unverified)* `~/.codeium/windsurf/hooks.json`, `mcp_config.json`, `memories/`, `global_workflows/` | partly verified | https://docs.devin.ai/desktop/devin-local/customizations |
| Cursor background agent | `.cursor/environment.json` (autorun: `install`, `start`, `terminals[].command`) | none | unverified: from observed usage, not from official docs found | none |
| Agent skill scripts | scripts (`.sh`, `.py`, `.js`, `.ts`, ...) anywhere under `.<tool>/skills/<skill>/` of Claude Code, Codex, `.agents`, Grok CLI, Gemini CLI, Cursor, Copilot, Qwen Code, OpenCode, Devin, Windsurf, Kiro, Augment, Junie: listed 🟢, 🟠 if they contain download or encoded commands, 🔴 for download-and-run | the same skill folders under the home folder | verified as a folder layout (skills ship helper scripts); behaviour per tool not documented | https://code.claude.com/docs/en/skills |
| Dev Containers | `.devcontainer/devcontainer.json`, `.devcontainer.json` (`initializeCommand` runs on the host, the other `*Command` keys in the container) | none | verified | https://containers.dev/implementors/json_reference/ |
| Agent plugin manifests | `.<tool>-plugin/*.json` (e.g. `.claude-plugin/plugin.json`), `.github/plugin/plugin.json` (settings: MCP servers, hooks) | inside installed plugin folders (see Grok CLI, Copilot) | verified for Claude Code plugins | https://code.claude.com/docs/en/settings |

The checks of the first version stay as they were: VS Code / Cursor / VSCodium tasks, settings and
keybindings, GitHub Actions workflows, `package.json` lifecycle scripts, `.pnpmfile.cjs`, direnv, mise,
git hooks and git config, Python startup files, the known malware loader paths, and any `mcp.json` /
`.mcp.json`.

## Generic fallback (tools not in the table)

- **Config files**: a `.json`, `.jsonc`, `.json5`, `.toml`, `.yaml` or `.yml` file inside a dot-folder (or a
  hidden or agent-named file at the top level) that no row covers is read. It is 🟠 (🔴 if it downloads
  and runs code or references `setup.js`) when it contains a hook-like key (`hooks`, `SessionStart`,
  `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `postCreateCommand`, `postStartCommand`,
  `postAttachCommand`, `initializeCommand`, `preinstall`, `postinstall`, `mcpServers`, `mcp_servers`,
  `context_servers`), a TOML `[hooks]` / `[mcp_servers]` section, or, in dot-folders only, a `command`,
  `cmd`, `exec` or `run` value that looks like a command line. JSON files (and TOML files on Python
  3.11+) are also parsed, so escaped or quoted key names and one-line files count too.
- **Instruction files**: Markdown in a dot-folder under `rules`, `steering`, `instructions`, `prompts`,
  `agents`, `commands`, `guidelines`, `workflows`, `chatmodes` or `memories`, and files named
  `*.instructions.md`, `*.prompt.md`, `*.chatmode.md` or `*.agent.md`, get the instruction checks.
- **Not flagged on purpose**: dependency folders, lockfiles (`package-lock.json`, `pnpm-lock.yaml`,
  `*.lock.json`, `*-lock.yaml`, ...; other names that merely contain "lock" are checked), `tsconfig*.json`, pre-commit and lefthook
  configs, and the dot-folders of CI systems and editors (`.github`, `.gitlab`, `.circleci`, `.idea`,
  `.vscode`, `.husky`, `.yarn`, `.storybook`, ...). Ordinary CI workflows keep their existing checks.
- A symlink does not suppress checks on its target under the target's own name. Size limits apply
  to the resolved file.
- Hidden or agent-named top-level files are candidates too, including `agent.json`, `mcp-servers.json` and
  `hooks.json`.
- A candidate over 512 KB is 🟠 "too large to check" (it is not read). Folders whose name contains
  `cache` are skipped, because tool caches are data, not configuration.
- Key matching is case-sensitive, like the tools themselves (`Hooks` is not `hooks`).

## Not read on purpose

Login and credential files are not opened, in any mode, also not through a file or folder symlink
(or a git `core.hooksPath`) that leads to one: files named `.claude.json`, `.credentials.json`,
`auth.json`, `oauth_creds.json`, `secrets.json`, `.netrc` / `_netrc`, `.git-credentials`, `.pypirc`, `.env`, `.env.*`,
`.npmrc`, `credentials` / `credentials.json` / `.toml` / `.yaml`, `.config/gh/hosts.yml`,
`.docker/config.json`, `.copilot/config.json`, `.gemini/google_accounts.json` and private SSH keys (`id_rsa`, `id_ed25519`,
`id_ecdsa`, `id_dsa`). In `remote` mode they
are not downloaded. When selected, they appear in the inventory as 🟢 "login or credential file: not opened on
purpose". A file with such a name in a hook or settings location (for example `.github/hooks/auth.json`)
and a symlink to a login file are 🟠, because their content was not checked.

## Folders that cannot be read

A folder that cannot be listed (usually no read permission) is 🟠 `folder could not be read` with its
path, in local, tree and global mode, also for watched folders such as `.claude/hooks` (an unreadable
watched *file* is 🟠 as well, and so is a file in a folder that can be listed but not entered, a
broken symlink or a FIFO in a watched place, also in `global` mode). In `tree` mode a folder that could not be searched for git checkouts is
reported as `REVIEW: <folder>: folder could not be searched for git checkouts ...`.

## Known gaps

- Locations marked *(unverified)* may be wrong or incomplete.
- Settings kept in editor extension storage (Roo Code, Cline in VS Code) are not read.
- `COPILOT_HOME`, `XDG_CONFIG_HOME` and other relocation variables are not followed in `global` mode.
- The README's "Known limitations" section lists the limits of the checker as a whole.
- Hosted tools (Copilot cloud agent, Firebase Studio) run in the vendor's environment; the checker
  reports their config files, but what they run there does not touch your machine.
