# Product Requirements Document (PRD)

- Product: AI Project Lifecycle Manager
- Version: 0.1.0 (skill metadata)
- Status: Initial specification reconstructed from the repository
- Last audited: 2026-12-18

## 1. Product overview

AI Project Lifecycle Manager is a universal, repository-first Agent Skill that helps AI coding agents manage software-project context across initialization, audit, handoff, takeover, and documentation synchronization. It is distributed as Markdown instructions, references, and templates rather than as a hosted application.

## 2. Vision and objectives

**Vision:** A new AI coding agent or developer should be able to understand a repository's actual state and continue safely without depending on previous chat history.

Objectives:
- Reduce repeated project discovery and context loss.
- Make project status evidence-based and traceable.
- Keep documentation aligned with implementation.
- Standardize safe handover and takeover practices.
- Work across coding agents without coupling core behavior to one vendor.

## 3. Problem statement

Project knowledge is often scattered across source code, README files, issue trackers, configuration, Git history, and chat transcripts. Status claims can become stale or overstate completion. When an agent changes, the incoming agent may repeat discovery, miss constraints, or make unsafe changes. The skill provides repeatable workflows and evidence/status conventions to address these problems.

## 4. Target users and stakeholders

| Persona | Needs |
|---|---|
| AI coding agent | Clear workflow, repository map, evidence rules, safety boundaries |
| Software developer / maintainer | Accurate project status, maintainable docs, low-friction handover |
| Project owner / product stakeholder | Visibility into progress, risks, priorities, and unresolved decisions |
| Open-source contributor | Portable conventions, clear installation and validation instructions |

## 5. Business and product requirements

- BR-001: Preserve project knowledge in repository files rather than relying on chat history.
- BR-002: Make progress and completion claims evidence-based.
- BR-003: Reduce unnecessary documentation and avoid duplicate sources of truth.
- BR-004: Prevent unauthorized destructive, production, or externally visible actions.
- BR-005: Support multiple AI coding-agent hosts through a portable core.

## 6. Functional requirements

| ID | Requirement | Priority | Status | Evidence |
|---|---|---:|---|---|
| FR-001 | Initialize a proportionate project context and documentation set | P1 | COMPLETED (instruction set) | `SKILL.md`, `references/project-init.md` |
| FR-002 | Audit repository state, implementation, docs, tests, and risks | P0 | COMPLETED (instruction set) | `references/project-audit.md` |
| FR-003 | Prepare an evidence-based handover | P0 | COMPLETED (instruction set) | `references/project-handoff.md`, handover template |
| FR-004 | Take over an unfamiliar project using repository evidence | P0 | COMPLETED (instruction set) | `references/project-takeover.md` |
| FR-005 | Synchronize canonical docs with verified changes | P1 | COMPLETED (instruction set) | `references/project-sync.md` |
| FR-006 | Standardize evidence and work-status labels | P0 | COMPLETED | `references/evidence-and-status.md` |
| FR-007 | Enforce safe-operation defaults | P0 | COMPLETED (documented policy) | `references/safe-operations.md`, `SKILL.md` |
| FR-008 | Validate skill metadata, required package files, and local Markdown links | P1 | COMPLETED (basic validator) | `scripts/validate_skill.py`, CI workflow |
| FR-009 | Demonstrate testable agent workflows on a sample project | P1 | IN_PROGRESS | `examples/sample-project/`, manual tests pending |
| FR-010 | Verify behavior across supported agent hosts | P0 | NOT_STARTED | Manual compatibility records absent |

“Completed” for FR-001–FR-005 means the workflow instructions exist; it does not mean every host agent has been behaviorally tested.

## 7. Non-functional requirements

- NFR-001 Portability: core behavior must not depend on one host's command syntax.
- NFR-002 Evidence integrity: distinguish verified facts from documented claims, assumptions, unknowns, and proposals.
- NFR-003 Safety: default to read-only inspection; require approval for destructive or externally visible actions.
- NFR-004 Maintainability: use progressive disclosure and avoid duplicated workflow logic.
- NFR-005 Usability: provide clear workflow selection, installation guidance, and actionable outputs.
- NFR-006 Privacy: never reproduce secrets or sensitive values in generated project records.
- NFR-007 Traceability: use stable requirement/work IDs where useful and link them to implementation and verification.

## 8. User journeys

### Journey A — Existing project audit
1. User asks the agent to audit a repository.
2. Agent reads repository instructions, Git state, docs, code, configuration, tests, and CI.
3. Agent compares documentation with implementation.
4. Agent reports evidence-backed status, risks, gaps, and prioritized next actions.
5. Agent edits records only when requested or within the user's explicit scope.

### Journey B — Handover
1. Outgoing agent inspects current branch, changes, tests, and decisions.
2. Agent updates the handover and project status.
3. Incoming agent reads repository records and verifies the next safe action.

### Journey C — Takeover
1. New agent reads `AGENTS.md` and canonical project docs.
2. Agent reconstructs the current state from Git and source evidence.
3. Agent identifies unknowns and proposes one safe next action.

## 9. Priorities and acceptance criteria

- P0: Correct evidence handling, safe defaults, reliable audit/handover/takeover.
- P1: Init/sync workflows, validation automation, sample evaluation fixture.
- P2: Additional integrations, richer templates, enhanced reporting.
- P3: Optional convenience features that do not compromise portability.

Acceptance for the product as a whole:
- All five workflows are documented in the canonical skill.
- A clean package passes the repository validator.
- Sample tests pass in CI.
- Each workflow is manually exercised in each claimed host agent.
- Documentation accurately states what has and has not been tested.

## 10. Success metrics (proposed)

These are proposed metrics; no baseline or telemetry is currently present:
- Time for a new agent to identify the next safe task.
- Percentage of handovers containing branch, status, validation, risks, and next steps.
- Rate of incorrect completion claims found during review.
- Manual workflow pass rate by host agent and version.
- Number of broken local documentation links per release.

## 11. Scope

**In scope:** portable skill instructions, workflow references, templates, installation guidance, basic validation, sample fixture, manual compatibility evaluation.

**Out of scope (current repository):** hosted SaaS, user accounts, runtime API, persistent application database, autonomous deployment, automated Git mutation, production operations, agent vendor runtime implementation.

## 12. Assumptions and constraints

- The skill is distributed as a repository directory.
- Host agents must be able to read repository files; running shell commands/tests depends on host permissions.
- Host-specific installation paths and invocation syntax may change.
- Manual cross-agent testing is not yet evidenced.
- The repository contains no application backend, database, or public API.
