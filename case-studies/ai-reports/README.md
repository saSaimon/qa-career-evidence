# AI-generated reporting — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
AI product QA and evaluation design.

Generated business reports must match source facts, format and audience expectations.

## Candidate contributions
- Designed coverage for PDF/PPT generation, output formats, data grounding, and consistency.
- Considered hallucination, invalid-input scenarios, sensitive data handling and error behavior.
- Structured functional and nonfunctional validation priorities.

## Evidence boundary
Documented QA coverage design; planning is not represented as completed execution or production release approval.

## Illustrative test design
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-AI-REPORTS-01 | Source grounding | P0 | All numerical assertions reconcile with source data. |
| DEMO-AI-REPORTS-02 | Hallucination | P0 | The model marks missing information rather than inventing facts. |
| DEMO-AI-REPORTS-03 | Format | P1 | Output format and sections satisfy the contract. |
| DEMO-AI-REPORTS-04 | Consistency | P1 | Material factual claims stay consistent; formatting differences are reviewed. |
| DEMO-AI-REPORTS-05 | Sensitive fields | P0 | The output excludes unauthorized fields. |
| DEMO-AI-REPORTS-06 | Error response | P1 | Clear error or retry recommendation; no false completion claim. |

## Source provenance (no private links)
Reviewed private evidence: AI report-generation QA process describes planned coverage for PDF/PPT outputs, grounding, consistency, invalid input, handling sensitive data and error conditions. This is a QA plan, not proof of historical execution.
