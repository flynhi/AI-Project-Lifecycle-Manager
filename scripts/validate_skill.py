#!/usr/bin/env python3
"""Validate the portable Agent Skill structure and local Markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "project-lifecycle-manager"
SKILL_FILE = SKILL_DIR / "SKILL.md"
REQUIRED_REFERENCES = (
    "project-init.md",
    "project-audit.md",
    "project-handoff.md",
    "project-takeover.md",
    "project-sync.md",
    "evidence-and-status.md",
    "safe-operations.md",
)
REQUIRED_TEMPLATES = (
    "AI_CONTEXT.md",
    "PROJECT_STATUS.md",
    "ROADMAP.md",
    "HANDOVER.md",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def validate_frontmatter() -> None:
    if not SKILL_FILE.is_file():
        fail(f"Missing required skill file: {SKILL_FILE.relative_to(ROOT)}")
        return

    text = SKILL_FILE.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter delimited by ---")
        return

    parts = text.split("---", 2)
    if len(parts) < 3:
        fail("SKILL.md frontmatter is not closed with ---")
        return

    frontmatter = parts[1]
    fields = {}
    for line in frontmatter.splitlines():
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip('"').strip("'")

    for key in ("name", "description"):
        if not fields.get(key):
            fail(f"SKILL.md frontmatter is missing a non-empty {key!r} field")

    expected_name = SKILL_DIR.name
    if fields.get("name") != expected_name:
        fail(f"Frontmatter name must match directory name {expected_name!r}")

    description = fields.get("description", "")
    if len(description) > 1024:
        fail("Frontmatter description exceeds 1024 characters")

    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", fields.get("name", "")):
        fail("Skill name must use lowercase letters, digits, and single hyphens")


def validate_required_files() -> None:
    for name in REQUIRED_REFERENCES:
        if not (SKILL_DIR / "references" / name).is_file():
            fail(f"Missing required reference: skills/project-lifecycle-manager/references/{name}")
    for name in REQUIRED_TEMPLATES:
        if not (SKILL_DIR / "templates" / name).is_file():
            fail(f"Missing required template: skills/project-lifecycle-manager/templates/{name}")


def validate_markdown_links() -> None:
    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules"} for part in markdown.parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            resolved = (markdown.parent / path_part).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not resolved.exists():
                fail(f"{markdown.relative_to(ROOT)}: broken local link: {target}")


def main() -> int:
    validate_frontmatter()
    validate_required_files()
    validate_markdown_links()

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print("Skill validation passed.")
    print(f"Validated frontmatter, required files, and local Markdown links under {ROOT}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
