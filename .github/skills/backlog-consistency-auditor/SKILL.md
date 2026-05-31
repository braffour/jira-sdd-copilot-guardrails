---
name: backlog-consistency-auditor
description: Audit multiple Jira issues for duplicate requirements, terminology drift, missing fields, unsafe content, and inconsistent readiness. Use on backlog slices or JQL results.
argument-hint: "[JQL or issue list]"
context: fork
---

# Backlog Consistency Auditor

References:
- [Audit rules](./references/audit-rules.md)
- [Audit report template](./assets/audit-report-template.md)

## Procedure

1. Group issues by feature area and actor.
2. Detect duplicates and overlaps.
3. Detect terminology drift.
4. Detect missing canonical sections.
5. Detect inconsistent status vs quality gate.
6. Detect unsafe content.
7. Recommend merge/split/clarify actions.

## Output

Return a prioritized cleanup report.
