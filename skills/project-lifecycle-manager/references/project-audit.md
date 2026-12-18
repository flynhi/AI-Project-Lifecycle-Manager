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
4. Run safe, relevant checks where dependencies and environment permit.
5. Record findings with evidence labels and file/path references.
6. Classify work using the standard work status labels.
7. Separate confirmed defects from risks, assumptions, and recommendations.
8. Prioritize findings by impact and urgency.

## Audit output

Include an executive summary, project/architecture snapshot, requirement status, tests and validation results, defects and risks, technical debt, documentation gaps, blockers, unknowns, and prioritized next actions.

Do not claim comprehensive coverage if only a subset of the repository was inspected.
