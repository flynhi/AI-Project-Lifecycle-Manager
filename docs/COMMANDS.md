# Workflows and Commands

The canonical skill name is `project-lifecycle-manager`. Host agents may use different invocation syntax; do not assume slash commands are portable across all tools.

| Workflow | Example request | Typical output |
|---|---|---|
| `init` | "Initialize project documentation." | Minimal project context and starter records |
| `audit` | "Audit this repository." | Evidence-based project audit |
| `handoff` | "Prepare a handover for another agent." | Current state and continuation notes |
| `takeover` | "Take over this repository and explain its state." | Reconstructed context and safe next action |
| `sync` | "Sync docs with the changes on this branch." | Targeted documentation updates |

## Suggested slash-command form

Where supported by the host:

```text
/project-lifecycle-manager init
/project-lifecycle-manager audit
/project-lifecycle-manager handoff
/project-lifecycle-manager takeover
/project-lifecycle-manager sync
```

## Natural-language fallback

"Use the project-lifecycle-manager skill to [initialize | audit | hand off | take over | synchronize] this repository."

## Safety

All workflows are read-only by default except for explicitly requested documentation creation or updates. Git history changes, publishing, deployments, production changes, and destructive operations require explicit authorization.
