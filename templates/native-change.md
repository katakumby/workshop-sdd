# Earlier cutoff for home delivery

<!-- Example delta for an existing capability. In a real change, start from
the current spec.md and use the exact same capability path in the change.
Copy each modified requirement in full, including unchanged scenarios.
Keep its heading and IDs stable. Omit unrelated requirements. Put the reason,
affected teams, backlog IDs and review state in the change proposal.
Ask a person to review the resulting behavior before updating the baseline.
This exercise does not authorize implementation, estimates or Jira writes. -->

## MODIFIED Requirements

### Requirement: Offer the earliest delivery day

- **BR-01** The library service owner sets the cutoff for next-working-day delivery at 16:00 on a working day. Requests received exactly at the cutoff miss it.
- **FR-01** The service SHALL offer the next working day before the cutoff. At or after the cutoff, or on a nonworking day, it SHALL treat the request as received at the start of the next working day and offer the working day after that. (BR-01)

#### Scenario: Before the cutoff

- **WHEN** the library receives an eligible request before the working-day cutoff
- **THEN** the earliest offer is the next working day
- **AC-01** Given an available book on Monday, when a reader requests delivery at 15:59, then the earliest offer is Tuesday. (FR-01)

#### Scenario: Request at 16:00

- **WHEN** the library receives an eligible request at 16:00 on a working day
- **THEN** the request misses the cutoff for next-working-day delivery
- **AC-02** Given an available book on Monday, when a reader requests delivery at 16:00, then the earliest offer is Wednesday. (FR-01)

#### Scenario: Request at 17:00

- **WHEN** the library receives an eligible request at 17:00 on a working day
- **THEN** the earliest offer is the second working day after receipt
- **AC-04** Given an available book on Monday, when a reader requests delivery at 17:00, then the earliest offer is Wednesday. (FR-01)
