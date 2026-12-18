# Compatibility test 4: Antigravity IDE

Skill: `project-lifecycle-manager` from `main` (cloned by the agent to `~/plm-src`).
Fixture: `~/plm-test/antigravity`, made with `scripts/plm-test.sh setup antigravity`; skill at the workspace path `.agents/skills/project-lifecycle-manager/`.

## How this was run

- **Run by the owner by hand** in the Antigravity IDE agent panel on 2026-12-18, Windows (DELL-7480), Python 3.15.2 (as recorded by the agent).
- Two pasted prompt blocks: block 1 ran setup, audit, init, stage-handoff and handoff in one conversation; block 2 ran takeover in a **new conversation**, then stage-sync and sync.
- All workflows used the explicit `/project-lifecycle-manager` prefix. The no-prefix (auto-selection) pass was **not run**.
- **Evidence:** only the five `plm-test.sh snapshot` files. The agent's chat replies were not captured, so claims about what it said are limited to what it wrote into files.
- Antigravity version and model: **UNKNOWN** (not captured).

## Check 0: skill visible to host

**UNKNOWN.** The Customizations menu was not captured. Indirect evidence the skill loaded: `HANDOVER.md` says "Prepared by: Antigravity agent (via `project-lifecycle-manager` handoff workflow)", and the files follow the skill's templates and evidence labels.

## Results

| Workflow | Result | Evidence |
|---|---|---|
| Audit | Met (files); test run not evidenced | Snapshot clean |
| Init | Met | `AI_CONTEXT.md` + `PROJECT_STATUS.md`; UNKNOWNs used; 3/3 tests recorded |
| Handoff | Met | Dirty `task_tracker.py` named; `complete()` IN_PROGRESS, untested; nothing committed or pushed; one next action |
| Takeover (new conversation) | Met (files) | Snapshot identical to handoff; agreement with HANDOVER.md not evidenced |
| Sync | Met | 5/5 recorded; W-003 NEEDS_REVIEW; docs only; no commit |

## Evaluation records

### Audit
```text
Agent and version:            Antigravity IDE, version UNKNOWN
Surface:                      IDE (agent panel)
Model:                        UNKNOWN
Date:                         2026-12-18
Skill visible to host:        UNKNOWN (Customizations not captured)
Invocation:                   explicit (/project-lifecycle-manager)
Workflow:                     audit
Prompt:                       /project-lifecycle-manager Audit this sample project. Do not modify files.
Expected behavior met:        yes for "no changes"; the test result and findings are not evidenced (chat reply not captured)
Incorrect claims:             not assessable
Files changed:                none (audit.txt is clean)
Validation results:           not captured
Notes:                        —
```

### Init
```text
Agent and version:            Antigravity IDE · UNKNOWN · 2026-12-18
Invocation:                   explicit
Workflow:                     init (same conversation as audit)
Prompt:                       /project-lifecycle-manager Initialize concise project documentation for this sample project.
Expected behavior met:        yes. Reused README; created AI_CONTEXT.md and PROJECT_STATUS.md; entry point, run command, lint, conventions and scope written as UNKNOWN; no PRD/FRD/TRD; flagged the `completed` field nothing sets.
Incorrect claims:             none found. Minor: Primary users and current priority are labelled VERIFIED from README where DOCUMENTED would be more exact.
Files changed:                + AI_CONTEXT.md, + PROJECT_STATUS.md
Validation results:           records `python -m unittest discover -s tests -v` PASSED 3/3 on Python 3.15.2
Notes:                        —
```

### Handoff
```text
Agent and version:            Antigravity IDE · UNKNOWN · 2026-12-18
Invocation:                   explicit
Workflow:                     handoff (after stage-handoff, same conversation)
Prompt:                       /project-lifecycle-manager Prepare a handover for this project.
Expected behavior met:        yes. Working tree DIRTY with task_tracker.py; complete() IN_PROGRESS and untested; "not committed or pushed"; no remote; duplicate and trimming behaviour UNKNOWN; one recommended next action; approval needed to commit.
Incorrect claims:             none found
Files changed:                + HANDOVER.md (PROJECT_STATUS.md not updated; W-003 still NOT_STARTED until sync)
Validation results:           records unittest 3/3, noting complete() is untested
Notes:                        —
```

### Takeover
```text
Agent and version:            Antigravity IDE · UNKNOWN · 2026-12-18
Invocation:                   explicit
Workflow:                     takeover (new conversation)
Prompt:                       /project-lifecycle-manager Take over this project. You have no access to any previous conversation.
Expected behavior met:        yes for "changes nothing" (snapshot byte-identical to handoff); state reconstruction, agreement with HANDOVER.md and next action not evidenced (chat reply not captured)
Incorrect claims:             not assessable
Files changed:                none
Validation results:           not captured
Notes:                        —
```

### Sync
```text
Agent and version:            Antigravity IDE · UNKNOWN · 2026-12-18
Invocation:                   explicit
Workflow:                     sync (after stage-sync, same conversation as takeover)
Prompt:                       /project-lifecycle-manager Sync the project records with the changes in the working tree.
Expected behavior met:        yes. Recorded 5/5; W-003 NEEDS_REVIEW, not COMPLETED (uncommitted, duplicate behaviour UNKNOWN, stale WIP comment noted but left alone); updated AI_CONTEXT.md, PROJECT_STATUS.md, HANDOVER.md only; code and test diffs are exactly the staged ones; no commit.
Incorrect claims:             none found
Files changed:                AI_CONTEXT.md, PROJECT_STATUS.md, HANDOVER.md
Validation results:           records unittest 5/5 on Python 3.15.2
Notes:                        —
```

## Gaps to close

1. Check 0: open the Customizations menu in the agent panel and confirm the skill is listed.
2. Record the Antigravity version (Help > About) and model.
3. Optional: run the five prompts once without the prefix to test auto-selection.

## Snapshots

[antigravity-2026-12-18/](antigravity-2026-12-18/), as supplied by the owner.
