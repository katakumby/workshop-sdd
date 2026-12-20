# Library delivery requests

<!-- Example only. Replace this content with the sponsor's evidence.
Keep one spec.md for the capability. Define BO-01 in the product brief.
Give every rule and example a unique ID across the initiative.
Keep the OpenSpec headings, SHALL or MUST, and the WHEN and THEN steps.
Use the AC line for the concrete example the Product Owner quotes in a story. -->

## Purpose

Readers who cannot visit the library need to know which delivery day they can request before they confirm a loan. This supports BO-01 in the product brief.

## User Scenarios & Testing

### User Story 1 — Choose a delivery day (Priority: P1)

A reader selects an available book, checks the earliest delivery day and decides whether to proceed.

**Why this priority** — A reader may decline the loan if the book arrives too late.

**Independent test** — Use one available book and a reader in the pilot area. Compare the offered dates for two requests a minute apart at the cutoff.

### Edge cases

Compare AC-01, AC-02 and AC-04 on a Monday with no public holidays that week. Check a repeat confirmation in AC-03.

## Clarifications

- **Source** — Fictional interview with the library service owner. The pilot covers available books and addresses in one delivery area. Returns are outside this release.
- **Decision** — The library uses the time it receives the request in Europe/Warsaw. Working days are Monday through Friday, excluding public holidays.
- **Open question** — The service owner must decide who may request an exception. Keep exceptions outside the pilot until that decision is made.

## Key entities

A request connects one reader to one available book. The delivery offer records the earliest working day available for that request.

## Success Criteria

- **SC-01** For the first 20 eligible pilot requests, compare the earliest offered day with the day the service owner computes from the receipt time and working calendar. The proposed target is 20 matches. The owner must confirm the target.

## Requirements

### Requirement: Offer the earliest delivery day

- **BR-01** The library service owner sets the cutoff for next-working-day delivery at 17:00 on a working day. Requests received exactly at the cutoff miss it.
- **FR-01** The service SHALL offer the next working day before the cutoff. At or after the cutoff, or on a nonworking day, it SHALL treat the request as received at the start of the next working day and offer the working day after that. (BR-01)

#### Scenario: Before the cutoff

- **WHEN** the library receives an eligible request before the working-day cutoff
- **THEN** the earliest offer is the next working day
- **AC-01** Given an available book on Monday, when a reader requests delivery at 15:59, then the earliest offer is Tuesday. (FR-01)

#### Scenario: Request at 16:00

- **WHEN** the library receives an eligible request at 16:00 on a working day
- **THEN** the request still qualifies for the next working day
- **AC-02** Given an available book on Monday, when a reader requests delivery at 16:00, then the earliest offer is Tuesday. (FR-01)

#### Scenario: Request at 17:00

- **WHEN** the library receives an eligible request at 17:00 on a working day
- **THEN** the earliest offer is the second working day after receipt
- **AC-04** Given an available book on Monday, when a reader requests delivery at 17:00, then the earliest offer is Wednesday. (FR-01)

### Requirement: Protect a reader from duplicate bookings

- **NFR-01** Repeating confirmation for the same request MUST leave the reader with exactly one booking.

#### Scenario: Repeated confirmation

- **WHEN** the reader submits the same confirmation twice
- **THEN** the library shows the existing booking once
- **AC-03** Given one confirmed delivery, when the reader confirms that request again, then the booking count remains one. (NFR-01)
