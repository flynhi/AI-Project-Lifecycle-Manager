# Installation

The portable core is the directory `skills/project-lifecycle-manager/`.

## General installation

1. Find the skill or agent-instructions directory supported by your coding agent.
2. Copy the complete `skills/project-lifecycle-manager/` directory into that location.
3. Ensure `SKILL.md` remains at the root of the installed skill directory.
4. Restart or refresh the agent session if the host requires it.
5. Invoke the skill using the host's supported mechanism and select a workflow.

## Codex

Install the skill in a location recognized by your Codex environment. Refer to current Codex documentation for the supported skill discovery and invocation convention. The core skill does not assume that every host exposes identical slash commands.

## Claude Code

Install the skill using the directory and discovery convention supported by your Claude Code version. Keep the core skill directory intact; use a thin adapter only if the host requires one.

## Antigravity and other agents

Use the host's supported skills, rules, or instruction mechanism. If it does not support Agent Skills directly, include the core instructions in the project's agent instruction file and point to the workflow references.

## Updates

Replace the installed skill directory with the new repository version, preserving local project-specific instructions outside that directory.
