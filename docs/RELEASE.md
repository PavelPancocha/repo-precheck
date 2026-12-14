# Release plan: v1.0.0

Status: planned. The tag does not exist yet, and nothing has been published.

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

Replace `<owner>` with the GitHub owner (probably `PavelPancocha`):

```bash
curl -fsSLO https://raw.githubusercontent.com/<owner>/repo-precheck/v1.0.0/repo-precheck.py && sha256sum repo-precheck.py
```

On macOS use `shasum -a 256 repo-precheck.py` instead of `sha256sum`.

The URL is pinned to the tag `v1.0.0`, not to a branch, so the downloaded file does not change later.

## SHA-256 of repo-precheck.py

```
6c382392d300dd76cc65ea0e40d61fad73ea800c0d8b7fafd0e2fe182d4e2ffd
```

If the file changes before tagging, update this value.
