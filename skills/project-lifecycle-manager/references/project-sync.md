# Workflow: Synchronize Project Records

## Goal

Keep project documentation aligned with implementation after development work.

## Steps

1. Inspect Git diff/status and identify the exact scope of recent changes.
2. Read the affected code, tests, and relevant existing documentation.
3. Determine which project records are genuinely affected: AI context, PRD/FRD/TRD, API/database docs, status, roadmap, changelog, decisions, or handover. Leave `README.md` unchanged unless the user asks for it; report README drift instead.
4. Update only affected canonical records.
5. Preserve history and distinguish shipped behavior from planned behavior.
6. Update requirement status only when implementation and acceptance evidence support it.
7. Always run the project's documented test command against the current working tree; this step is required, not optional, and does not need to be requested. Skip it only if it would modify tracked files, need network access, or install dependencies, and then say which. Record the exact command and its actual result. Do not convert unrun checks into passing checks.
8. Check cross-document consistency and links.
9. Summarize changes and remaining drift.

## Guardrails

- Sync edits documentation records only. Do not edit source code, tests, configuration, or code comments, even to fix a stale comment; report it as drift instead.
- Do not commit, stage, or push.
- Do not regenerate every document on every sync.
- Do not remove unresolved items just because they are inconvenient.
- Do not mark roadmap items complete based solely on a commit message.
- Do not edit generated documentation manually if the project defines a source-generation workflow; follow the documented process.
