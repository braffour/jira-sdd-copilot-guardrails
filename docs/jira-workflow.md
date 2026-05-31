# Jira Workflow Recommendation

## Statuses

```text
Raw Intake
FA Triage
Needs Clarification
Requirement Normalized
Quality Gate Failed
Ready for SDD
In Design
In Build
In Review
Done
```

## Transition Rules

### To Requirement Normalized

Require:

- actor
- business objective
- at least one functional requirement
- source trace

### To Ready for SDD

Require:

- sanitization status = Sanitized
- SDD Safe Context = Yes
- quality score >= 80
- no blocking open questions
- acceptance criteria are testable
- out-of-scope is explicit

### To In Build

Require:

- SDD context pack exists
- implementation plan references the context pack
- tests are planned from acceptance criteria
