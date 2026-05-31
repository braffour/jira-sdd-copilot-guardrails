---
name: jira-quality-gate
description: Score a Jira issue for requirement completeness, safety, and SDD readiness.
argument-hint: "[JIRA-123 or normalized issue]"
agent: jira-guardian
tools: ["jira-sdd-guardrails/*"]
---

Run the quality gate for `${input:issueOrContent:JIRA-123}`.

Evaluate:

- business objective
- actor
- functional requirements
- non-functional requirements
- Given/When/Then acceptance criteria
- dependencies
- out-of-scope
- open questions
- context-poisoning risk
- SDD readiness

Return JSON plus a short Markdown explanation.
