# Architecture

- Last audited: 2026-12-18

## Purpose

This repository packages a portable project lifecycle skill for AI coding agents. It is not a hosted application. Canonical behavior lives in `skills/project-lifecycle-manager/SKILL.md` and its workflow references.

## High-level architecture

```mermaid
flowchart TD
    User --> HostAgent[AI Coding Agent]
    HostAgent --> Skill[SKILL.md]
    Skill --> References[Workflow References]
    Skill --> Templates[Project Templates]
    HostAgent --> Repository[Target Project Repository]
    Repository --> Evidence[Code / Tests / Config / Docs / Git]
    HostAgent --> Outputs[Audit / Status / Handover]
    CI[GitHub Actions] --> Validator[scripts/validate_skill.py]
    CI --> FixtureTests[Sample Project Unit Tests]
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Skill entry point | `skills/project-lifecycle-manager/SKILL.md` | Metadata, workflow selection, operating procedure, evidence/status policy |
| Workflow references | `skills/project-lifecycle-manager/references/` | Detailed init, audit, handoff, takeover, sync guidance |
| Templates | `skills/project-lifecycle-manager/templates/` | Reusable context, status, roadmap, handover records |
| Generic integration | `integrations/generic/README.md` | Host-neutral fallback installation/invocation |
| User/maintainer docs | `docs/` | Installation, commands, testing, architecture, requirements, handover |
| Validator | `scripts/validate_skill.py` | Lightweight package and local-link checks |
| Sample fixture | `examples/sample-project/` | Small intentionally incomplete project for manual workflow evaluation |
| CI | `.github/workflows/validate-skill.yml` | Runs validator and fixture unit tests |

## Runtime/data flow

1. User requests one lifecycle workflow.
2. Host agent loads the skill and relevant reference.
3. Agent inspects target repository evidence.
4. Agent classifies findings and status.
5. Agent reports or updates canonical records within the user's authorization.

## Key architectural decisions

- Repository evidence is the durable source of truth.
- Core workflow logic remains host-independent.
- Platform-specific instructions remain thin.
- References are progressively loaded by workflow.
- Documentation is proportional to project complexity.
- Potentially destructive operations require explicit authorization.

## Interfaces and persistence

No public API, application database, server, authentication subsystem, or runtime service is implemented in this repository. Project records are stored as ordinary repository files under the target project's control.

## Known boundaries

The skill's behavior depends on each host agent's ability to discover/read skills and inspect repositories. Cross-agent behavior must be manually evaluated; documentation of installation paths alone is not proof of compatibility.
