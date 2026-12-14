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
- **Tests.** 415 tests pass.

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
