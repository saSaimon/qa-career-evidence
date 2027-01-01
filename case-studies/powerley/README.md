# Powerley — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
Mobile and connected-device QA.

Energy insights depend on reliable device data and a consistent experience between physical hardware and mobile software.

## Candidate contributions
- Tested the AI-enabled energy app.
- Performed hands-on testing of the connected PowerBridge hardware.
- Validated software and hardware integration behavior and investigated observed failures.

## Evidence boundary
Physical-device validation and AI-enabled consumer product QA. Private engineering artifacts are not shared.

Public product reference: [Visit Powerley](https://powerley.com/). This reference establishes product context, not direct employment or execution results.

## Illustrative test design

20 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-POWERLEY-001 | PowerBridge onboarding identity | P0 | Actual assigned device matches displayed device, no cross-account association. | NOT RUN |
| DEMO-POWERLEY-002 | Unauthorized device visibility | P0 | No protected telemetry or control exposed. | NOT RUN |
| DEMO-POWERLEY-003 | Hardware communication loss | P0 | App marks telemetry stale/offline within documented window. | NOT RUN |
| DEMO-POWERLEY-004 | Recovery after connection loss | P1 | Latest valid data returns; stale indicator clears only on confirmed recovery. | NOT RUN |
| DEMO-POWERLEY-005 | Timestamp reconciliation | P0 | Displayed reading times and ordering match source after documented conversion. | NOT RUN |
| DEMO-POWERLEY-006 | Out-of-order energy readings | P0 | Newest valid state remains authoritative; no stale overwrite. | NOT RUN |
| DEMO-POWERLEY-007 | Duplicate reading delivery | P0 | Aggregates and history do not double count. | NOT RUN |
| DEMO-POWERLEY-008 | Meter units and arithmetic | P0 | Units, scaling and aggregation agree with documented contract. | NOT RUN |
| DEMO-POWERLEY-009 | Zero/no-consumption fixture | P1 | UI differentiates measured zero from missing data. | NOT RUN |
| DEMO-POWERLEY-010 | Reading gap in time series | P1 | Gap or uncertainty shown; no invented measured values. | NOT RUN |
| DEMO-POWERLEY-011 | Daily boundary | P1 | Daily aggregates follow approved timezone and interval policy. | NOT RUN |
| DEMO-POWERLEY-012 | Historical range changes | P1 | Charts and totals reflect selected range; stale request cannot overwrite new range. | NOT RUN |
| DEMO-POWERLEY-013 | AI insight grounding | P0 | Claimed trend/amount matches source; unsupported observations omitted. | NOT RUN |
| DEMO-POWERLEY-014 | Missing telemetry insight | P0 | Explicit data limitation; no fabricated meter readings. | NOT RUN |
| DEMO-POWERLEY-015 | AI unsupported certainty | P0 | Assistant communicates uncertainty; does not assert unsupported conclusions. | NOT RUN |
| DEMO-POWERLEY-016 | Alert threshold boundary | P1 | Alert behavior follows configured threshold and no duplicates. | NOT RUN |
| DEMO-POWERLEY-017 | App refresh after hardware update | P1 | Latest confirmed value shown; old values marked stale if relevant. | NOT RUN |
| DEMO-POWERLEY-018 | Cross-device account history | P1 | Both show consistent historical data after agreed sync. | NOT RUN |
| DEMO-POWERLEY-019 | Mobile offline history | P1 | Cached versus fresh measurements distinguished. | NOT RUN |
| DEMO-POWERLEY-020 | PowerBridge data integrity after restart | P0 | No invented energy readings, duplicate aggregation or misleading status. | NOT RUN |
