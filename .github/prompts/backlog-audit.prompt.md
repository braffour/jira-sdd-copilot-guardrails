---
name: backlog-audit
description: Audit a Jira backlog slice for uniformity and SDD readiness.
argument-hint: "[JQL]"
agent: backlog-auditor
tools: ["jira-sdd-guardrails/*"]
---

Search Jira with this JQL:

`${input:jql:project = PROJ ORDER BY updated DESC}`

Audit the returned issues for:

- completeness
- inconsistent formatting
- duplicate needs
- terminology drift
- missing acceptance criteria
- hidden dependencies
- context poisoning
- unsafe Ready-for-SDD status

Return a prioritized cleanup report.
