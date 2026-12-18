# Installation

The portable skill lives in `skills/project-lifecycle-manager/`. Copy that complete directory into a location discovered by your coding agent. Keep `SKILL.md`, `references/`, and `templates/` together.

The examples below describe documented discovery paths as of December 2026. Host versions can change; consult the linked official documentation if your installation differs.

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

Invoke it explicitly with:

```text
$project-lifecycle-manager
```

Then specify a workflow, for example: `audit this repository`. Codex may also select a skill automatically when the request matches its description. If a newly installed or updated skill does not appear, restart Codex.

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

Antigravity supports workspace and global skill locations.

**Workspace installation:**

```bash
mkdir -p .agents/skills
cp -R skills/project-lifecycle-manager .agents/skills/
```

**Global installation:**

Choose one of the documented locations for your Antigravity installation:

- `~/.agents/skills/project-lifecycle-manager/` — shared Agent Skills location.
- `~/.gemini/config/skills/project-lifecycle-manager/` — Antigravity global configuration location.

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
