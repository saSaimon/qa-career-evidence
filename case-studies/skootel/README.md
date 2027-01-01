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

20 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-SKOOTEL-001 | Client theme and tenant route | P0 | Only selected client branding and links appear. | NOT RUN |
| DEMO-SKOOTEL-002 | Cross-client sign-in isolation | P0 | Authentication and access honor tenancy; no foreign resources. | NOT RUN |
| DEMO-SKOOTEL-003 | Wrong-client deep link | P0 | No foreign trip data or unauthorized access. | NOT RUN |
| DEMO-SKOOTEL-004 | Brand-specific support contact | P1 | Configured client's support details are shown, not shared defaults. | NOT RUN |
| DEMO-SKOOTEL-005 | Localized currency and units | P1 | Displayed values and units consistently match approved client config. | NOT RUN |
| DEMO-SKOOTEL-006 | Client-specific fare preview | P1 | Preview follows client tariff, not another tenant's rates. | NOT RUN |
| DEMO-SKOOTEL-007 | Reservation policy override | P0 | Each app enforces its own documented rule. | NOT RUN |
| DEMO-SKOOTEL-008 | Vehicle visibility | P0 | Only authorized client's vehicles appear. | NOT RUN |
| DEMO-SKOOTEL-009 | Reservation concurrency | P0 | One reservation only; loser receives clear conflict. | NOT RUN |
| DEMO-SKOOTEL-010 | End-trip parking policy | P0 | Only allowed placement permits normal closure; policy-specific messages. | NOT RUN |
| DEMO-SKOOTEL-011 | Payment merchant routing | P0 | No accidental cross-client merchant or duplicate settlement. | NOT RUN |
| DEMO-SKOOTEL-012 | Retry after interrupted end ride | P0 | Original trip reconciled; no duplicated financial effect. | NOT RUN |
| DEMO-SKOOTEL-013 | Client-specific privacy/terms links | P1 | Correct configured locale and brand documentation. | NOT RUN |
| DEMO-SKOOTEL-014 | Shared upgrade client regression | P1 | Client configuration and route behavior are preserved. | NOT RUN |
| DEMO-SKOOTEL-015 | Operator scope | P0 | Forbidden operation leaves vehicle unchanged. | NOT RUN |
| DEMO-SKOOTEL-016 | Client fleet export scope | P1 | Rows contain only authorized client data, accurate filter and totals. | NOT RUN |
| DEMO-SKOOTEL-017 | App update persistence | P1 | Supported session and client settings survive or reauthenticate safely. | NOT RUN |
| DEMO-SKOOTEL-018 | Client home map offline recovery | P1 | Loading/error state is explicit; stale data not sold as live. | NOT RUN |
| DEMO-SKOOTEL-019 | Brand asset fallback | P1 | Core controls remain usable; no other tenant branding appears. | NOT RUN |
| DEMO-SKOOTEL-020 | Vehicle state reconciliation | P0 | Rider/operations view share same final status and trip references. | NOT RUN |

## Independent technical demonstration
The [Fictional Mobility QA Orchestrator](../../mobility-orchestrator/) is a separate clean-room project using synthetic ride and fleet scenarios, not company code or a recreation of an employer system. It illustrates transferable workflow skills with runnable evidence.
