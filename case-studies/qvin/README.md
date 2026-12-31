# Qvin — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
Full-system functional and cross-platform QA.

Clinical software requires consistent data and workflow behavior across multiple application surfaces.

## Candidate contributions
- Tested Android and iOS apps, iPad experiences and dashboard functionality.
- Validated end-to-end workflows and platform consistency.
- Investigated system behavior and documented findings across different surfaces.

## Evidence boundary
Healthcare workflow quality and multi-device coverage; no clinical data, records or patient information is shown.

Public product reference: [Visit Qvin](https://qvin.com/). This reference establishes product context, not direct employment or execution results.

## Illustrative test design
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-QVIN-01 | Cross-platform workflow | P0 | Expected status and field values agree across supported surfaces. |
| DEMO-QVIN-02 | Role access | P0 | Protected clinical-style fixture details remain inaccessible. |
| DEMO-QVIN-03 | Data input | P0 | Validation and persisted records follow requirements. |
| DEMO-QVIN-04 | Workflow state | P0 | All authorized surfaces display the same state. |
| DEMO-QVIN-05 | Session lifecycle | P0 | Protected data is not displayed after authorization is lost. |
| DEMO-QVIN-06 | Accessibility and fit | P1 | Controls and text remain usable without unintended clipping. |
