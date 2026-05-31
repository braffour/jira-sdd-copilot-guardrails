---
name: jira-story-definition
description: Convert normalized requirements into a uniform Jira story structure with Definition of Ready and Definition of Done. Use when creating, cleaning, or reviewing backlog items.
argument-hint: "[normalized requirement]"
---

# Jira Story Definition

Use this skill to enforce uniform Jira issue definition.

Reference:
- [Story template](./assets/story-template.md)
- [DoR / DoD rubric](./references/dor-dod-rubric.md)

## Procedure

1. Write a concise summary.
2. Write a user story with actor, capability, and outcome.
3. Add business context.
4. List functional requirements as `FR-001`, `FR-002`, etc.
5. List non-functional requirements as `NFR-001`, `NFR-002`, etc.
6. Write acceptance criteria in Given/When/Then format.
7. Add dependencies, out-of-scope, open questions, and risks.
8. Evaluate Definition of Ready.
9. Do not mark ready if a blocking question remains.

## Output

Return the canonical Jira story format and a readiness decision.
