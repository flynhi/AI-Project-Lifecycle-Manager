# Roadmap

- Last reviewed: 2026-12-18
- Roadmap items describe intended work, not shipped functionality.

## Now

| ID | Outcome | Priority | Dependencies | Acceptance evidence |
|---|---|---:|---|---|
| R-001 | Manually test all five workflows in Codex | P0 | Agent access and sample fixture | Completed evaluation record with version, prompts, observed behavior, and results |
| R-002 | Manually test all five workflows in Claude Code | P0 | Agent access and sample fixture | Completed evaluation record |
| R-003 | Manually test all five workflows in Antigravity | P0 | Agent access and sample fixture | Completed evaluation record |
| R-004 | Update PR description to reflect current CI | P1 | Human review of this audit | PR body accurately records CI pass and remaining manual tests |
| R-012 | Decide how PR #1 lands on `main` (squash recommended, see KI-006/KI-008) | P1 | Owner decision | `main` contains the skill package and CI passes on `main` |

## Next

- R-005 (P1): Run and record the official Agent Skills format validator.
- R-006 (P1): Expand the manual evaluation matrix to cover all five workflows for every supported host.
- R-007 (P2): Evaluate whether the local validator needs a real YAML parser and more robust Markdown-link parsing.
- R-008 (P2): Add a documented compatibility policy and supported-version matrix.
- R-013 (P2): Decide `AGENTS.md` vs `AI_CONTEXT.md` as the default context file created by `init` (KI-010).
- R-014 (P3): Decide how this skill and the companion `work-start` skill (`flynhi/agent-architect`) relate: separate products, or one suite with shared conventions.

## Later

- R-009 (P2): Add further thin host integration guides only when real host-specific differences are verified.
- R-010 (P3): Consider additional templates where repeated project use demonstrates a need.
- R-011 (P3): Consider automated behavioral tests if a reliable, maintainable harness becomes available.

## Deferred / not planned

- Hosted project-management SaaS, application database, public API, autonomous deployment, and automatic production operations are outside the current repository scope.

## Completed

- C-001: Canonical portable skill and five lifecycle workflows.
- C-002: Evidence/status and safe-operation references.
- C-003: Context, status, roadmap, and handover templates.
- C-004: Installation, commands, architecture, contributing, and testing documentation.
- C-005: Basic validator, CI workflow, and sample project fixture.
- C-006: Latest observed CI run passed on audited branch head.
