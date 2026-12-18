# Generic Agent Integration

Use this integration when an AI coding agent does not provide a dedicated adapter.

1. Install `skills/project-lifecycle-manager/` in the agent's supported skills directory.
2. If skill discovery is unavailable, add a short instruction to the repository's agent rules:
   "For project lifecycle management, follow `skills/project-lifecycle-manager/SKILL.md` and the relevant workflow reference."
3. Invoke the required workflow in natural language.
4. Confirm that the agent inspected repository evidence before it updates project records.

The canonical skill remains the source of behavior. This directory should contain only host-neutral fallback guidance.
