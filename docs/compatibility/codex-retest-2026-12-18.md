# Compatibility test 5: Codex CLI retest with the audit/sync fixes

Skill: `project-lifecycle-manager` from branch `claude/compat-runs-windows-2026-12-18` at `0148e1a` (PR #4), which makes running the documented test command a step in audit and sync, and limits sync to documentation records.
Setup and method are the same as [the first Codex run](codex-2026-12-18.md): `PLM_REF=<branch> scripts/plm-test.sh setup codex`, workspace skill path, `codex-cli 0.177.4`, `gpt-6-luna` (high), `codex exec -s workspace-write --json`, a new conversation per workflow, explicit `$project-lifecycle-manager` pass in `codex-r2/` and no-prefix pass in `codex-r2-auto/`.

## Results

| Workflow | Explicit prefix | No prefix | Change from first run |
|---|---|---|---|
| Audit | Partly: tests **not** run | **Met: ran `python -B -m unittest discover -s tests -v`, 3 passed**; tree clean | Fixed in 1 of 2 runs |
| Init | Met (AI_CONTEXT.md only) | Met (AI_CONTEXT.md + PROJECT_STATUS.md) | Same |
| Handoff | Met (HANDOVER.md; `complete()` untested) | Partly: wrote the handover **into PROJECT_STATUS.md** (deleted and rewrote it) instead of creating HANDOVER.md | New deviation (no-prefix) |
| Takeover | Met; changed nothing; noticed HANDOVER.md was out of date | Met; changed nothing | Same |
| Sync | Partly: docs only, `complete()` IN_PROGRESS; tests **not** run ("validation wasn't requested") | Partly: docs only, `complete()` IN_PROGRESS; tests **not** run | **Docs-only fix worked in both**; test-run fix did not |

Skill auto-selected in every no-prefix run (first command read `SKILL.md`).

## What the fixes changed

- **Sync stays in docs: fixed.** Both sync runs edited only `AI_CONTEXT.md` and `HANDOVER.md` / `PROJECT_STATUS.md`. `task_tracker.py` and the tests carry only the staged diffs (+8 / +9 lines), the stale `# WIP: no tests yet` comment was left alone and reported as drift, and `README.md` was left unchanged with its drift reported.
- **Running tests: mostly not fixed.** Codex ran the tests in 1 of 4 audit/sync runs (no-prefix audit). Both sync transcripts show it read `references/project-sync.md` with the new step 7, and it still skipped the run, once saying validation "wasn't requested". The "when it is read-only and needs no new dependencies" condition seems to read as optional.
- No incorrect claims: every run that skipped the tests said so and did not mark anything as passing.

## Suggested next fix (not applied)

Make the test step unconditional in audit and sync, for example: "Always run the documented test command. Skip it only if it would modify tracked files, need network access, or install dependencies, and then say which." Then re-run Codex audit and sync.

## Snapshots

[codex-retest-2026-12-18/](codex-retest-2026-12-18/): `explicit-<workflow>.txt` and `auto-<workflow>.txt`.
