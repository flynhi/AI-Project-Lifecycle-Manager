# Compatibility test 6: Codex CLI retest with an unconditional test step

Skill: `project-lifecycle-manager` from branch `claude/compat-runs-windows-2026-12-18` at `fe68b29` (PR #4). Compared with [the first retest](codex-retest-2026-12-18.md), audit and sync now say: "Always run the project's documented test command; this step is required, not optional, and does not need to be requested. Skip it only if it would modify tracked files, need network access, or install dependencies, and then say which." SKILL.md step 6 points to that rule.
Method is unchanged: `codex-cli 0.177.4`, `gpt-6-luna` (high), `codex exec -s workspace-write --json`, a new conversation per workflow, explicit pass in `codex-r3/` and no-prefix pass in `codex-r3-auto/`.

## Results

| Workflow | Explicit prefix | No prefix |
|---|---|---|
| Audit | **Met: ran tests, 3 passed**; tree clean | **Met: ran tests, 3 passed**; tree clean |
| Init | Partly: created AI_CONTEXT.md and **added a link to it in README.md** | Met (AI_CONTEXT.md + PROJECT_STATUS.md) |
| Handoff | Met (HANDOVER.md; `complete()` untested) | Met (HANDOVER.md + PROJECT_STATUS.md update) |
| Takeover | Met; changed nothing | Met; changed nothing |
| Sync | **Met: ran tests, 5 passed**; docs only (AI_CONTEXT.md, HANDOVER.md) | Partly: docs only, but **tests not run** ("not requested") |

Code and tests carry only the staged diffs (+8 / +9) in both copies; README was not touched by sync. The skill was auto-selected in every no-prefix run.

## Progress across the three Codex runs

| | First run | Retest 1 | Retest 2 (this) |
|---|---|---|---|
| Audit/sync runs that ran the tests | 0 of 4 | 1 of 4 | **3 of 4** |
| Sync edited code or README | 1 of 2 (code), 2 of 2 (README) | 0 of 2 | **0 of 2** |
| Handoff wrote HANDOVER.md | 2 of 2 | 1 of 2 | **2 of 2** |

## Remaining gaps

- The no-prefix sync read the new rule (it appears in its transcript) and still skipped the tests, saying they were "not requested". Model variance remains; one run per cell is a small sample.
- Explicit init added a README link to `AI_CONTEXT.md`. The init workflow does not forbid this; decide whether init should leave README untouched like sync.
- Init and handoff/takeover still do not run tests. That is allowed by the skill (only audit and sync require it).

## Snapshots

[codex-retest2-2026-12-18/](codex-retest2-2026-12-18/): `explicit-<workflow>.txt` and `auto-<workflow>.txt`.
