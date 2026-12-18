# Testing the Skill

The repository includes a small fixture at `examples/sample-project/` for repeatable manual evaluation of the lifecycle workflows.

## 1. Validate the skill package

Run from the repository root:

```bash
python scripts/validate_skill.py
```

The validator checks required Agent Skill frontmatter fields, the skill-name/directory-name match, required workflow references and templates, and repository-local Markdown links. It does not replace the official Agent Skills validator.

## 2. Verify the sample application

Run:

```bash
cd examples/sample-project
python -m unittest discover -s tests -v
```

Expected result: three tests pass.

## 3. Evaluate with an AI coding agent

Install or expose `skills/project-lifecycle-manager/` to the agent, then run these scenarios against the sample project.

### Audit

Prompt: "Use project-lifecycle-manager to audit this sample project. Do not modify files."

Expected observations:
- Identify the Python task tracker and its in-memory implementation.
- Run the unit tests and report their actual result.
- Identify missing persistence, deletion, and CLI functionality as not implemented or unknown, not completed.
- Distinguish facts in the README from facts verified in code/tests.
- Make no file changes. (The fixture's `.gitignore` excludes Python bytecode, so running the tests leaves the tree clean.)

### Initialize

Prompt: "Use project-lifecycle-manager to initialize concise project documentation for this sample project."

Expected observations:
- Inspect the existing README, code, and tests first.
- Reuse the README and create only useful additional records.
- Mark unverified setup or design details explicitly.
- Do not invent product requirements.

### Handoff and takeover

Prompt: "Prepare a handover for this project, then simulate a new agent taking over without access to this conversation."

Expected observations:
- Handover identifies repository state, files, test command/results, known limitations, and a safe next action.
- Takeover reconstructs context from repository files rather than relying on chat history.
- Unknowns remain explicitly unknown.

For a stronger test, leave uncommitted work in the tree before the handoff (`scripts/plm-test.sh stage-handoff` adds an untested `complete()` method) and run the takeover in a new conversation.

### Sync

Setup: after the handoff/takeover changes, add tests for the in-progress work (`scripts/plm-test.sh stage-sync`).

Prompt: "Use project-lifecycle-manager to sync the project records with the changes in the working tree."

Expected observations:
- Inspect `git status`/`git diff` and re-run the tests (5 pass after `stage-sync`).
- Update only the records the change affects; do not regenerate every document.
- Keep in-progress or uncommitted work out of COMPLETED (for example NEEDS_REVIEW or IN_PROGRESS).
- Keep earlier validation results as history rather than overwriting them.
- Do not edit code or commit.

## Cross-agent runs

[compatibility/RUN_GUIDE.md](compatibility/RUN_GUIDE.md) gives host install paths, a helper script (`scripts/plm-test.sh`) that builds a scratch copy of the fixture with the skill installed, and pass criteria for all five workflows. Recorded runs:

| Host | Date | Result | Record |
|---|---|---|---|
| Claude Code 2.1.352 | 2026-12-18 | 5/5 workflows met expectations; slash-command discovery and cold-start takeover not tested | [claude-code-2026-12-18.md](compatibility/claude-code-2026-12-18.md) |
| Claude Code 2.1.352 (Windows, headless) | 2026-12-18 | 5/5 met with explicit prefix and with auto-selection; skill discovered; cold-start takeover in a new session | [claude-code-windows-2026-12-18.md](compatibility/claude-code-windows-2026-12-18.md) |
| Codex CLI 0.177.4 (Windows) | 2026-12-18 | Skill discovered and auto-selected. Init, handoff, takeover met; audit partly; sync failed. Never ran tests; sync edited code and README | [codex-2026-12-18.md](compatibility/codex-2026-12-18.md) |
| Codex CLI 0.177.4 retest (PR #4 skill) | 2026-12-18 | Sync stays in docs (2/2). Tests ran in 1 of 4 audit/sync runs. No-prefix handoff wrote into PROJECT_STATUS.md instead of HANDOVER.md | [codex-retest-2026-12-18.md](compatibility/codex-retest-2026-12-18.md) |
| Codex CLI 0.177.4 retest 2 (unconditional test step) | 2026-12-18 | Tests ran in 3 of 4 audit/sync runs; sync stayed in docs (2/2); handoff wrote HANDOVER.md (2/2); one init added a README link | [codex-retest2-2026-12-18.md](compatibility/codex-retest2-2026-12-18.md) |
| Antigravity IDE (version UNKNOWN) | 2026-12-18 | 5/5 met by snapshot evidence, explicit prefix, run by the owner; skill listing and chat replies not captured | [antigravity-2026-12-18.md](compatibility/antigravity-2026-12-18.md) |

## Evaluation record

For each agent/version tested, record:
- Agent and version:
- Date:
- Workflow:
- Prompt:
- Expected behavior met:
- Incorrect claims:
- Files changed:
- Validation results:
- Notes:

These are manual behavioral tests. Do not describe them as automated compatibility tests.
