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

20 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-QVIN-001 | Authorized persona access | P0 | Each role sees only approved records/functions. | NOT RUN |
| DEMO-QVIN-002 | Cross-participant deep link | P0 | No sensitive record displayed; access denied. | NOT RUN |
| DEMO-QVIN-003 | Record creation persistence | P0 | Record saved once with correct field values. | NOT RUN |
| DEMO-QVIN-004 | App and dashboard synchronization | P0 | Both expose same permitted record state after documented sync. | NOT RUN |
| DEMO-QVIN-005 | iPad workflow layout | P1 | All required controls remain accessible; no lost fields. | NOT RUN |
| DEMO-QVIN-006 | Android/iOS parity | P1 | Mandatory workflow semantics match documented requirements. | NOT RUN |
| DEMO-QVIN-007 | Required field validation | P0 | No incomplete record persisted; clear validation. | NOT RUN |
| DEMO-QVIN-008 | Input boundary | P1 | Fields preserve valid values and reject invalid safely. | NOT RUN |
| DEMO-QVIN-009 | Duplicate submit protection | P0 | Exactly one record/state transition; clear pending status. | NOT RUN |
| DEMO-QVIN-010 | Workflow transition authorization | P0 | Only approved transitions succeed; state unchanged otherwise. | NOT RUN |
| DEMO-QVIN-011 | Network failure during submission | P0 | Actual save status reconciles; no silent duplicate/loss. | NOT RUN |
| DEMO-QVIN-012 | Offline form recovery | P1 | Draft remains distinguishable from submitted record. | NOT RUN |
| DEMO-QVIN-013 | Session expiry with record open | P0 | Protected view/access removed or locked per approved security policy. | NOT RUN |
| DEMO-QVIN-014 | Account switch privacy | P0 | No previous participant's records or cache shown. | NOT RUN |
| DEMO-QVIN-015 | Dashboard filter accuracy | P1 | Displayed count and records match fixture. | NOT RUN |
| DEMO-QVIN-016 | Dashboard pagination | P1 | No missing/duplicate records, count consistent. | NOT RUN |
| DEMO-QVIN-017 | Concurrent record update | P1 | Documented conflict policy followed; no silent stale overwrite. | NOT RUN |
| DEMO-QVIN-018 | Time and identity trace | P0 | Recorded actor and timestamp match approved source. | NOT RUN |
| DEMO-QVIN-019 | Accessibility and error feedback | P1 | Errors are perceivable; workflow remains operable. | NOT RUN |
| DEMO-QVIN-020 | Export access and scope | P0 | Correct authorized records/fields only; unauthorized attempt denied. | NOT RUN |
