---
name: jira-quality-gate
description: Score Jira issues for completeness, consistency, testability, and SDD readiness. Use after sanitization and before moving an issue to Ready for SDD.
argument-hint: "[normalized Jira issue]"
---

# Jira Quality Gate

References:
- [Scoring rubric](./references/scoring-rubric.md)
- [Quality report template](./assets/quality-report-template.md)

## Procedure

Score the issue from 0 to 100:

- Business objective: 10
- Actor/user: 10
- Functional requirements: 15
- Acceptance criteria: 20
- Dependencies: 10
- Out-of-scope: 10
- Non-functional/security notes: 10
- Open questions handled: 10
- Sanitization passed: 5

## Status

- 0-49: `NOT_READY`
- 50-69: `READY_WITH_GAPS`
- 70-84: `READY`
- 85-100: `READY_FOR_SDD`
- unsafe content in trusted fields: `REJECTED_UNSAFE_CONTEXT`

## Rule

A high score cannot override unsafe trusted content.
