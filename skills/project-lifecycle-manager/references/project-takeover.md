# Workflow: Take Over an Existing Project

## Goal

Reconstruct reliable context when prior chat history or the previous agent is unavailable.

## Steps

1. Read repository-level and directory-level agent instructions.
2. Inspect Git status and branch. Preserve all uncommitted work.
3. Read README, AI context, status, roadmap, handover, changelog, and architecture records if present.
4. Inspect recent commits and changed files to understand recent work.
5. Map the source tree, entry points, major components, and runtime configuration.
6. Identify dependency, setup, build, test, lint, and type-check commands.
7. Compare stated project status against source code and tests.
8. Identify missing or contradictory context; mark it `UNKNOWN` rather than guessing.
9. Produce a takeover summary and propose one safe next action.
10. Do not begin broad refactoring or cleanup merely because the project is unfamiliar.

## First response

Summarize what the project appears to do, what is verified, the current repository state, what remains unclear, and the recommended next step. Ask before making material changes if the user's intended objective is not clear.
