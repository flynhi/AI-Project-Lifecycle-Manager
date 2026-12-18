# Architecture

## Purpose

This repository packages a portable project lifecycle skill for AI coding agents. The canonical behavior lives in `skills/project-lifecycle-manager/SKILL.md` and its workflow references.

## Design

- **Core:** agent-independent instructions and reusable templates.
- **References:** progressive-disclosure workflow guidance for init, audit, handoff, takeover, and sync.
- **Integrations:** thin host-specific installation or invocation guidance; do not fork core behavior.
- **Documentation:** user-facing installation, command, and contribution guidance.

## Key decisions

1. Keep repository evidence as the source of truth.
2. Use evidence and work-status labels consistently.
3. Prefer minimal, targeted documentation updates.
4. Keep potentially destructive actions behind explicit user authorization.

## Planned extensions

- Agent-specific integration guides and examples.
- Documentation validation script and automated checks.
- Additional templates for requirements, decisions, APIs, and data models where useful.
