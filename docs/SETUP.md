# Setup and Development Guide

- Last audited: 2026-12-18

## 1. Purpose

This guide covers working on the AI Project Lifecycle Manager repository. To install the skill into a host coding agent, use `docs/INSTALLATION.md`.

## 2. Prerequisites

- Git.
- Python 3 for the validator and sample tests.
- A supported AI coding agent only if you are performing manual behavioral evaluation.
- No third-party Python packages are declared or required by the inspected scripts/fixture.

The sample project's README states Python 3.10 or newer. The CI workflow currently selects Python `3.x`; no narrower CI minor version is pinned.

## 3. Get the repository

```bash
git clone https://github.com/flynhi/AI-Project-Lifecycle-Manager.git
cd AI-Project-Lifecycle-Manager
```

## 4. Validate the skill package

```bash
python scripts/validate_skill.py
```

This checks required frontmatter fields, name/directory matching, required reference/template files, and repository-local Markdown links. It is not a complete YAML or Markdown parser and does not replace the official Agent Skills validator.

## 5. Run sample project tests

```bash
cd examples/sample-project
python -m unittest discover -s tests -v
```

Expected test count: 3.

## 6. Install the skill for manual evaluation

Follow the host-specific instructions in `docs/INSTALLATION.md`. Keep `SKILL.md`, `references/`, and `templates/` together.

## 7. Environment variables and database

No environment variable file, runtime secret, application database, or migration command was found in the inspected repository tree. Do not create credentials or database configuration for the current scope.

## 8. Build and deployment

No application build command, package build configuration, container definition, or deployment workflow was found. The repository currently packages documentation/instructions and a validator; it is not a deployable web application.

## 9. Troubleshooting

- If the validator reports a missing file, verify the canonical skill directory structure.
- If a local Markdown link fails, check the relative path from the Markdown file containing the link.
- If a host does not discover the skill, re-check its current official installation path and reload/restart behavior.
- If tests fail, capture the exact Python version, command, traceback, and repository commit before changing code.
