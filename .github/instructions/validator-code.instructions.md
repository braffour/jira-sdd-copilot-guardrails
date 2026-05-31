---
name: Guardrail Validator Code Rules
description: Rules for Python and TypeScript guardrail validator code.
applyTo: "{scripts,src,tests}/**/*.{py,ts}"
---

# Validator Code Rules

- Keep validators deterministic where possible.
- Fail closed when content is ambiguous or unsafe.
- Default all Jira write operations to dry-run.
- Never log secrets.
- Never echo `JIRA_API_TOKEN`.
- Validate both schema completeness and context-poisoning risk.
- Keep public functions small, typed, and unit-testable.
- Prefer explicit allowlists over broad forwarding of Jira fields.
