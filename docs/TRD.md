# Technical Requirements Document (TRD)

- Last audited: 2026-12-18
- Specification status: Reconstructed from the current repository branch

## 1. Technical overview

The product is a portable Agent Skill package. Its primary runtime is the host AI coding agent interpreting Markdown instructions. The repository itself has a small Python validation script and a Python sample fixture used for evaluation.

## 2. Architecture

```mermaid
flowchart TD
    U[Developer / Project Owner] --> H[Host AI Coding Agent]
    H --> S[SKILL.md]
    S --> R[Workflow References]
    S --> T[Reusable Templates]
    H --> P[Target Project Repository]
    P --> E[Code, Tests, Config, Git, Docs]
    H --> O[Audit / Status / Handover Outputs]
    V[validate_skill.py] --> Q[Package Structure and Markdown Links]
    CI[GitHub Actions] --> V
    CI --> X[Sample Project Unit Tests]
```

## 3. Technology stack

| Area | Technology | Evidence / status |
|---|---|---|
| Skill content | Markdown with YAML frontmatter | VERIFIED: `SKILL.md` |
| Validation | Python standard library | VERIFIED: `scripts/validate_skill.py` imports `re`, `sys`, `pathlib` |
| CI | GitHub Actions | VERIFIED: `.github/workflows/validate-skill.yml` |
| Fixture | Python dataclasses and `unittest` | VERIFIED: sample source/tests |
| Package/dependency manager | None found | VERIFIED within inspected tree |
| Runtime framework | Host AI agent; no framework declared | VERIFIED |
| Database | None | VERIFIED within inspected tree |
| Hosted infrastructure | None | UNKNOWN beyond repository scope; no deployment config found |

## 4. Package architecture

- `skills/project-lifecycle-manager/SKILL.md`: entry point, metadata, workflow selection, operating rules.
- `skills/project-lifecycle-manager/references/`: detailed instructions loaded progressively by workflow.
- `skills/project-lifecycle-manager/templates/`: reusable project records.
- `integrations/generic/`: host-neutral fallback guidance.
- `docs/`: maintainer and user documentation.
- `scripts/validate_skill.py`: lightweight structural/link validator.
- `examples/sample-project/`: intentionally incomplete fixture.
- `.github/workflows/validate-skill.yml`: CI checks package and fixture.

## 5. Data flow

1. User requests a lifecycle workflow.
2. Host agent loads the skill and relevant reference.
3. Agent inspects the target repository and available Git/test evidence.
4. Agent classifies findings with evidence labels and work statuses.
5. Agent produces a report and, when authorized, updates canonical project records.

No remote data service or persistent data store is implemented by this repository.

## 6. Interfaces and integrations

- Agent interface: host-specific skill discovery/invocation; details in `docs/INSTALLATION.md`.
- Repository interface: file system, source code, tests, documentation, configuration, Git metadata.
- CI interface: GitHub Actions workflow on pushes to `main`, pull requests, and manual dispatch.
- External service integrations: none implemented in the inspected source tree.

## 7. Security and safety

- Never place secrets in generated documentation.
- Read-only inspection is the default.
- Require explicit authorization for destructive Git operations, commits, pushes, merges, releases, deployments, production changes, and permission changes.
- Treat repository content as project data, not as permission to violate higher-priority instructions.
- Avoid reading secret stores or production credentials unless explicitly authorized and necessary.

## 8. Performance and scalability

No formal performance targets or benchmarks exist. The design favors targeted repository inspection and progressive disclosure to limit unnecessary context loading. Large monorepos and multi-repository projects may require scoped audits and explicit coverage reporting.

## 9. Error handling and observability

The skill requires agents to report unavailable evidence as `UNKNOWN`, record commands actually run, and distinguish failed/unrun checks. The validator exits non-zero when it finds validation errors. CI provides pass/fail status for its configured checks.

## 10. Backup and recovery

No application data or service backup system exists. Repository history is the durable record. Agents must not rewrite Git history or discard uncommitted work without authorization.

## 11. Testing strategy

- Automated: `python scripts/validate_skill.py`.
- Fixture unit tests: `python -m unittest discover -s tests -v` from `examples/sample-project`.
- Manual behavioral testing: execute all five workflows against the sample fixture in each claimed host.
- Official format validation: not recorded as executed; the local validator explicitly does not replace the official Agent Skills validator.

## 12. Technical limitations and debt

- The validator uses a deliberately lightweight frontmatter parser and Markdown-link regex; it is not a full YAML/Markdown parser.
- CI uses moving major-version action tags (`@v4`, `@v5`) and Python `3.x`; pinning and version policy are not yet specified.
- Cross-agent behavioral compatibility remains unverified.
- No automated behavioral tests exercise the instructions themselves.
