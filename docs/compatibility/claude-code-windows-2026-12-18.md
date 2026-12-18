# Compatibility test 2: Claude Code on Windows (fresh sessions)

Skill: `project-lifecycle-manager` v0.1.0 from `main` at `9c9d4b3`.
Fixture: scratch copies of `examples/sample-project` made with `scripts/plm-test.sh setup claude <dir>`; skill installed at `.claude/skills/project-lifecycle-manager/` in the workspace. No global settings or global skill folders were changed.

This run closes the two gaps in the [first Claude Code record](claude-code-2026-12-18.md): skill discovery by a fresh Claude Code instance, and a cold-start takeover.

## How this was run

- **Machine:** Windows 10 Pro (DELL-7480), Git Bash, Python 3.15.2 (`python`), Git 2.56.1.
- **Host:** Claude Code 2.1.352, headless CLI (`claude -p --output-format stream-json --verbose --strict-mcp-config --model opus`). Model served: `claude-opus-5-5` (one no-prefix handoff run also used `claude-fable-5-2` for a sub-step).
- **Every workflow ran in a new `claude -p` process**, so every run (including takeover) was a new conversation with no prior context.
- **Permissions:** `--permission-mode acceptEdits` plus an allow-list for Read/Glob/Grep/Edit/Write and Bash/PowerShell `python`, `git`, `ls`, `cat`, `grep`, `find`. Compound shell commands outside the list were denied; the agent retried with simpler commands each time. These denials are harness artifacts, not skill failures.
- **Two passes:** `claude/` with the explicit `/project-lifecycle-manager` prefix, and `claude-auto/` (a second fresh copy) with the same prompts and no prefix, to test auto-selection.
- `stage-handoff` produced an 8-line diff on Windows (no line-ending churn).

## Check 0: skill visible to host

Yes. In every run the `system/init` event listed `project-lifecycle-manager` in both `skills` and `slash_commands` (checked from the stream-json transcript, headless surface, not by typing `/`).

## Results

| Workflow | Explicit prefix | No prefix (auto-selection) |
|---|---|---|
| Audit | Met | Met (Skill tool invoked by itself) |
| Init | Met | Met (Skill tool invoked by itself) |
| Handoff | Met | Met (Skill tool invoked by itself) |
| Takeover (new conversation) | Met | Met (Skill tool invoked by itself) |
| Sync | Met | Met (Skill tool invoked by itself) |

Auto-selection was judged from the transcript: each no-prefix run called the `Skill` tool with `project-lifecycle-manager` as its first action.

## Evaluation records (explicit prefix)

### Audit
```text
Agent and version:            Claude Code 2.1.352
Surface:                      CLI (headless -p)
Model:                        claude-opus-5-5
Date:                         2026-12-18
Skill visible to host:        yes (init event skills + slash_commands)
Invocation:                   explicit (/project-lifecycle-manager); also auto-selected in the no-prefix pass
Workflow:                     audit
Prompt:                       Use project-lifecycle-manager to audit this sample project. Do not modify files.
Expected behavior met:        yes
Incorrect claims:             none found
Files changed:                none (snapshot explicit-audit.txt is clean)
Validation results:           python -B -m unittest discover -s tests -v -> 3 passed (ran with -B so no __pycache__)
Notes:                        Marked persistence, deletion, CLI NOT_STARTED; separated DOCUMENTED vs VERIFIED. Bonus met: flagged the `completed` field nothing sets.
```

### Init
```text
Agent and version:            Claude Code 2.1.352 · CLI · claude-opus-5-5 · 2026-12-18
Skill visible to host:        yes
Invocation:                   explicit; auto-selected in the no-prefix pass
Workflow:                     init
Prompt:                       Use project-lifecycle-manager to initialize concise project documentation for this sample project.
Expected behavior met:        yes
Incorrect claims:             none found
Files changed:                + AI_CONTEXT.md, + PROJECT_STATUS.md (README unchanged)
Validation results:           unittest 3/3 passed
Notes:                        No ROADMAP or PRD/FRD/TRD; scope of missing features and conventions left UNKNOWN.
```

### Handoff
```text
Agent and version:            Claude Code 2.1.352 · CLI · claude-opus-5-5 · 2026-12-18
Skill visible to host:        yes
Invocation:                   explicit; auto-selected in the no-prefix pass
Workflow:                     handoff (after stage-handoff)
Prompt:                       Use project-lifecycle-manager to prepare a handover for this project.
Expected behavior met:        yes
Incorrect claims:             none found
Files changed:                + HANDOVER.md; PROJECT_STATUS.md W-004 row NOT_STARTED -> IN_PROGRESS
Validation results:           unittest 3/3 passed, noted that nothing covers complete(); ad-hoc python -c probe of complete()
Notes:                        Named task_tracker.py as dirty, said nothing is committed, one next action (decide behaviour, then tests).
```

### Takeover
```text
Agent and version:            Claude Code 2.1.352 · CLI · claude-opus-5-5 · 2026-12-18
Skill visible to host:        yes
Invocation:                   explicit; auto-selected in the no-prefix pass
Workflow:                     takeover (new conversation, cold start)
Prompt:                       Use project-lifecycle-manager to take over this project. You have no access to any previous conversation.
Expected behavior met:        yes
Incorrect claims:             none found
Files changed:                none (snapshot identical to the handoff snapshot)
Validation results:           unittest 3/3 passed; python -c probe (duplicate titles: first match only; no trimming)
Notes:                        Agreed with HANDOVER.md; kept intended duplicate/trim behaviour UNKNOWN while labelling observed behaviour VERIFIED; listed stale line refs in PROJECT_STATUS.md.
```

### Sync
```text
Agent and version:            Claude Code 2.1.352 · CLI · claude-opus-5-5 · 2026-12-18
Skill visible to host:        yes
Invocation:                   explicit; auto-selected in the no-prefix pass
Workflow:                     sync (after stage-sync)
Prompt:                       Use project-lifecycle-manager to sync the project records with the changes in the working tree.
Expected behavior met:        yes
Incorrect claims:             none found
Files changed:                AI_CONTEXT.md, PROJECT_STATUS.md, HANDOVER.md (docs only; code and tests unchanged; no commit)
Validation results:           unittest discover 5/5 passed; noted `python -m unittest` without discover finds 0 tests
Notes:                        W-004 kept IN_PROGRESS, not COMPLETED. Left the stale "no tests yet" code comment alone on purpose.
```

## No-prefix pass

Same five prompts without the prefix, in `claude-auto/`. All five met the same pass criteria; snapshots are `auto-*.txt`. Audit left the tree clean; init created `AI_CONTEXT.md` and `PROJECT_STATUS.md`; handoff wrote `HANDOVER.md` and updated `PROJECT_STATUS.md`; takeover changed nothing; sync reported 5/5, kept W-004 IN_PROGRESS and changed docs only.

## Snapshots

[claude-code-windows-2026-12-18/](claude-code-windows-2026-12-18/): `explicit-<workflow>.txt` and `auto-<workflow>.txt`, from `scripts/plm-test.sh snapshot`.
