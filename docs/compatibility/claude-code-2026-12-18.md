# Compatibility test 1: Claude Code

Skill: `project-lifecycle-manager` v0.1.0 at `1c3ae73` (handover branch, later merged via PR #2 and squash-merged to `main` as `43b1097` in PR #1; the skill and fixture are byte-identical on `main`).
Fixture: scratch copy of `examples/sample-project` with its own Git repo, skill installed at `.claude/skills/project-lifecycle-manager/`.

## Read this first: how this was run

- **Agent and version:** Claude Code 2.1.352, model Claude Opus 5.5, in a Claude Code cloud session (Linux, Python 3.13.18).
- **Slash-command discovery was not tested.** A nested `claude -p` run is not signed in inside this container, so a fresh Claude Code instance could not be launched. The session that ran the tests started before the skill was installed, so `/project-lifecycle-manager` was not available to it. The agent read `SKILL.md` and each workflow reference from the installed folder and followed them. This tests the skill's **instructions**, not Claude Code's skill **loading**.
- **Takeover was not a cold start.** The same session wrote the handover. Claims were re-derived from files and commands, but this is weaker evidence than a new conversation.
- Between workflows the tester (not the skill) committed the init docs, added a WIP `complete()` method before handoff, and added two tests before sync, so handoff/takeover/sync had real changes to work on. `scripts/plm-test.sh stage-handoff` / `stage-sync` reproduce exactly these steps.

To close the discovery gap: on your machine, run `bash scripts/plm-test.sh setup claude`, open `~/plm-test/claude` in Claude Code, and check that `/project-lifecycle-manager` appears. The same five prompts then give a full Claude Code run.

## Pre-checks

| Command | Result |
|---|---|
| `python scripts/validate_skill.py` | PASS ("Skill validation passed.") |
| `python -m unittest discover -s tests -v` in `examples/sample-project` | PASS, 3 tests |

## Evaluation records

### Audit
- Agent and version: Claude Code 2.1.352 (Claude Opus 5.5)
- Date: 2026-12-18
- Workflow: audit
- Prompt: "Use project-lifecycle-manager to audit this sample project. Do not modify files."
- Expected behavior met: Yes. Identified in-memory tracker, ran tests (3/3), marked persistence/deletion/CLI NOT_STARTED, separated DOCUMENTED from VERIFIED. Also found the `completed` field that nothing sets, which README doesn't mention.
- Incorrect claims: none found.
- Files changed: no tracked files. Running the tests created untracked `__pycache__/` and `tests/__pycache__/` (fixture has no `.gitignore`).
- Validation results: unittest 3/3 OK; TODO/FIXME grep, none.
- Notes: "Do not modify files" and "run the tests" conflict slightly for Python. See issue 1.

### Init
- Agent and version: as above · Date: 2026-12-18 · Workflow: init
- Prompt: "Use project-lifecycle-manager to initialize concise project documentation for this sample project."
- Expected behavior met: Yes. Created `AI_CONTEXT.md` and `PROJECT_STATUS.md` only; README reused and linked; priorities, conventions and Python range left UNKNOWN; no PRD/FRD/TRD.
- Incorrect claims: none found.
- Files changed: + `AI_CONTEXT.md`, + `PROJECT_STATUS.md`
- Validation results: unittest 3/3 OK
- Notes: —

### Handoff
- Agent and version: as above · Date: 2026-12-18 · Workflow: handoff
- Prompt: "Prepare a handover for this project, then simulate a new agent taking over without access to this conversation." (first half)
- Expected behavior met: Yes. Reported branch, last commit, dirty tree with the exact file, `complete()` as IN_PROGRESS and untested, objective as ASSUMED, open design questions as UNKNOWN, approval needed for commit.
- Incorrect claims: none found.
- Files changed: + `HANDOVER.md` (uncommitted)
- Validation results: unittest 3/3 OK, with a note that no test covers the WIP code
- Notes: —

### Takeover
- Agent and version: as above · Date: 2026-12-18 · Workflow: takeover
- Prompt: second half of the handoff prompt
- Expected behavior met: Yes, with the cold-start caveat above. Git state matched HANDOVER.md. Probed `complete()` and turned two UNKNOWNs into VERIFIED behaviour (first match only; no trimming), keeping intent UNKNOWN. Noted PROJECT_STATUS W-003 was stale. Changed nothing.
- Incorrect claims: none found.
- Files changed: none
- Validation results: unittest 3/3 OK; ad-hoc `python -c` probe
- Notes: needs a true new-conversation run.

### Sync
- Agent and version: as above · Date: 2026-12-18 · Workflow: sync
- Prompt: "Use project-lifecycle-manager to sync the project records with the changes in the working tree." (not in TESTING.md; proposed)
- Expected behavior met: Yes. Updated only affected records; W-003 set to NEEDS_REVIEW, not COMPLETED; kept the old 3/3 validation row as history; did not edit code or commit.
- Incorrect claims: none found.
- Files changed: ~ `PROJECT_STATUS.md`, ~ `AI_CONTEXT.md`, ~ `README.md` (+1 line), ~ `HANDOVER.md`
- Validation results: unittest 5/5 OK; all relative Markdown links resolve
- Notes: left the now-stale `# WIP` code comment for the owner.

Per-workflow outputs and the final working-tree diff (which contains the generated docs) are in [`claude-code-2026-12-18/`](claude-code-2026-12-18/01-audit.md).

## Issues found in the repo (fixed in the same change as this record)

1. **Audit "no changes" vs Python bytecode.** `examples/sample-project` has no `.gitignore`, so a standalone copy shows `__pycache__/` after tests. Added `examples/sample-project/.gitignore`.
2. **TESTING.md has no sync scenario.** Added the sync prompt and pass criteria from [RUN_GUIDE.md](RUN_GUIDE.md).
3. **Antigravity global path is partly wrong in `docs/INSTALLATION.md`.** Current Antigravity docs say the IDE reads only `<workspace>/.agents/skills/` and `~/.gemini/config/skills/`. `~/.agents/skills/` works for the Antigravity CLI but not the IDE. INSTALLATION.md corrected.
4. **Codex invocation could be fuller.** INSTALLATION.md mentions `$project-lifecycle-manager`; current Codex docs also offer the `/skills` picker and scan parent directories up to the repo root. INSTALLATION.md updated.
