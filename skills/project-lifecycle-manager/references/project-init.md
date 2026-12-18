# Workflow: Initialize a Project

## Goal

Create a reliable starting point for project work without imposing unnecessary process or duplicate documentation.

## Steps

1. Inspect existing instructions, README, source layout, package/dependency manifests, build scripts, CI, tests, and Git status.
2. Identify the product purpose and audience from existing evidence. Ask the user only for essential missing product context.
3. Identify the primary language, framework, runtime, build/test commands, major components, external services, and data stores.
4. Review existing documentation. Reuse and improve canonical files where possible.
5. Propose a minimal documentation set. Common starting points:
   - `AI_CONTEXT.md` — concise instructions and project map for future agents.
   - `PROJECT_STATUS.md` — current work state and blockers.
   - `ROADMAP.md` — prioritized future work, only if useful.
   - PRD/FRD/TRD — only when requirements, functional behavior, or technical design need durable detail.
6. Draft unknown facts as `UNKNOWN` or ask the user; do not invent requirements.
7. Check links, headings, and consistency across created or updated documents.
8. Report created/updated files and open questions.

## Completion criteria

- Project identity and purpose are evidence-backed or explicitly unresolved.
- Setup and validation commands are verified or marked unverified.
- Documentation is proportionate to project complexity.
- No existing user changes were overwritten.
