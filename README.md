# AI Project Lifecycle Manager

A universal, repository-first project management skill for AI coding agents. It helps agents initialize project documentation, audit an existing codebase, prepare handovers, take over work from another agent, and keep project records synchronized with implementation.

**One source of truth: the repository.** The skill works from evidence in code, tests, configuration, Git history, and project documentation—not assumptions from a previous chat.

## Lifecycle workflows

| Workflow | Purpose |
| --- | --- |
| `init` | Establish project context and create only the documentation the project needs. |
| `audit` | Inspect implementation and records; report verified state, gaps, risks, and recommendations. |
| `handoff` | Prepare a concise, evidence-based handover for another person or agent. |
| `takeover` | Reconstruct context and identify the safest next action when entering an existing project. |
| `sync` | Reconcile documentation and project status with verified repository changes. |

Invoke the skill using your agent's supported skill mechanism. If slash commands are not supported, ask the agent to use the `project-lifecycle-manager` skill and specify a workflow, such as: "Use project-lifecycle-manager to audit this repository."

## Install

Copy `skills/project-lifecycle-manager/` into the skill directory supported by your coding agent. See [Installation](docs/INSTALLATION.md) for documented paths and invocation examples, and [Commands](docs/COMMANDS.md) for workflow usage.

## Design principles

- Agent-independent core with thin platform-specific adapters.
- Repository evidence takes precedence over chat history.
- Distinguish verified facts from documentation, assumptions, unknowns, and proposals.
- Never claim a feature or test is complete without evidence.
- Keep documentation concise and proportional to project complexity.
- Safe by default: no destructive Git, deployment, production, or secret-management actions without explicit authorization.

## Repository layout

```text
skills/project-lifecycle-manager/
  SKILL.md
  references/
  templates/
scripts/
examples/
docs/
integrations/
.github/workflows/
```

## Project status

The initial portable skill, five lifecycle workflows, documentation templates, repository validator, GitHub Actions validation workflow, and sample project fixture are implemented.

- Automated checks validate skill frontmatter, required files, and repository-local Markdown links.
- CI runs the sample project's unit tests.
- Manual behavior testing across Codex, Claude Code, and Antigravity is still required before claiming cross-agent compatibility.
- Platform installation guidance is documented; host-specific behavior should be verified against the linked official documentation.

See [Testing the Skill](docs/TESTING.md) for validation and manual evaluation steps.

## License

MIT. See [LICENSE](LICENSE).
