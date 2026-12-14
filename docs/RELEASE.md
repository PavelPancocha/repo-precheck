# Release: v1.1.1

Status: prepared, not tagged yet.

## What changed

- **Fixes from an external review of v1.1.0.** Each case below could give `OK` for a risky repository:
  - **Claude settings commands.** `statusLine`, `apiKeyHelper`, `otelHeadersHelper` and the cloud
    credential refresh and export helpers are checked as commands. Settings fields the specific
    handler does not cover still go through the generic check.
  - **Remote symlinks.** Symlink chains are resolved one path part at a time, the way the file system
    does, so a link through a symlinked folder reaches the same file as in local mode.
  - **MCP environment.** Environment variables that change what runs (`LD_PRELOAD`, `PATH`,
    `NODE_OPTIONS`, `PYTHONPATH`, `DYLD_*` and similar) prevent a green rating, in standalone MCP files
    and in MCP definitions inside other settings.
  - **VS Code tasks.** `runOn: folderOpen` is matched without regard to case.
  - **Husky hooks path.** A `core.hooksPath` inside a skipped folder such as `node_modules` is no longer
    treated as a harmless Husky setup; the hooks there are reported.
  - **YAML MCP arguments.** Arguments in YAML MCP definitions are kept. Commands whose full context
    cannot be read need review.
  - **Python startup files.** `sitecustomize.py`, `usercustomize.py` and `.pth` files are judged as Python,
    never with shell rules, and are at least orange.
  - **Interpreters.** A hook with an unusual interpreter path (for example `#!/tmp/custom/sh`) is not green.
  - **External git metadata.** An unreadable external git directory, config or hooks folder is reported
    instead of being listed as checked.
  - **GitHub CLI host.** Remote mode passes `--hostname github.com` to `gh`, so an inherited `GH_HOST`
    cannot redirect it.
- **One record per command.** Each extracted command keeps its executable, arguments, environment,
  interpreter, source and real target together, and one classifier decides its level. A command is
  green only when it was read completely.
- **Project scripts are resolved.** `npm test`, `npm run lint`, `yarn test`, `pnpm run x` and similar
  are judged by what the `package.json` script runs, followed through other scripts (including
  `pre`/`post` scripts) with cycle protection and a depth limit. If the script cannot be resolved, or
  package manager settings (`.yarnrc`, `.yarnrc.yml`, `.pnpmfile.cjs`, `pnpm-workspace.yaml`, or the
  presence of a project `.npmrc`, which is never opened) can change what runs, it is orange. Bare lint
  and test runners stay green.
- **Install hooks.** An automatic install script (`preinstall`, `install`, `postinstall`, `prepare` and
  similar) that calls a project script is never green, for example
  `{"postinstall": "npm test", "test": "node payload.js"}`.
- **Agent hooks** stay orange even for simple commands, as in v1.1.0.
- **Published test suite.** The regression suite is now in `tests/`. Run it with
  `python3 tests/run_tool_tests.py`. It generates its fixtures into a temporary folder at run time,
  because committed copies of risky fixtures would make the repository's own self-check report them.
  A GitHub Actions workflow (`.github/workflows/tests.yml`) runs the suite and the self-check on push
  and pull request.
- **Tests.** 584 tests pass.

The scanner is still a heuristic. `OK` means "nothing obvious found", not a guarantee.

## Steps

1. Final review of the repository contents; confirm the self-check passes:
   `python3 repo-precheck.py local .` → `OK`, and `python3 tests/run_tool_tests.py` ends with `0 failure(s)`.
2. Confirm `repo-precheck.py` is byte-identical to the Python block embedded in `SKILL.md`.
3. Record the SHA-256 of `repo-precheck.py` below.
4. Create an annotated, signed tag on the release commit: `git tag -s v1.1.1 -m "v1.1.1"`
   (or `git tag -a` if no signing key is available).
