# Changelog

All notable changes to this project are documented here.

## Unreleased

- Record Windows compatibility runs for Claude Code (fresh sessions, explicit and auto-selected), Codex CLI and Antigravity IDE in `docs/compatibility/`.
- Audit and sync now require running the documented test command (skip only if it would modify tracked files, need network access, or install dependencies). Earlier wording: the workflows said to run the documented test command, and sync is limited to documentation records (no code, test, comment or README edits), after Codex skipped tests and edited code during sync.
- Record the first cross-agent test run (Claude Code, 5 workflows) in `docs/compatibility/`.
- Add a cross-agent run guide and `scripts/plm-test.sh` helper for Codex, Antigravity and Claude Code.
- Add a sync scenario to `docs/TESTING.md`.
- Correct Antigravity global skill paths: the IDE reads `~/.gemini/config/skills/`, not `~/.agents/skills/`.
- Add `.gitignore` to the sample project so test runs leave standalone copies clean.
- Update status, handover, roadmap and known issues after PR #1 was squash-merged to `main`.

### Handover package (merged via PR #2 into PR #1)


- Add a full project requirements and technical handover documentation set.
- Add repository-level `AGENTS.md` instructions.
- Record current project status, roadmap, known issues, decisions, setup, and handover.
- Clarify that API and database documentation are not applicable to the current skill-package architecture.
- Record successful CI validation for the current pull-request head; manual cross-agent testing remains pending.
- Align FRD requirement IDs with the PRD (FR-001 to FR-010).
- Add `.gitignore` for Python bytecode caches and local environment files.
- Document the companion `agent-architect` repository in the handover.

### Foundation (PR #1, merged to `main` 2026-12-18; not yet released or tagged)

- Add the universal project lifecycle skill core.
- Define init, audit, handoff, takeover, and sync workflows.
- Add reusable project context, status, roadmap, and handover templates.
- Document safe operating principles and evidence-based status reporting.
- Add a repository validator for skill metadata, required files, and local Markdown links.
- Add GitHub Actions CI and unit-test execution for the sample project.
- Add a sample task-tracker fixture and manual workflow evaluation guide.
- Document current Codex, Claude Code, and Antigravity skill installation paths.
