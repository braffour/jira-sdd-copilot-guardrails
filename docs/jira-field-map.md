# Jira Field Map

Map these logical fields to your Jira fields or custom field IDs.

| Logical field | Jira field |
|---|---|
| Summary | summary |
| Description | description |
| Business Objective | customfield_xxxxx |
| Primary Actor | customfield_xxxxx |
| Functional Requirements | customfield_xxxxx |
| Acceptance Criteria | customfield_xxxxx |
| Non-Functional Requirements | customfield_xxxxx |
| Out of Scope | customfield_xxxxx |
| Dependencies | issuelinks or customfield_xxxxx |
| Open Questions | customfield_xxxxx |
| Source Confidence | customfield_xxxxx |
| DoR Score | customfield_xxxxx |
| Sanitization Status | customfield_xxxxx |
| SDD Safe Context | customfield_xxxxx |

Update `JIRA_FIELDS` in `.env` with the custom fields you want the MCP server to fetch.
