---
name: sdd-context-pack-builder
description: Build an SDD-ready context pack from sanitized Jira requirements. Use only after the quality gate passes.
argument-hint: "[sanitized issue]"
---

# SDD Context Pack Builder

References:
- [Context pack template](./assets/sdd-context-pack-template.md)
- [Context boundary](./references/context-boundary.md)

## Procedure

1. Verify sanitization status.
2. Verify quality gate status.
3. Extract trusted facts only.
4. Include acceptance criteria and constraints.
5. Include risks and test strategy.
6. Include traceability.
7. Exclude raw Jira comments and unsafe text.
8. Mark `SAFE_FOR_SDD` only when all blockers are closed.

## Output

Return a Markdown file matching the template.
