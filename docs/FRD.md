# Functional Requirements Document (FRD)

- Last audited: 2026-12-18
- Status note: Functional behavior below describes the documented skill workflows, not a separately executable application.

## Shared rules

- Primary actor: AI coding agent; secondary actor: developer/project owner.
- Evidence labels: `VERIFIED`, `DOCUMENTED`, `ASSUMED`, `UNKNOWN`, `PROPOSED`.
- Work statuses: `COMPLETED`, `IN_PROGRESS`, `NOT_STARTED`, `BLOCKED`, `NEEDS_REVIEW`, `DEPRECATED`.
- Precondition for repository edits: inspect current state and preserve existing work.
- Safety: destructive and externally visible actions require explicit authorization.

## FR-001 — Initialize project records

- Priority: P1
- Description: Establish a concise, useful baseline of project context and documentation.
- Business purpose: Reduce repeated discovery and create a durable project record.
- Actors: AI coding agent; project owner.
- Preconditions: Repository is accessible; higher-priority instructions have been read.
- Trigger: User requests initialization or project setup.
- Inputs: Repository tree, README, agent instructions, manifests, source, tests, CI, user-provided product context.
- Processing: Inspect evidence; identify stack and purpose; reuse canonical docs; choose a proportionate document set; mark unknowns.
- Output: Updated/created project context and applicable docs; summary of unknowns.
- Rules/validation: Do not fabricate requirements; do not create duplicate docs; do not claim unverified commands.
- Errors/alternatives: If repository access is incomplete, report scope limitations; ask only for essential missing product context.
- Dependencies: Repository read access; shell/test access where available.
- Acceptance: Purpose and stack are evidence-backed or marked unknown; setup/validation commands are verified or explicitly unverified; existing changes are preserved.
- Implementation status: COMPLETED as documented instructions; host behavior NEEDS_REVIEW.

## FR-002 — Audit an existing project

- Priority: P0
- Description: Produce an evidence-based snapshot of repository condition.
- Business purpose: Detect drift, risks, gaps, and unsafe assumptions before further work.
- Actors: AI coding agent; maintainer.
- Preconditions: Scope and repository identity are known.
- Trigger: User requests an audit or status assessment.
- Inputs: Git metadata, repository tree, docs, code, config, dependencies, tests, CI, API/schema/migration files where applicable.
- Processing: Map repository; compare docs to implementation; run safe checks; classify work and evidence; prioritize findings.
- Output: Executive summary, architecture snapshot, status matrix, validation results, risks, unknowns, next actions.
- Rules/validation: A documented feature is not verified solely by its documentation; report inspected scope.
- Errors/alternatives: If local Git status or command execution is unavailable, mark it unknown and state the limitation.
- Dependencies: Repository read access; Git/command access for full verification.
- Acceptance: Findings include evidence paths; executed checks and results are accurate; no fabricated completion percentages.
- Implementation status: COMPLETED as documented instructions; manual host evaluation pending.

## FR-003 — Prepare a project handover

- Priority: P0
- Description: Create a handover that lets a new agent continue safely.
- Business purpose: Preserve implementation progress, decisions, and next steps.
- Actors: Outgoing AI agent/developer; incoming agent.
- Preconditions: Repository and active work scope are identifiable.
- Trigger: User requests handover or work is being transferred.
- Inputs: Git status/history, changed files, current docs, tests, known issues, constraints.
- Processing: Reconcile status; list files and validation; record decisions, blockers, risks, and exact next steps.
- Output: Handover document and concise copy-ready starting instruction.
- Rules/validation: Never claim commit/push unless Git evidence confirms it; do not expose secrets.
- Errors/alternatives: Unknown local working tree or missing environment data must be explicitly marked.
- Dependencies: Repository evidence; access to validation records.
- Acceptance: Incoming agent can locate relevant files, understand state, run documented checks, and identify a safe next action.
- Implementation status: COMPLETED as workflow instructions/template; this repository handover drafted in this package.

## FR-004 — Take over an unfamiliar project

- Priority: P0
- Description: Reconstruct context from repository evidence without relying on previous chat.
- Business purpose: Reduce rediscovery and prevent premature changes.
- Actors: Incoming AI agent/developer.
- Preconditions: Repository access.
- Trigger: User asks agent to take over or continue an unfamiliar project.
- Inputs: Agent instructions, README, status, roadmap, handover, changelog, source, tests, Git history.
- Processing: Read instructions; inspect branch/status; map source; compare claims with tests; identify unknowns; recommend one safe action.
- Output: Takeover summary, verified/unknown facts, current state, next action.
- Rules/validation: Do not start broad refactoring merely because context is unfamiliar.
- Errors/alternatives: If critical access is missing, state what could not be verified.
- Dependencies: Repository and Git read access.
- Acceptance: Summary is evidence-based and includes limitations; no material edits without clear user intent.
- Implementation status: COMPLETED as documented instructions; host behavior pending manual verification.

## FR-005 — Synchronize project records

- Priority: P1
- Description: Update only the canonical docs affected by verified implementation changes.
- Business purpose: Reduce documentation drift without creating needless churn.
- Actors: AI coding agent; maintainer.
- Preconditions: A defined change set exists.
- Trigger: User asks to sync docs or implementation work changes project records.
- Inputs: Git diff/status, affected code/tests, existing docs, validation results.
- Processing: Identify impacted records; update targeted docs; preserve history; check links and consistency.
- Output: Updated records and a report of remaining drift.
- Rules/validation: Do not regenerate all docs on every sync; do not mark roadmap items complete based only on commit messages.
- Errors/alternatives: If the diff or test evidence is unavailable, mark status as unknown/needs review.
- Dependencies: Git diff and repository file access.
- Acceptance: Only affected canonical records change; claims match code/tests; links and cross-document references are checked.
- Implementation status: COMPLETED as documented instructions; host behavior pending manual verification.

