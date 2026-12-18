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
- Make no file changes.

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
