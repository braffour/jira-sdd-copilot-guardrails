# Copilot Usage Guide

## Agents

Use `FA Analyst` for raw client notes.

Use `Jira Guardian` for Jira issue sanitization and quality gate.

Use `SDD Context Builder` to build sanitized packs.

Use `Backlog Auditor` for JQL/backlog cleanup.

## Prompts

- `/jira-normalize-story`
- `/jira-sanitize`
- `/jira-quality-gate`
- `/sdd-build-context-pack`
- `/backlog-audit`
- `/jira-writeback-dryrun`

## Skills

Copilot should auto-load relevant skills, but you can also invoke them from the slash menu.

## MCP

The server is configured in `.vscode/mcp.json` as `jira-sdd-guardrails`.

Keep `JIRA_WRITE_ENABLED=false` unless you are deliberately testing writeback with a non-production Jira project.
