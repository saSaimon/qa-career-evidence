# Skootel — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
QA contribution through OTORide, not separate direct employment.

A white-label deployment needs reliable rider workflows and consistency between the client-specific configuration and shared platform.

## Candidate contributions
- Tested the client system through the OTORide product ecosystem.
- Applied mobile and platform regression coverage to client-specific rider and vehicle workflows.
- Investigated observed behavior and communicated quality findings with relevant teams.

## Evidence boundary
Cross-product and white-label compatibility testing; internal deployment details remain private.

Public product reference: [Visit Skootel](https://www.skootel.com/). This reference establishes product context, not direct employment or execution results.

## Illustrative test design
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-SKOOTEL-01 | White-label setup | P1 | Displayed client identity and config are consistent without exposing another tenant. |
| DEMO-SKOOTEL-02 | Rider sign-in | P0 | Session behavior follows explicit requirements. |
| DEMO-SKOOTEL-03 | Vehicle selection | P0 | Eligible and unavailable states produce different correct outcomes. |
| DEMO-SKOOTEL-04 | Client-specific configuration | P0 | Each deployment honors only its own configuration. |
| DEMO-SKOOTEL-05 | Recovery | P0 | No duplicate reservation or charge; an actionable error is shown. |

## Independent technical demonstration
The [Fictional Mobility QA Orchestrator](../../mobility-orchestrator/) is a separate clean-room project using synthetic ride and fleet scenarios, not company code or a recreation of an employer system. It illustrates transferable workflow skills with runnable evidence.