5. After the repository is published (only with the owner's approval), push the tag and check that
   the raw URL below serves the same file and SHA-256.

## Download command for the announcement

```bash
curl -fsSLO https://raw.githubusercontent.com/PavelPancocha/repo-precheck/v1.1.1/repo-precheck.py && sha256sum repo-precheck.py
```

On macOS use `shasum -a 256 repo-precheck.py` instead of `sha256sum`.

The URL is pinned to the tag `v1.1.1`, not to a branch, so the downloaded file does not change later.

## SHA-256 of repo-precheck.py

```
c37d7cf8ed145155c187f5991cce344f50f5fe700410f1e1a8636fb9395dd377
```

# Release: v1.1.0

Status: released as tag `v1.1.0`.

## What changed

- **Fixes from an independent review.** The review found ways a malicious repository could get past
  some checks, and they are fixed in this version:
  - **Command classification.** A command is only safe (🟢) when it is one simple command.
    Background commands joined with a single `&`, chained, redirected or continued commands,
    shell syntax such as brace expansion or globs, unusual spelling and very long commands need review.
  - **Parsing.** More config files are read as the tools read them: JSON with comments or
    carriage-return line endings, escaped keys, YAML and TOML in more shapes, and instruction files
    with continued lines or quoted options.
  - **Credential masking.** Secret-looking values in commands, arguments and names are masked in
    the output, and credential files and `.env` files are not opened, also not through a chain of links.
  - **Boundaries and symlinks.** Reads stay inside the checked folder, the git directory or the
    selected home. Symlink cycles and links that lead outside are reported instead of followed.
  - **Discovery and limits.** More hook locations are found, including upper-case `.GIT` and
    nested hook folders. Oversized files and missing or unreadable settings are reported instead
    of being skipped silently.
  - **Remote mode.** Missing, incomplete or inconsistent data from GitHub gives "could not
    complete" instead of `OK`. Large files are skipped using the size from the file list, and error
    messages no longer repeat secret values.
- **Policy for lint and test runners.** A bare lint, test or formatter command (`npm test`,
  `pytest`, `eslint .`, `ruff check`) is green, and so are `echo`, `printf`, `true`, `:` and `exit`.
  The same command with a flag or extra argument, or chained with anything else, is orange.
  A long base64-like string on its own stays orange.
- **Global mode and symlinked settings.** If a settings folder in your home directory is a symlink
  to a place outside that home, global mode does not follow it. It lists those settings as
  orange "not checked", so the verdict is `REVIEW`. Run `local` or `tree` on the target folder to
  check them.
- **Tests.** 415 tests passed in the maintainer's suite, which was not yet part of the repository.
  It is published from v1.1.1 on, in `tests/`.

The scanner is still a heuristic. `OK` means "nothing obvious found", not a guarantee.

## Steps

1. Final review of the repository contents; confirm the self-check passes:
   `python3 repo-precheck.py local .` → `OK`.
2. Confirm `repo-precheck.py` is byte-identical to the Python block embedded in `SKILL.md`.
3. Record the SHA-256 of `repo-precheck.py` below.
4. Create an annotated, signed tag on the release commit: `git tag -s v1.1.0 -m "v1.1.0"`
   (or `git tag -a` if no signing key is available).
5. After the repository is published (only with the owner's approval), push the tag and check that
   the raw URL below serves the same file and SHA-256.

## Download command for the announcement

```bash
curl -fsSLO https://raw.githubusercontent.com/PavelPancocha/repo-precheck/v1.1.0/repo-precheck.py && sha256sum repo-precheck.py
```

On macOS use `shasum -a 256 repo-precheck.py` instead of `sha256sum`.

The URL is pinned to the tag `v1.1.0`, not to a branch, so the downloaded file does not change later.

## SHA-256 of repo-precheck.py

```
17ab8fbbf5dc44ab462bf15ad0ce393381b4a30c78b88e25f7a17d1bd884be3a
```

# Release: v1.0.0

Status: released as tag `v1.0.0`.

## Steps

1. Final review of the repository contents; confirm the self-check passes:
   `python3 repo-precheck.py local .` → `OK`.
2. Confirm `repo-precheck.py` is byte-identical to the Python block embedded in `SKILL.md`.
3. Record the SHA-256 of `repo-precheck.py` below.
4. Create an annotated, signed tag on the release commit: `git tag -s v1.0.0 -m "v1.0.0"`
   (or `git tag -a` if no signing key is available).
5. After the repository is published (only with the owner's approval), push the tag and check that
   the raw URL below serves the same file and SHA-256.

## Download command for the announcement

```bash
curl -fsSLO https://raw.githubusercontent.com/PavelPancocha/repo-precheck/v1.0.0/repo-precheck.py && sha256sum repo-precheck.py
```

On macOS use `shasum -a 256 repo-precheck.py` instead of `sha256sum`.

The URL is pinned to the tag `v1.0.0`, not to a branch, so the downloaded file does not change later.

## SHA-256 of repo-precheck.py

```
d9087f14f913f8a1e9b3fd4f6a07ca334b534a4193aca78d059e6b2462b5c732
```
