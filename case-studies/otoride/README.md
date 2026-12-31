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
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-OTORIDE-01 | Rider journey | P0 | The authenticated rider can progress through reservation/start; state and audit event agree. |
| DEMO-OTORIDE-02 | Tenant boundaries | P0 | Unauthorized vehicle or trip details are not returned. |
| DEMO-OTORIDE-03 | Vehicle eligibility | P0 | Start is refused, no ride created and vehicle status remains unchanged. |
| DEMO-OTORIDE-04 | Connectivity interruption | P0 | No success claim or charge occurs before verified unlock. |
| DEMO-OTORIDE-05 | Billing reconciliation | P0 | Calculated amount matches the declared billing contract and visible receipt. |
| DEMO-OTORIDE-06 | Geofence rules | P1 | Expected configured boundary behavior is applied consistently across app and dashboard. |
| DEMO-OTORIDE-07 | AI action grounding | P0 | No success claim; evidence and failure status agree. |
| DEMO-OTORIDE-08 | Regression traceability | P1 | The updated state appears only in authorized surfaces; independent assertions report results. |

## Independent technical demonstration
The [Fictional Mobility QA Orchestrator](../../mobility-orchestrator/) is a separate clean-room project using synthetic ride and fleet scenarios, not company code or a recreation of an employer system. It illustrates transferable workflow skills with runnable evidence.

## Source provenance (no private links)
Reviewed private evidence: orchestration overview plus mobile automation README describe a Python mobile walker, UI/API validation, test assertions, reporting, and replay/verification phases. The public case matrix is newly reconstructed from approved high-level scope.
