# [Capability in the user’s language]

[Name the objective BO-01, source decision, owner, review state and release boundary. Use one file per capability. Allocate fresh numbers when another capability already owns an ID.]

## User journeys

### P1 · [First independently demonstrable outcome]

[Describe who starts in which situation, what they do and how they know it worked. Explain why this comes first.]

**Independent test** — [Describe how someone could demonstrate the outcome with a controlled starting state.]

- **AC-01** Given [normal starting state], when [actor acts], then [observable result under BR-01 and FR-01].
- **AC-02** Given [boundary or exception], when [actor acts], then [observable fallback under BR-01 and FR-01].

[Repeat with a new priority and new AC IDs for other journeys when needed.]

## Business rules and requirements

- **BR-01** [State the rule, who decided it and what happens at the boundary. Connect it to BO-01.]
- **FR-01** [State the observable behavior, precondition and result required by BR-01.]
- **NFR-01** [Describe the quality or constraint, the condition under which it applies and how to verify it. Identify any missing threshold.]

## Edge cases and entities

[What if a request is repeated, unavailable or too late? Identify the state and transitions that change the answer. Preserve any unresolved policy as a question.]

## Success criteria

- **SC-01** [For BO-01, identify the measured group, metric, confirmed target or pending decision, observation window and evidence source.]

## Scope, assumptions and unresolved questions

[Name exclusions and the owner of each assumption. Identify which uncertainty prevents refinement and which the team can discuss later.]
