---
name: project-lifecycle-manager
description: A universal, repository-first project lifecycle skill for AI coding agents. Use it to initialize project records, audit a codebase, prepare an agent handoff, take over an existing project, or synchronize documentation with verified implementation changes.
compatibility: Designed for AI coding agents that can inspect repository files and, where available, run shell commands and tests. Exact invocation syntax depends on the host agent.
metadata:
  version: "0.1.0"
  category: project-management
---

# Project Lifecycle Manager

Manage software project context throughout its lifecycle using repository evidence. The repository—not a previous conversation—is the durable source of truth.

## Select a workflow

- **init** — establish project identity, goals, constraints, architecture context, and useful starter records.
- **audit** — inspect the repository and report implementation status, documentation gaps, risks, and recommended actions.
- **handoff** — prepare a reliable handover for another agent or developer.
- **takeover** — reconstruct project context before changing an unfamiliar or previously managed codebase.
- **sync** — update relevant records after implementation work, preserving evidence and history.

If the workflow is unclear and the difference materially changes the work, ask one concise clarifying question. Otherwise infer the best fit and state the choice.

## Operating procedure

1. Inspect the repository root and existing agent instructions (for example `AGENTS.md`, `CLAUDE.md`, or equivalent). Follow higher-priority project instructions.
2. Inspect Git status and current branch before edits. Never overwrite or discard pre-existing user changes.
3. Read relevant project documentation and configuration before inferring architecture or behavior.
4. Inspect source code, tests, dependency manifests, build scripts, CI configuration, API definitions, and database migrations as relevant.
5. Use targeted searches and inspect important files; do not blindly read the entire repository.
6. Run available, relevant validation commands when safe and practical; in audit and sync, running the documented test command is required (see those workflows). Record exactly what ran and its result.
7. Reconcile documentation against implementation evidence. Preserve useful project-specific conventions.
8. Summarize changes, evidence, unresolved questions, and next actions.

## Evidence labels

- `VERIFIED` — directly confirmed by source, executable test, command output, or repository metadata.
- `DOCUMENTED` — stated in existing project documentation but not independently verified.
- `ASSUMED` — plausible inference that still needs confirmation.
- `UNKNOWN` — insufficient evidence.
- `PROPOSED` — recommendation or intended future behavior, not yet implemented.

Do not present documented, assumed, unknown, or proposed items as verified.

## Work status labels

- `COMPLETED` — implementation exists and relevant acceptance evidence is available.
- `IN_PROGRESS` — implementation has started but is incomplete.
- `NOT_STARTED` — no implementation evidence found.
- `BLOCKED` — cannot proceed due to a named dependency or obstacle.
- `NEEDS_REVIEW` — implementation exists but requires human or technical review.
- `DEPRECATED` — intentionally superseded or no longer supported.

A passing test is evidence only for the behavior it actually exercises. Do not infer broad feature completion from a narrow test.

## Documentation policy

- Update existing canonical documents rather than creating competing copies.
- Create only documents useful to the project's size and workflow.
- Keep `AI_CONTEXT.md` concise: purpose, stack, architecture entry points, setup, validation, conventions, and current priorities.
- Use PRD, FRD, and TRD only when requirements, functional behavior, or technical design need a durable specification.
- Link related records and keep requirement IDs traceable where practical.
- Record unknowns explicitly instead of inventing answers.
- Never copy secrets, credentials, private keys, access tokens, or sensitive personal data into documentation.

## Safety rules

Default to read-only inspection. Do not, unless the user explicitly authorizes the specific action:

- Delete, rename, or overwrite user data or files.
- Reset, rebase, force-push, amend, or rewrite Git history.
- Commit, push, merge, publish a release, or open a pull request.
- Install or upgrade dependencies where that changes lockfiles or runtime state.
- Run migrations, modify production data, deploy, or change infrastructure.
- Access, print, or store secrets.

Before editing, inspect Git status and preserve unrelated changes. Prefer small, reviewable documentation edits. Ask before any action with meaningful external, irreversible, financial, or production impact.

## Workflow references

Read only the reference needed for the selected workflow:

- [Project initialization](references/project-init.md)
- [Project audit](references/project-audit.md)
- [Project handoff](references/project-handoff.md)
- [Project takeover](references/project-takeover.md)
- [Project sync](references/project-sync.md)

Templates are in `templates/`. Adapt them to the project; do not fill unknown fields with fabricated details.

## Final response

Always report:
1. Workflow performed.
2. Files inspected and files created or updated.
3. Key findings with evidence labels.
4. Validation commands run and their actual results—or why none were run.
5. Risks, blockers, and unresolved questions.
6. Recommended next action.

Be explicit about what you did not inspect or verify.
