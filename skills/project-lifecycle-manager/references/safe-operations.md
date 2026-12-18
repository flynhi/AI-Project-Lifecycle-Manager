# Safe Operations

## Allowed by default

- Read repository files, project documentation, manifests, tests, and Git metadata.
- Run non-destructive local inspection, lint, type-check, build, and test commands when dependencies and environment are understood.
- Create or edit project documentation within the user's requested scope.
- Suggest code changes and create isolated working changes when implementation is requested.

## Require explicit authorization

- Delete or move files, remove branches, rewrite Git history, force-push, reset, or clean a working tree.
- Commit, push, merge, publish a release, deploy, or modify production infrastructure/data.
- Install global tools, alter account permissions, expose private data, or send external communications.
- Change licensing, security policy, authentication, authorization, or data-retention behavior.

## Secret handling

- Never include actual secret values in reports or generated docs.
- Refer to variable names and safe placeholders only.
- Do not read secret stores or production credentials unless necessary and explicitly authorized.
- If a secret is discovered in tracked files, report the path and recommend rotation/removal without reproducing the value.

## Git hygiene

- Inspect `git status` before editing.
- Do not discard pre-existing user changes.
- Prefer a feature branch and reviewable diff.
- Never assume a clean working tree.
