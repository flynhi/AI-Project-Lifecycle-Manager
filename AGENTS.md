# Agent Instructions

## Project
AI Project Lifecycle Manager is a portable, repository-first Agent Skill for AI coding agents. Its canonical package is `skills/project-lifecycle-manager/`.

## Read first
1. `README.md`
2. `skills/project-lifecycle-manager/SKILL.md`
3. The relevant workflow reference in `skills/project-lifecycle-manager/references/`
4. `docs/ARCHITECTURE.md`
5. `docs/PROJECT_STATUS.md`
6. `docs/HANDOVER.md`

## Source of truth
- Treat repository files, source, tests, CI results, and Git metadata as primary evidence.
- Conversation history is optional context, never a substitute for repository evidence.
- Use `VERIFIED`, `DOCUMENTED`, `ASSUMED`, `UNKNOWN`, and `PROPOSED` accurately.
- Do not mark a capability `COMPLETED` unless its acceptance criteria have evidence.

## Architecture and conventions
- Keep the core agent-independent.
- Keep host-specific installation and invocation guidance in `docs/INSTALLATION.md` or thin integration guides.
- Keep workflow details in `skills/project-lifecycle-manager/references/`; do not duplicate them in adapters.
- Prefer progressive disclosure and concise templates.
- Update canonical documents rather than creating competing copies.
- Keep documentation links relative where possible.
- Use stable requirement and work-item IDs when tracking scope.

## Validation
Run from the repository root:
```bash
python scripts/validate_skill.py
```
Run the fixture tests:
```bash
cd examples/sample-project
python -m unittest discover -s tests -v
```
Do not claim these commands passed unless they were actually run. The latest recorded CI run at handover time passed both checks; see `docs/PROJECT_STATUS.md`.

## Safety
- Preserve existing user changes and inspect Git status before editing.
- Do not expose secrets or credential values.
- Do not delete, rename, reset, rebase, force-push, commit, push, merge, release, or deploy without explicit authorization for the specific action.
- Do not install or upgrade dependencies unless authorized.
- Do not run production or destructive operations.
- Make small, reviewable changes and report exactly what changed.

## Git conventions
- Commit messages follow Conventional Commits as used in history: `feat:`, `fix:`, `docs:`, `ci:`, `test:`.
- Work on a feature branch and open a PR to `main`; never commit directly to `main`.
- Update `CHANGELOG.md` (Unreleased) for user-facing changes.

## Do not change without owner approval
- Skill name or directory (`project-lifecycle-manager`), frontmatter fields, label sets, safety rules.
- Accepted decisions in `docs/DECISIONS.md`.
- Branch history, releases and tags, repository visibility.

## Related repository
`flynhi/agent-architect` holds a separate skill (`work-start`) by the same owner. It is not a dependency of this repository. Do not copy its content here or change it from this repository's tasks.

## Current priority
Complete manual behavioral compatibility testing of all five workflows in Codex, Claude Code, and Antigravity using `docs/compatibility/RUN_GUIDE.md`. Record each run in `docs/compatibility/` and list it in `docs/TESTING.md`. Do not claim cross-agent compatibility until this is done.
