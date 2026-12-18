# AI Project Lifecycle Manager

A universal, repository-first project management skill for AI coding agents. It helps agents initialize project documentation, audit an existing codebase, prepare handovers, take over work from another agent, and keep project records synchronized with implementation.

**One source of truth: the repository.** The skill works from evidence in code, tests, configuration, Git history, and project documentation—not assumptions from a previous chat.

## Lifecycle workflows

| Workflow | Purpose |
| --- | --- |
| `init` | Establish project context and create only the documentation the project needs. |
| `audit` | Inspect implementation and records; report verified state, gaps, risks, and recommendations. |
| `handoff` | Prepare a concise, evidence-based handover for another agent or developer. |
| `takeover` | Reconstruct context and identify the safest next action when entering an existing project. |
| `sync` | Reconcile documentation and project status with verified repository changes. |

Invoke the skill using your agent's supported skill mechanism. If slash commands are not supported, ask the agent to use the `project-lifecycle-manager` skill and specify a workflow, such as: "Use project-lifecycle-manager to audit this repository."

## Install

Copy `skills/project-lifecycle-manager/` into the skill directory supported by your coding agent. See [Installation](docs/INSTALLATION.md) for documented paths and invocation examples, and [Commands](docs/COMMANDS.md) for workflow usage.

## Documentation

- [Product Requirements (PRD)](docs/PRD.md)
- [Functional Requirements (FRD)](docs/FRD.md)
- [Technical Requirements (TRD)](docs/TRD.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Project Status](docs/PROJECT_STATUS.md)
- [Roadmap](docs/ROADMAP.md)
- [Handover](docs/HANDOVER.md)
- [Setup and Development](docs/SETUP.md)
- [Testing](docs/TESTING.md) and [cross-agent run guide](docs/compatibility/RUN_GUIDE.md)
- [Known Issues](docs/KNOWN_ISSUES.md)
- [Decisions](docs/DECISIONS.md)
- [API](docs/API.md) and [Database](docs/DATABASE.md) (both explain why these are not applicable to the current skill package)

## Design principles

- Agent-independent core with thin platform-specific adapters.
- Repository evidence takes precedence over chat history.
- Distinguish verified facts from documentation, assumptions, unknowns, and proposals.
- Never claim a feature or test is complete without evidence.
- Keep documentation concise and proportional to project complexity.
- Safe by default: no destructive Git, deployment, production, or secret-management actions without explicit authorization.

## Repository layout

```text
AGENTS.md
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

Current release: [v0.1.0](https://github.com/flynhi/AI-Project-Lifecycle-Manager/releases/tag/v0.1.0). The portable skill, five lifecycle workflows, documentation templates, repository validator, GitHub Actions validation workflow, and sample project fixture are implemented. CI runs the local validator, the official Agent Skills validator (`skills-ref`), and the sample unit tests.

All five workflows have been run in Claude Code, Codex, and Antigravity (records in `docs/compatibility/`). Known gaps: Codex may skip the test step when started without the `$project-lifecycle-manager` prefix, and the skill's listing in Antigravity's Customizations menu is unconfirmed. See [Project Status](docs/PROJECT_STATUS.md) and [Testing the Skill](docs/TESTING.md).

## License

MIT. See [LICENSE](LICENSE).
