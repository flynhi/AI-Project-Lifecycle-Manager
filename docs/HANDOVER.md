# Project Handover

- Prepared: 2026-12-18
- Prepared by: AI-assisted audit (two passes: remote GitHub audit, then fresh-clone audit with local test runs)
- Repository: `flynhi/AI-Project-Lifecycle-Manager` (public)
- Branch: `main` at `43b1097d566f01b2c402a56bb25a4526268a85e5`, the squash merge of [PR #1](https://github.com/flynhi/AI-Project-Lifecycle-Manager/pull/1) (2026-12-18). PR #1 included this handover package, merged into it first via [PR #2](https://github.com/flynhi/AI-Project-Lifecycle-Manager/pull/2).
- Former implementation branch: `test/chatgpt-write-access` (merged; kept until the owner deletes it)
- Companion repository: [`flynhi/agent-architect`](https://github.com/flynhi/agent-architect), a separate skill (`work-start`) by the same owner; it has its own handover
- Working tree: fresh clone was clean. The owner's own machine was not inspected (UNKNOWN).

## A. Project overview

AI Project Lifecycle Manager is a universal, repository-first **Agent Skill** for AI coding agents. It gives any agent five workflows (`init`, `audit`, `handoff`, `takeover`, `sync`) and a shared vocabulary of evidence and status labels, so that project state is reconstructed from the repository rather than from chat history.

- Why it exists: agents lose context between sessions and vendors, and status claims drift from reality.
- Who it serves: AI coding agents (primary actor), developers and project owners (reviewers), open-source contributors.
- Objectives: portable core across Codex, Claude Code and Antigravity; evidence-based status; safe defaults; minimal, non-duplicated documentation.
- It is **not** a hosted application: there is no backend, API, database, or deployment.

Details: [PRD](PRD.md), [FRD](FRD.md), [TRD](TRD.md), [Architecture](ARCHITECTURE.md).

## B. Current state

Overall status: **IN_PROGRESS**. The foundation is on `main` and passes CI. Cross-agent behavior is evidenced for Claude Code only (one manual run); Codex and Antigravity are not yet tested.

| Area | Status | Evidence |
|---|---|---|
| Skill entry point, five workflows, evidence/status and safety references (FR-001 to FR-007) | COMPLETED as instructions | `skills/project-lifecycle-manager/` |
| Four templates | COMPLETED | `skills/project-lifecycle-manager/templates/` |
| Validator + CI (FR-008) | COMPLETED | CI run `50277897782` passed; re-run locally 2026-12-18: PASS |
| Sample fixture (FR-009) | COMPLETED | 3/3 unit tests pass; used for the Claude Code run |
| Cross-host verification (FR-010) | IN_PROGRESS | [Claude Code record](compatibility/claude-code-2026-12-18.md); Codex, Antigravity not run |
| Official Agent Skills validation | COMPLETED | `skills-ref` 0.1.1: PASS (2026-12-18); runs in CI |
| Merge to `main` | COMPLETED | PR #1 squash-merged; CI run `50287624293` passed on `main` |
| Release / tag | COMPLETED | `v0.1.0` tagged and released 2026-12-18 |

Known problems: see [Known Issues](KNOWN_ISSUES.md) (KI-001 to KI-011). The most important open one is KI-001 (cross-host behavior only partly verified).

## C. Technical environment

- Skill format: Markdown with YAML frontmatter (`name`, `description`, `compatibility`, `metadata.version: "0.1.0"`).
- Tooling: Python 3 standard library only. No package manager, lockfile, or dependencies.
- Sample fixture: Python 3.10+ (dataclasses, `list[...]` generics), `unittest`.
- CI: GitHub Actions (`.github/workflows/validate-skill.yml`), `ubuntu-latest`, Python `3.x`; triggers on PRs, pushes to `main`, manual dispatch.
- Database, infrastructure, environment variables, secrets: none.

Commands (verified 2026-12-18 with Python 3.13.18):

```bash
python scripts/validate_skill.py                 # expect "Skill validation passed."
cd examples/sample-project && python -m unittest discover -s tests -v   # expect 3 tests OK
```

Full setup: [SETUP.md](SETUP.md). Installing into hosts: [INSTALLATION.md](INSTALLATION.md).

## D. Current implementation

| Path | Purpose |
|---|---|
| `skills/project-lifecycle-manager/SKILL.md` | Entry point: workflow selection, operating procedure, labels, documentation policy, safety rules, final-response format |
| `skills/project-lifecycle-manager/references/project-{init,audit,handoff,takeover,sync}.md` | One file per workflow, loaded only when that workflow is chosen |
| `skills/project-lifecycle-manager/references/evidence-and-status.md` | Label definitions and traceability table format |
| `skills/project-lifecycle-manager/references/safe-operations.md` | Allowed vs authorization-required actions, secret handling, Git hygiene |
| `skills/project-lifecycle-manager/templates/` | `AI_CONTEXT.md`, `PROJECT_STATUS.md`, `ROADMAP.md`, `HANDOVER.md` starters |
| `scripts/validate_skill.py` | Checks frontmatter `name`/`description`, name = directory, required references/templates, every repo-local Markdown link |
| `.github/workflows/validate-skill.yml` | Runs the validator and fixture tests |
| `examples/sample-project/` | In-memory task tracker (add/list only) used as the evaluation target |
| `docs/TESTING.md` | Manual evaluation scenarios and record format |
| `docs/INSTALLATION.md`, `docs/COMMANDS.md`, `integrations/generic/` | Host install paths, invocation, fallback |

How it works: the host agent loads `SKILL.md`, picks a workflow, reads that one reference, inspects the target repository, labels every finding, and writes records only within the user's scope. The validator is the only executable part of the product itself.

## E. Important decisions

Full log: [DECISIONS.md](DECISIONS.md). Do not change these without the owner's approval:

1. ADR-001 Repository evidence is the source of truth, not chat history.
2. ADR-002 Core stays host-independent; host details live only in install/integration docs.
3. ADR-003 Progressive disclosure: one entry file plus per-workflow references.
4. ADR-004 Fixed evidence and work-status label sets.
5. ADR-005 Safe by default: no commit, push, merge, release, deploy, delete, or history rewrite without explicit authorization.
6. ADR-006 The product is a skill package, not a service.

Open decisions for the owner: `AGENTS.md` vs `AI_CONTEXT.md` as the default context file (R-013), relationship with `work-start` (R-014).

## F. Outstanding work

| ID | Description | Priority | Status | Dependencies | Relevant files | Expected outcome | Acceptance criteria |
|---|---|---|---|---|---|---|---|
| T-01 | Review and merge this handover branch into the PR branch (or PR #1) | P0 | COMPLETED | Owner review | `docs/`, `AGENTS.md`, `README.md`, `CHANGELOG.md`, `.gitignore` | Handover docs live in the repo | Validator passes; owner approves |
| T-02 | Manual evaluation in Claude Code (5 workflows) | P0 | IN_PROGRESS (5/5 met; discovery check left) | Claude Code access | `docs/TESTING.md`, `examples/sample-project/` | 5 evaluation records | Each record lists version, prompt, expected behavior met, incorrect claims, files changed |
| T-03 | Manual evaluation in Codex | P0 | NOT_STARTED | Codex access | same | 5 records | same |
| T-04 | Manual evaluation in Antigravity | P0 | NOT_STARTED | Antigravity access | same | 5 records | same |
| T-05 | Fix skill text for any failures found in T-02 to T-04 | P0 | NOT_STARTED | T-02 to T-04 | `skills/project-lifecycle-manager/` | Instructions corrected | Failing scenario re-run passes; validator passes |
| T-06 | Run the official Agent Skills validator | P1 | COMPLETED (`skills-ref` 0.1.1, PASS) | Validator availability | `SKILL.md` | Recorded result and version | Result recorded in `PROJECT_STATUS.md` |
| T-07 | Update PR #1 description (KI-003) | P1 | DEPRECATED (PR merged) | Owner approval to edit PR | PR #1 | Accurate PR body | States CI pass, local re-run, manual tests pending |
| T-08 | Decide merge strategy and merge PR #1 (KI-006, KI-008) | P1 | COMPLETED (squash merge) | Owner decision, T-01 | — | Skill on `main` | CI passes on `main` |
| T-09 | Harden validator (KI-009) | P2 | NOT_STARTED | T-06 findings | `scripts/validate_skill.py` | Robust parsing | Negative test cases added and passing |
| T-10 | Decide default context file name (KI-010) | P2 | NOT_STARTED | Owner decision | `SKILL.md`, `references/project-init.md`, `templates/AI_CONTEXT.md` | Consistent guidance | Docs and templates agree |
| T-11 | Pin Python range / action versions in CI (KI-005) | P3 | NOT_STARTED | — | `.github/workflows/validate-skill.yml` | Reproducible CI | Documented supported Python range |

## G. Immediate next steps

1. Run `git status` and `git log -1` on your checkout; preserve any local changes.
2. Check out `main` and read this file, `AGENTS.md`, `PROJECT_STATUS.md`.
3. Run both automated checks (section C) and confirm they pass before touching anything.
4. T-03 and T-04: run [compatibility/RUN_GUIDE.md](compatibility/RUN_GUIDE.md) in Codex and Antigravity (`scripts/plm-test.sh` builds the scratch copy). If you have no access, mark BLOCKED with the reason.
5. Record each run as `docs/compatibility/<host>-<date>.md` and add it to the table in `docs/TESTING.md`.
6. T-02: finish Claude Code by checking `/project-lifecycle-manager` appears and running the takeover in a new session.
7. T-05: fix only instructions proven wrong by a recorded failure; re-run that scenario.
8. Update `PROJECT_STATUS.md`, `KNOWN_ISSUES.md`, `CHANGELOG.md` to match.
9. T-06 is done (official validator passes and runs in CI); `v0.1.0` is released.
10. Ask the owner to approve T-07 and T-08. Do not edit the PR or merge on your own.

## H. Instructions for the next AI agent

- **Start with:** `AGENTS.md` → this file → `PROJECT_STATUS.md` → `TESTING.md` → `skills/project-lifecycle-manager/SKILL.md`.
- **Most important files:** `SKILL.md`, the seven references, `scripts/validate_skill.py`, `docs/TESTING.md`.
- **Implement next:** manual evaluation (T-02 to T-05). Do not add new features or workflows before that.
- **Avoid changing without approval:** label sets, safety rules, skill name/directory, ADRs, Git history, releases and tags.
- **Test changes:** run the validator and fixture tests after every change; for skill text changes, re-run the affected manual scenario.
- **Verify success:** CI green; evaluation records exist; status docs agree with each other and with the code.

## I. Risks and warnings

- Host discovery paths and command syntax change frequently (Codex moved to `.agents/skills/`; see KI-011). Re-check official docs before each evaluation.
- The validator is lightweight and can pass malformed YAML (KI-009).
- Compatibility is unproven; do not describe the skill as cross-agent compatible yet.
- Branch history has duplicate commits; a rebase or force-push would be destructive. Leave history alone unless the owner asks.
- The repositories are **public**: anything committed is published immediately on push.
- Unverified assumptions: owner's local changes (UNKNOWN); success metrics in the PRD are proposed, with no baseline.
- External dependencies: GitHub Actions only.
