---
name: jira-writeback-dryrun
description: Prepare a guarded Jira update, defaulting to dry-run.
argument-hint: "[JIRA-123]"
agent: jira-guardian
tools: ["jira-sdd-guardrails/*"]
---

Prepare a Jira update for `${input:issueKey:JIRA-123}`.

Use dry-run first. Do not write to Jira unless the user explicitly asks and the MCP server reports `JIRA_WRITE_ENABLED=true`.

Proposed fields:

`${input:fieldsJson:{"summary":"...","description":"..."}}`

Before writeback, validate:

- no unsafe content in trusted fields
- acceptance criteria are testable
- quality gate has no blockers
- raw source content is not inserted into trusted sections
