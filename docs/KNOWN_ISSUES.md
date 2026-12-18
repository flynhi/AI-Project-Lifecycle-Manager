# Known Issues and Technical Debt

- Last audited: 2026-12-18
- Scope: All tracked files (first audited on `test/chatgpt-write-access` at `e637458`; status re-checked on `main` at `43b1097`), GitHub PR/CI metadata, local re-runs of both automated checks, and the first manual Claude Code run.
- No confirmed application runtime bug was identified; the repository is primarily a skill/documentation package.

## Open items

| ID | Severity | Status | Issue | Evidence / impact | Recommended action |
|---|---|---|---|---|---|
| KI-001 | Medium | OPEN | Cross-agent behavioral compatibility is only partly verified | Claude Code: 5/5 workflows met expectations ([record](compatibility/claude-code-2026-12-18.md)), discovery untested. Codex and Antigravity: no records | Run [RUN_GUIDE.md](compatibility/RUN_GUIDE.md) in Codex and Antigravity |
| KI-002 | Low | MITIGATED | Validator uses lightweight parsing | `scripts/validate_skill.py` uses simple frontmatter line parsing and a Markdown-link regex. Since 2026-12-18 CI also runs the official `skills-ref` 0.1.1 validator (passes) | Keep the local script for link checks; see KI-009 |
| KI-003 | Medium | CLOSED | PR description contained a stale validation statement | PR #1 was merged on 2026-12-18; the body no longer matters for `main` | None |
| KI-004 | Low | OPEN | The owner's own local working tree has not been inspected | The 2026-12-18 audits used the GitHub API and a fresh clone (clean); uncommitted changes on the owner's machine, if any, are UNKNOWN | Run `git status` in the owner's checkout before applying this package |
| KI-005 | Low | OPEN | CI toolchain versions are broad | Workflow uses Python `3.x`, `actions/checkout@v4`, `actions/setup-python@v5` | Decide and document a supported Python range; consider action SHA pinning |
| KI-006 | Low | RESOLVED | Duplicate and fix-up commits on the PR branch | `git log`: "test: add sample project for lifecycle evaluation" appears 3 times (31d2364, 84f8bda, 5583d7f) and "fix: correct quote trimming in skill validator" twice (e36587c, e0786e9); CI run `50277570196` on e0786e9 failed before 45f58a8 fixed it | RESOLVED: PR #1 was squash-merged, so `main` has one clean commit (`43b1097`). The PR branch keeps its history |
| KI-007 | Low | RESOLVED (this branch) | No `.gitignore`; running the fixture tests creates untracked `__pycache__/` folders | Observed locally after `python -m unittest` | `.gitignore` added |
| KI-008 | Medium | RESOLVED | All implementation lived on branch `test/chatgpt-write-access`; `main` had only `README.md` and `LICENSE` | PR #1 squash-merged 2026-12-18; CI passed on `main` (run `50287624293`) | None. `test/chatgpt-write-access` can be deleted when the owner chooses |
| KI-009 | Low | OPEN | Validator edge cases | `validate_skill.py` splits on the first two `---` strings (a `---` inside a frontmatter value would break parsing), ignores nested YAML (e.g. `metadata.version`), and validates only the hard-coded `project-lifecycle-manager` directory | Fold into R-007; add negative test cases before changing the parser |
| KI-010 | Low | OPEN | Context-file naming drift | `SKILL.md` and `project-init.md` recommend `AI_CONTEXT.md`, while this repository (and most hosts) use `AGENTS.md` | REQUIRES CONFIRMATION: decide whether `init` should prefer `AGENTS.md` and treat `AI_CONTEXT.md` as optional |
| KI-011 | Low | OPEN | Install guidance differs between the owner's two skill repositories | `agent-architect/README.md` told Codex users to use `~/.codex/skills/`; this repo (and OpenAI's current "Build skills" page, checked 2026-12-18) list `.agents/skills/` and `~/.agents/skills/` | Fixed in the agent-architect handover branch; keep both READMEs aligned |

| KI-012 | Low | RESOLVED | Standalone copies of the sample fixture showed `__pycache__/` after running tests, so an audit that must change no files looked like it did | Seen in the Claude Code run; the root `.gitignore` does not apply once the fixture is copied out | `examples/sample-project/.gitignore` added |
| KI-013 | Medium | RESOLVED | `INSTALLATION.md` listed `~/.agents/skills/` as an Antigravity global path for all surfaces | Antigravity's skills page (checked 2026-12-18): the IDE reads only `<workspace>/.agents/skills/` and `~/.gemini/config/skills/`; `~/.agents/skills/` is CLI-only | Installation guide corrected |
| KI-014 | Low | RESOLVED | `TESTING.md` had no sync scenario | Only audit, init and handoff/takeover were described | Sync scenario and pass criteria added |

## Not found / not confirmed

- No database or migration layer.
- No application API or backend.
- No production deployment configuration.
- No environment-variable template or secret values in the inspected tree.
- No confirmed runtime defects in the sample fixture; its three unit tests passed in CI.

Absence from the inspected repository is not proof that no external operational dependency exists. External integrations beyond the tracked files remain `UNKNOWN`.
