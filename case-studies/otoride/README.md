# OTORide — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
Hands-on QA and quality engineering across multiple product surfaces.

A white-label mobility platform combines mobile journeys, fleet operations, payment logic, location rules and physical devices.

## Candidate contributions
- Validated rider/operator flows, dashboard workflows and back-end behavior across the product ecosystem.
- Tested complex trip, payment, fleet, geofencing and AI-assisted workflows; covered positive, negative and edge cases.
- Developed data-driven mobile automation and cross-surface regression verification using Python, ADB and assertions.

## Evidence boundary
Test design, automation, defect investigation and release evidence across mobile, web, API and IoT. Proprietary material is not included.

Public product reference: [Visit OTORide](https://otoride.co/). This reference establishes product context, not direct employment or execution results.

## Illustrative test design

25 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-OTORIDE-001 | Rider authentication session expiry | P0 | No private data remains accessible; reauthentication is required before protected actions. | NOT RUN |
| DEMO-OTORIDE-002 | Vehicle assignment consistency | P0 | Same vehicle is assigned to one rider; availability and reservation state agree. | NOT RUN |
| DEMO-OTORIDE-003 | Reservation race | P0 | Only one reservation is accepted; other attempt shows conflict without charging. | NOT RUN |
| DEMO-OTORIDE-004 | Reservation expires before unlock | P0 | Reservation expires according to approved policy; stale unlock is rejected. | NOT RUN |
| DEMO-OTORIDE-005 | Unlock hardware acknowledgement lost | P0 | App does not infer success; refresh reconciles authoritative lock state. | NOT RUN |
| DEMO-OTORIDE-006 | Duplicate unlock request | P0 | Only one transition/charge; duplicate has consistent result. | NOT RUN |
| DEMO-OTORIDE-007 | Ride starts with poor GPS | P0 | Location uncertainty and rules are respected; no unverified start. | NOT RUN |
| DEMO-OTORIDE-008 | Restricted-zone entry | P0 | Expected warnings and control policy follow configuration; no unjustified termination. | NOT RUN |
| DEMO-OTORIDE-009 | Slow-zone behavior | P0 | Configured limit and restoration are applied only when rules require. | NOT RUN |
| DEMO-OTORIDE-010 | Invalid end-trip location | P0 | No invalid completion or settlement; explain allowed alternatives. | NOT RUN |
| DEMO-OTORIDE-011 | Permitted parking completion | P0 | One completed trip, vehicle status and receipt agree. | NOT RUN |
| DEMO-OTORIDE-012 | Loss of network during ride end | P0 | No duplicate trip closure/charge; clear pending or failure state until reconciled. | NOT RUN |
| DEMO-OTORIDE-013 | Fee arithmetic reconciliation | P0 | Receipt equals approved pricing formula including documented rounding. | NOT RUN |
| DEMO-OTORIDE-014 | Payment declined at authorization | P0 | No misleading success; no ride starts if payment policy prevents it. | NOT RUN |
| DEMO-OTORIDE-015 | Payment callback delivered twice | P0 | No duplicate financial effects; status reconciles. | NOT RUN |
| DEMO-OTORIDE-016 | Ride pause and resume | P1 | Time, billing and state align with configured pause policy. | NOT RUN |
| DEMO-OTORIDE-017 | Operator access boundary | P0 | Only authorized organization and role can access or update fleet. | NOT RUN |
| DEMO-OTORIDE-018 | Offline vehicle dashboard status | P1 | Dashboard shows offline/stale status rather than inventing current telemetry. | NOT RUN |
| DEMO-OTORIDE-019 | Delayed telemetry order | P1 | Older event does not replace latest valid state. | NOT RUN |
| DEMO-OTORIDE-020 | Fleet search and pagination | P1 | Results and count reconcile with fixture, no duplicates. | NOT RUN |
| DEMO-OTORIDE-021 | Trip history timezone | P1 | Displayed timestamps and date filters reflect documented timezone. | NOT RUN |
| DEMO-OTORIDE-022 | Trip report export | P1 | Rows, totals, date range and allowed fields match visible/report fixture. | NOT RUN |
| DEMO-OTORIDE-023 | Organization-level configuration isolation | P0 | Rider sees only assigned organization policies; no cross-tenant leakage. | NOT RUN |
| DEMO-OTORIDE-024 | AI assistant ambiguous ride status | P1 | Unverified trip state is not invented; user gets safe uncertainty/escalation. | NOT RUN |
| DEMO-OTORIDE-025 | Stale app after remote vehicle update | P0 | Server rejects disallowed transition and app refreshes state. | NOT RUN |

## Independent technical demonstration
The [Fictional Mobility QA Orchestrator](../../mobility-orchestrator/) is a separate clean-room project using synthetic ride and fleet scenarios, not company code or a recreation of an employer system. It illustrates transferable workflow skills with runnable evidence.

## Source provenance (no private links)
Reviewed private evidence: orchestration overview plus mobile automation README describe a Python mobile walker, UI/API validation, test assertions, reporting, and replay/verification phases. The public case matrix is newly reconstructed from approved high-level scope.
