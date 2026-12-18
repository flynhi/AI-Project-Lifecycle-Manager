# Decisions and Technical History

- Last audited: 2026-12-18
- Dates below reflect the initial repository work observed on 2026-12-18; where an exact decision timestamp is unavailable, the date is approximate to that work period.

## ADR-001 — Repository is the durable source of truth

- Status: Accepted
- Context: Chat history may be unavailable or incomplete when agents change.
- Decision: Reconstruct project state from repository files, code, tests, configuration, and Git evidence.
- Alternatives: Rely on prior conversation summaries or agent memory.
- Reasoning: Repository evidence is inspectable, shareable, and versioned.
- Consequences: Agents must inspect actual files and mark unknowns rather than guessing.
- Current validity: Valid.

## ADR-002 — Keep the core agent-independent

- Status: Accepted
- Context: The product targets multiple AI coding agents.
- Decision: Keep canonical behavior in a portable skill; keep host-specific paths and invocation examples in installation/integration documentation.
- Alternatives: Separate fork of the workflow for every host.
- Reasoning: Reduces duplicated behavior and divergence.
- Consequences: Host compatibility must be tested separately; slash-command syntax is not universal.
- Current validity: Valid.

## ADR-003 — Use progressive disclosure

- Status: Accepted
- Context: Loading every instruction for every task wastes context and makes the core harder to maintain.
- Decision: Keep the main `SKILL.md` as the entry point and put workflow details in references.
- Alternatives: One monolithic instruction file.
- Reasoning: Workflows can be loaded selectively.
- Consequences: References and links must remain synchronized.
- Current validity: Valid.

## ADR-004 — Evidence and work status are explicit

- Status: Accepted
- Context: Documentation can be stale and a passing narrow test does not prove an entire feature.
- Decision: Use evidence labels and controlled work-status labels.
- Alternatives: Free-form status claims.
- Reasoning: Improves accuracy and traceability.
- Consequences: Reports must cite evidence paths and record unrun checks.
- Current validity: Valid.

## ADR-005 — Safe by default

- Status: Accepted
- Context: Agents can cause irreversible or externally visible changes.
- Decision: Default to read-only inspection and require explicit authorization for destructive Git, production, deployment, release, and externally visible actions.
- Alternatives: Broad autonomous permissions.
- Reasoning: Protects user work and production systems.
- Consequences: Some workflows pause for approval before actions.
- Current validity: Valid.

## ADR-006 — Current product is a skill package, not a hosted application

- Status: Accepted (scope observed in current implementation)
- Context: Repository contains Markdown instructions, templates, a validator, CI, and a sample fixture.
- Decision: No backend, database, public API, or deployment runtime is part of the current product.
- Alternatives: Build a SaaS platform or service API.
- Reasoning: The current objective is a portable open-source skill.
- Consequences: API/database documentation is marked not applicable; future service scope requires a separate decision.
- Current validity: Valid unless product scope changes.
