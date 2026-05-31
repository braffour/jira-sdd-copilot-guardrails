# PROJ-123 Billing CSV Export

## Business Objective

Reduce manual billing reconciliation work.

## Actor

Billing Admin

## Functional Requirements

- FR-001: Billing admins can export invoice data for a selected month as CSV.
- FR-002: The export includes invoice ID, customer ID, invoice date, amount, currency, and status.

## Acceptance Criteria

- Given I am a billing admin, when I select a month and click Export, then a CSV is downloaded.
- Given there is no invoice data for the selected month, when I export, then an empty CSV with headers is downloaded.

## Out of Scope

- Changing invoice calculation logic.
- Payment processing changes.

## Open Questions

- Confirm whether cancelled invoices should be included.