## FR-006 — Standardize evidence and work-status labels

- Priority: P0
- Description: Every report or record produced by the skill classifies claims with evidence labels and work items with controlled status labels.
- Business purpose: Prevent stale or overstated completion claims.
- Actors: AI coding agent; reviewer.
- Preconditions: Skill loaded.
- Trigger: Any workflow that reports status or findings.
- Inputs: Repository evidence gathered by the workflow.
- Processing: Apply `VERIFIED` / `DOCUMENTED` / `ASSUMED` / `UNKNOWN` / `PROPOSED` and `COMPLETED` / `IN_PROGRESS` / `NOT_STARTED` / `BLOCKED` / `NEEDS_REVIEW` / `DEPRECATED`; use stable IDs (`REQ-F`, `REQ-NF`, `REQ-SEC`, `REQ-OPS`) where traceability helps.
- Output: Labeled findings and status tables.
- Rules/validation: A passing test is evidence only for the behavior it exercises; documentation alone is never `VERIFIED`.
- Errors/alternatives: Contradictory evidence is labeled `UNKNOWN`.
- Dependencies: `references/evidence-and-status.md`, `SKILL.md`.
- Acceptance: Reports contain no unlabeled completion claims; unrun checks are recorded as not run.
- Implementation status: COMPLETED as documented instructions; host behavior NEEDS_REVIEW.

## FR-007 — Enforce safe-operation defaults

- Priority: P0
- Description: Workflows are read-only by default; destructive, externally visible, or production-affecting actions require explicit authorization.
- Business purpose: Protect user work, Git history, secrets, and production systems.
- Actors: AI coding agent; user granting authorization.
- Preconditions: None.
- Trigger: Any action beyond reading files or editing requested documentation.
- Inputs: User request and authorization scope.
- Processing: Check `git status` before edits; refuse or ask before delete, reset, rebase, force-push, commit, push, merge, release, deploy, dependency changes, or secret access.
- Output: Either the authorized action or a request for authorization.
- Rules/validation: Never reproduce secret values; report the path of a discovered secret and recommend rotation.
- Errors/alternatives: If authorization is ambiguous, ask once and proceed with read-only work.
- Dependencies: `references/safe-operations.md`, `SKILL.md` safety rules.
- Acceptance: No unauthorized destructive or externally visible actions in manual evaluations.
- Implementation status: COMPLETED as documented policy; enforcement depends on the host agent and is NEEDS_REVIEW.

## FR-008 — Validate the skill package

- Priority: P1
- Description: Check required metadata, required references/templates, and repository-local Markdown links.
- Business purpose: Catch common packaging errors before review.
- Actors: Maintainer/CI.
- Preconditions: Python 3 available.
- Trigger: Pull request, push to main, or manual workflow dispatch.
- Inputs: Repository checkout.
- Processing: Run `scripts/validate_skill.py`, then sample project `unittest`.
- Output: CI pass/fail.
- Rules/validation: Lightweight check only; does not replace full YAML/Markdown or official skill validation.
- Errors/alternatives: CI logs identify failing step; manual rerun is possible.
- Dependencies: GitHub Actions, Python 3.x.
- Acceptance: Current head passes both configured CI steps.
- Implementation status: COMPLETED; CI run `50277897782` passed on PR head `e637458`, and both checks were re-run locally on 2026-12-18 (Python 3.13.18): validator passed, 3/3 tests passed.

## FR-009 — Sample project for workflow evaluation

- Priority: P1
- Description: Provide a small, intentionally incomplete project against which each workflow can be exercised and judged.
- Business purpose: Repeatable manual evaluation of skill behavior.
- Actors: Maintainer; AI coding agent under test.
- Preconditions: Python 3.10+ (per fixture README).
- Trigger: Manual evaluation session; CI runs its unit tests.
- Inputs: `examples/sample-project/`.
- Processing: Agent runs a workflow prompt from `docs/TESTING.md`; evaluator compares behavior with the expected observations.
- Output: An evaluation record (format in `docs/TESTING.md`).
- Rules/validation: Missing persistence, deletion, and CLI must be reported as not implemented, not completed.
- Errors/alternatives: Record incorrect claims verbatim.
- Dependencies: FR-008 (unit tests in CI), host agent access.
- Acceptance: Fixture tests pass (VERIFIED: 3/3) and at least one evaluation record exists per workflow.
- Implementation status: IN_PROGRESS — fixture and scenarios exist; no evaluation records yet.

## FR-010 — Verify behavior across supported hosts

- Priority: P0
- Description: Demonstrate that all five workflows behave as specified in Codex, Claude Code, and Google Antigravity.
- Business purpose: The product's core promise is portability; it cannot be claimed without evidence.
- Actors: Maintainer with access to each host.
- Preconditions: Skill installed per `docs/INSTALLATION.md`.
- Trigger: Before any compatibility claim or release.
- Inputs: Sample project, scenarios in `docs/TESTING.md`.
- Processing: Run five workflows × three hosts; record agent version, prompt, result, incorrect claims, files changed.
- Output: 15 evaluation records.
- Rules/validation: Manual tests must not be described as automated.
- Errors/alternatives: A host failure becomes a known issue and, if host-specific, a thin integration note.
- Dependencies: Host access (Codex, Claude Code, Antigravity).
- Acceptance: All 15 records exist with no unresolved P0 failures.
- Implementation status: NOT_STARTED.
