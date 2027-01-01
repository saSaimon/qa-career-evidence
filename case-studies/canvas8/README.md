# Canvas8 — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
QA contribution while working with TulipTech.

A research and insights platform requires functional reliability and clear user journeys.

## Candidate contributions
- Tested the web platform as part of client QA work.
- Applied functional test coverage and documented issues.
- Supported quality verification and defect reporting in the team workflow.

## Evidence boundary
Client-facing web QA experience; detailed client test artifacts are not public.

Public product reference: [Visit Canvas8](https://www.canvas8.com/sg). This reference establishes product context, not direct employment or execution results.

## Illustrative test design

16 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-CANVAS8-001 | Public navigation routes | P1 | Correct destinations and navigation state; no broken primary journey. | NOT RUN |
| DEMO-CANVAS8-002 | Content detail consistency | P1 | Title, metadata and body correspond to selected item. | NOT RUN |
| DEMO-CANVAS8-003 | Content search relevance | P1 | Expected result and informative empty state; no irrelevant false claims. | NOT RUN |
| DEMO-CANVAS8-004 | Combined filter consistency | P1 | Results follow documented filter semantics and reset. | NOT RUN |
| DEMO-CANVAS8-005 | Pagination and result count | P1 | No duplicate/missing article and count remains accurate. | NOT RUN |
| DEMO-CANVAS8-006 | Search and back navigation | P1 | Documented search/filter/scroll state restored or reset consistently. | NOT RUN |
| DEMO-CANVAS8-007 | Restricted content access | P0 | Only entitled account can view restricted material; no copied client material. | NOT RUN |
| DEMO-CANVAS8-008 | Account session expiration | P0 | Reauthenticate without displaying protected content. | NOT RUN |
| DEMO-CANVAS8-009 | Responsive reading experience | P1 | Readable layout, links and core controls usable. | NOT RUN |
| DEMO-CANVAS8-010 | Keyboard navigation | P1 | Logical focus, usable controls, visible focus and no trap. | NOT RUN |
| DEMO-CANVAS8-011 | Media loading failure | P1 | Readable text remains; failure fallback is appropriate. | NOT RUN |
| DEMO-CANVAS8-012 | Slow content request race | P1 | B remains selected; no stale A replacing B. | NOT RUN |
| DEMO-CANVAS8-013 | Localization presentation | P1 | Correct localized metadata and navigation; no mismatched locale. | NOT RUN |
| DEMO-CANVAS8-014 | Broken link handling | P1 | Useful not-found state and route recovery. | NOT RUN |
| DEMO-CANVAS8-015 | Form validation | P1 | Accessible validation; no false confirmation. | NOT RUN |
| DEMO-CANVAS8-016 | Refresh on deep link | P1 | Same authorized content loads and route remains accurate. | NOT RUN |
