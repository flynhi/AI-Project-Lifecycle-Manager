# Workflow: Synchronize Project Records

## Goal

Keep project documentation aligned with implementation after development work.

## Steps

1. Inspect Git diff/status and identify the exact scope of recent changes.
2. Read the affected code, tests, and relevant existing documentation.
3. Determine which records are genuinely affected: README, AI context, PRD/FRD/TRD, API/database docs, status, roadmap, changelog, decisions, or handover.
4. Update only affected canonical records.
5. Preserve history and distinguish shipped behavior from planned behavior.
6. Update requirement status only when implementation and acceptance evidence support it.
7. Record test commands and actual results. Do not convert unrun checks into passing checks.
8. Check cross-document consistency and links.
9. Summarize changes and remaining drift.

## Guardrails

- Do not regenerate every document on every sync.
- Do not remove unresolved items just because they are inconvenient.
- Do not mark roadmap items complete based solely on a commit message.
- Do not edit generated documentation manually if the project defines a source-generation workflow; follow the documented process.
