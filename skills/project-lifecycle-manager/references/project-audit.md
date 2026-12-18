# Workflow: Audit a Project

## Goal

Produce an evidence-based snapshot of the repository's actual condition.

## Inspection checklist

- Git branch, working tree, recent commits, and uncommitted changes.
- Repository structure and agent instruction files.
- README, architecture, requirements, status, roadmap, and changelog.
- Dependency manifests, lockfiles, runtime versions, build scripts, and environment examples.
- Application entry points, major modules, routes, services, and integrations.
- API schemas, database models, migrations, and persistence boundaries where applicable.
- Unit, integration, end-to-end, and acceptance tests.
- CI workflows, linting, formatting, type checking, packaging, and deployment configuration.
- TODO/FIXME markers and known issue references.
- Security-sensitive patterns and secret exposure risks; never print secret values.

## Method

1. Establish scope and inspect repository instructions.
2. Map the project structure and identify its main execution paths.
3. Compare documented capabilities with implementation and tests.
4. Always run the project's documented test command (for example from the README or CI config); this step is required, not optional, and does not need to be requested. Skip it only if it would modify tracked files, need network access, or install dependencies, and then say which. Running tests counts as read-only for an audit, even when the user asked for no file changes; prefer options that avoid writing caches (for example `python -B`). Report the exact command and its result.
5. Run other safe, relevant checks where dependencies and environment permit.
6. Record findings with evidence labels and file/path references.
7. Classify work using the standard work status labels.
8. Separate confirmed defects from risks, assumptions, and recommendations.
9. Prioritize findings by impact and urgency.

## Audit output

Include an executive summary, project/architecture snapshot, requirement status, tests and validation results, defects and risks, technical debt, documentation gaps, blockers, unknowns, and prioritized next actions.

Do not claim comprehensive coverage if only a subset of the repository was inspected.
