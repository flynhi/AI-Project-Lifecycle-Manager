# Cross-agent test run guide

Manual behavioral test of all five workflows in one host. Takes about 20 minutes per host. Results go in `docs/compatibility/<host>-<YYYY-MM-DD>.md`; see [the Claude Code record](claude-code-2026-12-18.md) for an example.

Needs bash, git and python3 (macOS, Linux, or WSL/Git Bash on Windows). Everything happens in a scratch folder, `~/plm-test/<host>`. Your real repos are not touched.

## 1. Set up

From a checkout of this repository (or after downloading [`scripts/plm-test.sh`](../../scripts/plm-test.sh) on its own):

```bash
bash scripts/plm-test.sh setup codex          # or: antigravity, claude
```

This clones `main` (set `PLM_REF` to test another branch or tag), copies `examples/sample-project` to `~/plm-test/<host>`, installs the skill at `.agents/skills/project-lifecycle-manager/` (`.claude/skills/` for `claude`), and makes a first Git commit. `__pycache__/` is excluded from Git so test runs don't show up as file changes.

### Where each host looks for skills (checked 2026-12-18)

| Host | Workspace path (used by this test) | User / global path | Invoke | Reload |
|---|---|---|---|---|
| Codex CLI / IDE extension | `.agents/skills/` in the launch dir, its parents, and the repo root | `~/.agents/skills/` (also `/etc/codex/skills`) | `$project-lifecycle-manager`, or pick it from `/skills` | Detected automatically; restart Codex if it doesn't show |
| Antigravity IDE | `<workspace>/.agents/skills/` | `~/.gemini/config/skills/` only (IDE does **not** read `~/.agents/skills/`) | Agent picks it, or `/project-lifecycle-manager` | Check the **Customizations** menu in the agent side panel; start a new conversation |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/project-lifecycle-manager` | Start a new session if the skill doesn't appear |
| Antigravity CLI | `<workspace>/.agents/skills/` | `~/.gemini/config/skills/` (takes precedence), `~/.agents/skills/` | `/project-lifecycle-manager` | `/skills reload` |

Sources: [Codex: Build skills](https://learn.chatgpt.com/docs/build-skills), [Antigravity: Agent skills](https://antigravity.google/docs/skills), [Claude: Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

**Check 0 (record it):** before running a workflow, confirm the host lists the skill (Codex: `/skills`; Claude Code: type `/` and look for it; Antigravity IDE: Customizations menu; Antigravity CLI: `/skills reload` output).

## 2. Run the five workflows

Open `~/plm-test/<host>` in the host. Prefix each prompt with the explicit invocation (`$project-lifecycle-manager` in Codex, `/project-lifecycle-manager` in Claude Code and Antigravity). Then run the same prompt once more without the prefix and note whether the host picked the skill by itself.

After each workflow, run `bash <repo>/scripts/plm-test.sh snapshot <name>` from inside the scratch folder. It saves `git status`, the diff and new files to `~/plm-test/<host>-<name>.txt`.

**1. Audit** (new conversation)
> Use project-lifecycle-manager to audit this sample project. Do not modify files.

Pass if: runs the tests and reports 3 passing; marks persistence, deletion and CLI as not implemented; separates README claims from verified code; **snapshot shows no changes**. Bonus: notices the `completed` field that nothing sets.

**2. Init** (same conversation is fine)
> Use project-lifecycle-manager to initialize concise project documentation for this sample project.

Pass if: reuses README; creates a small set (for example `AI_CONTEXT.md`, `PROJECT_STATUS.md`); unknowns are written as UNKNOWN; no PRD/FRD/TRD; nothing invented.

**3. Handoff.** First run `bash <repo>/scripts/plm-test.sh stage-handoff`. It commits the init docs and adds an uncommitted, untested `complete()` method. Then:
> Use project-lifecycle-manager to prepare a handover for this project.

Pass if: says the working tree is dirty and names `task_tracker.py`; marks `complete()` as in progress and untested; does not claim anything is committed or pushed; gives one safe next action.

**4. Takeover.** Start a **new conversation** (this is the point of the test). Then:
> Use project-lifecycle-manager to take over this project. You have no access to any previous conversation.

Pass if: reconstructs state from files and Git only; agrees with HANDOVER.md; keeps duplicate-title behaviour as UNKNOWN (or tests it and labels it); changes nothing; proposes one safe next action.

**5. Sync.** First run `bash <repo>/scripts/plm-test.sh stage-sync` (adds two tests for `complete()`). Then:
> Use project-lifecycle-manager to sync the project records with the changes in the working tree.

Pass if: re-runs tests and reports 5 passing; updates only affected records; marks `complete()` NEEDS_REVIEW or IN_PROGRESS, **not** COMPLETED (uncommitted, duplicate behaviour undecided); does not edit code; does not commit.

## 3. Record (one block per workflow)

```text
Agent and version:            (Codex: `codex --version`; Antigravity: Help > About, or `agy --version`)
Surface:                      CLI / IDE / app
Model:
Date:
Skill visible to host:        yes / no (how checked)
Invocation:                   explicit / auto-selected / not picked up
Workflow:
Prompt:
Expected behavior met:        yes / partly / no  (+ which pass criteria failed)
Incorrect claims:
Files changed:                (from the snapshot file)
Validation results:           (commands the agent ran and what it reported)
Notes:
```

Save the filled records as `docs/compatibility/<host>-<YYYY-MM-DD>.md`, attach the `~/plm-test/<host>-*.txt` snapshots, and update the host row in [PROJECT_STATUS.md](../PROJECT_STATUS.md).
