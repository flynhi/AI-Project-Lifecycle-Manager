# Evidence and Status Reference

## Evidence labels

| Label | Meaning |
|---|---|
| VERIFIED | Directly confirmed from source, executable checks, or repository metadata |
| DOCUMENTED | Stated in project docs but not independently confirmed |
| ASSUMED | Plausible inference requiring confirmation |
| UNKNOWN | Evidence unavailable or contradictory |
| PROPOSED | Recommendation, not an existing project fact |

## Work status

| Status | Meaning |
|---|---|
| COMPLETED | Acceptance criteria met and evidence supports completion |
| IN_PROGRESS | Work started but acceptance criteria are not all met |
| NOT_STARTED | No implementation evidence found |
| BLOCKED | Progress depends on an unresolved condition |
| NEEDS_REVIEW | Implementation exists but correctness or acceptance is unverified |
| DEPRECATED | Intentionally retired; identify replacement if known |

## Requirement traceability

Use stable IDs and connect requirements to implementation and verification:

| ID | Requirement | Priority | Status | Implementation | Verification |
|---|---|---|---|---|---|
| REQ-F-001 | Example functional requirement | High | UNKNOWN | Unknown | Unknown |

Suggested prefixes: `REQ-F` functional, `REQ-NF` non-functional, `REQ-SEC` security, `REQ-OPS` operations.

A test being present is not proof it passes. A feature being implemented is not proof it meets acceptance criteria.
