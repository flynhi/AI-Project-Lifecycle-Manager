# Installation

The portable skill lives in `skills/project-lifecycle-manager/`. Copy that complete directory into a location discovered by your coding agent. Keep `SKILL.md`, `references/`, and `templates/` together.

The examples below describe documented discovery paths as of December 2026 (last checked 2026-12-18). Host versions can change; consult the linked official documentation if your installation differs.

## Codex

Codex discovers repository skills in `.agents/skills/` and user-level skills in `~/.agents/skills/`.

**Project installation (recommended for a team):**

From the repository root, copy the skill folder:

```bash
mkdir -p .agents/skills
cp -R skills/project-lifecycle-manager .agents/skills/
```

**User installation (available across repositories):**

```bash
mkdir -p ~/.agents/skills
cp -R skills/project-lifecycle-manager ~/.agents/skills/
```

Codex checks `.agents/skills/` in the directory you launch it from, each parent directory, and the repository root.

Invoke it explicitly by typing `$` and choosing the skill, or pick it from `/skills` (Codex CLI and IDE extension):

```text
$project-lifecycle-manager
```

Then specify a workflow, for example: `audit this repository`. Codex may also select a skill automatically when the request matches its description. Codex detects skill changes automatically; if a newly installed or updated skill does not appear, restart Codex.

Official guide: [Build skills for ChatGPT and Codex](https://learn.chatgpt.com/docs/build-skills).

## Claude Code

Claude Code discovers project skills in `.claude/skills/` and personal skills in `~/.claude/skills/`.

**Project installation:**

```bash
mkdir -p .claude/skills
cp -R skills/project-lifecycle-manager .claude/skills/
```

**Personal installation:**

```bash
mkdir -p ~/.claude/skills
cp -R skills/project-lifecycle-manager ~/.claude/skills/
```

Invoke the skill as a slash command:

```text
/project-lifecycle-manager
```

Then describe the workflow you want, such as `takeover` or `handoff`.

Official guide: [Agent Skills — Claude documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

## Google Antigravity

Antigravity supports workspace and global skill locations. The IDE and the CLI read different global locations.

**Workspace installation (IDE and CLI):**

```bash
mkdir -p .agents/skills
cp -R skills/project-lifecycle-manager .agents/skills/
```

**Global installation:**

```bash
mkdir -p ~/.gemini/config/skills
cp -R skills/project-lifecycle-manager ~/.gemini/config/skills/
```

- `~/.gemini/config/skills/` works in both the IDE and the CLI, and takes precedence over `~/.agents/skills/`.
- `~/.agents/skills/` (the shared Agent Skills location) is read by the **CLI only**. The IDE does not read it, so use `~/.gemini/config/skills/` if you use the IDE.

Antigravity converts eligible skills into slash commands. In the CLI, use `/project-lifecycle-manager`; if you add or edit a skill during an active session, run `/skills reload` or start a new conversation. In the IDE, inspect the Customizations menu to confirm the skill is loaded.

Official guide: [Google Antigravity — Agent skills](https://antigravity.google/docs/skills/).

## Other agents

If your agent supports the Agent Skills folder convention, install the complete directory in its documented skills location. If it does not support skills, add a short instruction to its project rules pointing to:

```text
skills/project-lifecycle-manager/SKILL.md
```

Ask the agent to read the main skill and the relevant workflow reference before acting. The natural-language fallback works even when the host does not expose slash commands.

## Updating

Replace the installed skill directory with the latest repository version. Preserve project-specific instructions outside the skill directory. Restart or reload the agent if required by the host.

## Important compatibility note

The core instructions and workflow references are host-independent. Slash-command syntax, discovery paths, and reload behavior are host-specific; do not assume one command convention works in every agent.
