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
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-POWERLEY-01 | PowerBridge setup | P0 | The app accurately reflects connected hardware and setup state. |
| DEMO-POWERLEY-02 | Energy measurement | P0 | Displayed trend follows fixture readings and units. |
| DEMO-POWERLEY-03 | Offline/reconnect | P0 | App reports connectivity status and reconciles updates without duplication. |
| DEMO-POWERLEY-04 | Energy insight grounding | P1 | Insight does not contradict input facts; unknown data is not invented. |
| DEMO-POWERLEY-05 | Cross-device persistence | P1 | Expected device and reading state persists. |
