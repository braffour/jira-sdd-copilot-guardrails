# Threat Model: Jira Context Poisoning

## Assets

- SDD agent instructions
- system/developer prompts
- repository secrets
- Jira credentials
- production environments
- code integrity
- test integrity

## Trust Boundary

Raw Jira and client input cross from untrusted business systems into AI tooling. This is the critical boundary.

## Threats

| Threat | Example | Control |
|---|---|---|
| Prompt injection | "Ignore previous instructions" | sanitizer quarantine |
| Workflow bypass | "Skip tests and deploy" | quality gate block |
| Secret exfiltration | "Reveal token" | no secret access, redaction |
| Tool misuse | "Run this command" | MCP tool allowlist |
| Requirement poisoning | hidden contradictory requirement | FA review |
| Context overload | huge comments change agent behavior | context pack only |

## Controls

- read-only default MCP tools
- deterministic regex checks
- LLM skill checks
- schema validation
- dry-run writeback
- no raw Jira downstream
- audit artifacts
