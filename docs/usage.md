# Using repo-precheck with AI tools

repo-precheck is a Python 3 script plus instructions for an AI agent ([SKILL.md](../SKILL.md)).
There are two ways to use it:

1. **Run it yourself** in a terminal: `python3 repo-precheck.py local <folder>` (see the README).
2. **Ask an AI agent** that can run commands on your computer to follow `SKILL.md` and run the checker.

The checker only reads files. The AI coding tools whose settings it checks are listed in
[coverage.md](coverage.md). Whichever tool you use, start it from a neutral folder, not from
inside the repository being checked, and do not open an unchecked repository in an editor first.

The notes below describe what each tool can generally do. Features change often and depend on your
plan and settings, so treat the per-tool details as guidance and check them in the tool you use.
Only the checker itself was tested (on Linux, with Python 3).

## What works where

| Tool | Sees your local disk? | local / tree / global | remote |
|---|---|---|---|
| Codex (CLI / local agent) | yes, if it is allowed to run commands | yes | yes, if it has network access |
| Claude Code (CLI / desktop / IDE) | yes, if it is allowed to run commands | yes | yes, if it has network access |
| Cursor (agent in the IDE or CLI) | yes, if it is allowed to run commands | yes | yes, if it has network access |
| Grok CLI | yes, if it is allowed to run commands | yes | yes, if it has network access |
| GitHub Copilot CLI, Gemini CLI, OpenCode, Qwen Code (terminal agents) | yes, if it is allowed to run commands | yes | yes, if it has network access |
| Grok (web / app) | no | only if you paste or upload the files | only if the session can fetch from GitHub or run code; otherwise paste file contents |
| Grok Bot (assistant with its own computer) | its own computer; your computer only if connected | on the computer it can access | yes, if it has network access |
| ChatGPT desktop app | depends on the app and permissions; some versions can work with local folders | only where local access exists | yes, if it has network access |
| ChatGPT (web) | no | only if you paste or upload the files | only if the session can browse or run code; otherwise paste file contents |

## Codex, Claude Code, Cursor, Grok CLI and other terminal agents

These tools can run shell commands on your machine, usually after asking for permission.

1. Put `repo-precheck.py` and `SKILL.md` somewhere outside the repository you want to check
   (for example `~/tools/repo-precheck/`).
2. Optionally make the skill available to the tool. Claude Code reads skills from
   `.claude/skills/<name>/SKILL.md` or `~/.claude/skills/<name>/SKILL.md`. Codex and Cursor read
   `AGENTS.md` in a project; Gemini CLI reads `GEMINI.md`, Qwen Code `QWEN.md`, and Copilot CLI and
   OpenCode also read `AGENTS.md`. If you are not sure, just tell the agent where `SKILL.md` is.
3. Ask, for example:
   - "Using repo-precheck, check `~/code/some-project`."
   - "Check all repositories in `~/code`."
   - "Check my whole computer" (runs `tree ~` and `global`).
   - "Is `owner/repo` on GitHub safe to clone?"
4. Read the verdict and the inventory. For 🟠 items, read the listed files; do not open a repository
   with 🔴 in an editor or agent.

Do **not** install this as a hook or autorun rule of the agent. It is meant to be run on request.

## Grok Bot

An assistant that works on its own computer can run the checker there: on repositories stored on
that computer, or in `remote` mode against GitHub. It can check repositories on your own computer
only if that computer is connected to it. Ask it the same way as above.

## Grok on the web and ChatGPT on the web

Web chats cannot see your local disk. There:

- **remote mode** works only if the chat can fetch GitHub content or run code. If it can run code,
  give it `repo-precheck.py` (paste or upload) and ask it to check `owner/repo`. If it can only
  browse, ask it to follow the manual checklist in `SKILL.md` and read the relevant files
  (`.claude/settings.json`, `.cursor/rules/`, `.vscode/tasks.json`, `package.json`, workflows, ...).
- **local files**: upload or paste the configuration files and ask the chat to review them with the
  manual checklist in `SKILL.md`. This is a partial check; it cannot see files you did not provide.

## ChatGPT desktop

Depending on the version and permissions, the desktop app may be able to work with local folders or
run code. Where it can, use it like the local agents above. Where it cannot, use the web approach.

## Pasted or uploaded files

If you review files by hand or in a chat, use the manual checklist at the end of `SKILL.md`.
Never paste secrets or credential files into a chat.
