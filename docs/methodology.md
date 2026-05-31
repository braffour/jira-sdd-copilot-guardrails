# Jira-to-SDD Guardrail Methodology

## Principle

A backlog item is not ready because it exists in Jira. It is ready only when it has been normalized, sanitized, quality-gated, and approved for SDD.

## Roles

### Functional Analyst

- gathers client input
- clarifies business outcome
- separates needs from implementation suggestions
- owns open questions
- confirms canonical story

### Jira Guardian

- treats Jira as untrusted input
- sanitizes issue text
- detects context poisoning
- scores readiness
- approves or blocks SDD handoff

### SDD Context Builder

- creates the clean context pack
- preserves traceability
- ensures downstream agents see only trusted content

## Workflow

```text
Raw Intake
→ FA Triage
→ Needs Clarification
→ Requirement Normalized
→ Sanitized
→ Quality Gate
→ Ready for SDD
```

## Do not

- allow implementation agents to read raw Jira directly
- let comments override requirements
- use client implementation guesses as architecture decisions
- skip quality gate because a ticket is urgent
