# Workflow: Prepare a Project Handoff

## Goal

Allow another developer or AI agent to continue work without relying on this conversation.

## Steps

1. Inspect Git status, branch, recent commits, and changed files.
2. Identify the active objective and compare it with current implementation.
3. Record completed, in-progress, not-started, blocked, and review-needed work.
4. Identify exact files, modules, commands, and tests relevant to the next task.
5. Record known bugs, failed checks, workarounds, design decisions, and constraints.
6. List environment prerequisites without exposing secrets. Refer to variable names, not values.
7. State the safest next action and any approval required.
8. Update the handover template or the project's existing equivalent.

## Handover must include

- Project purpose and current objective.
- Current branch and working-tree state.
- Recent changes and their evidence.
- Current implementation status.
- Validation already performed and results.
- Known issues, blockers, and risks.
- Important files and architecture entry points.
- Setup and test commands, with verification status.
- Decisions and constraints.
- Exact next steps for the incoming agent.

Never imply that work is committed or pushed unless Git evidence confirms it.
