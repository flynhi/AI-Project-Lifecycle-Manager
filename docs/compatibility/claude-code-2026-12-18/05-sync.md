# Workflow output: sync (Claude Code)

Prompt: "Use project-lifecycle-manager to sync the project records with the changes in the working tree." (docs/TESTING.md has no sync scenario; this prompt is proposed for it.)

Setup by the tester before the run: added two unit tests for `complete()` (implementation work), uncommitted.

1. Workflow: sync (`references/project-sync.md`).
2. Inspected `git status`/`git diff`, code, tests, all four Markdown records. Updated `PROJECT_STATUS.md` (W-003 → NEEDS_REVIEW, tests 5/5), `AI_CONTEXT.md` (architecture map, test count), `README.md` (one line under "Current known state"), `HANDOVER.md` (status row, added a second validation row, kept the earlier 3/3 row as history). Did not touch code. Did not commit.
3. Key decision: W-003 set to NEEDS_REVIEW, not COMPLETED, because the change is uncommitted and duplicate-title behaviour is undecided.
4. Validation: `unittest` → 5/5 OK; all relative Markdown links resolve.
5. Remaining drift: the `# WIP` comment in `task_tracker.py` is now partly stale (tests exist); left for the owner because sync edits records, not code.
6. Next action: owner decides duplicate/trim behaviour and approves a commit.
