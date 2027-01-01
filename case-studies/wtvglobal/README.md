# WTVGlobal — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
Web and system QA contribution through TulipTech.

Client experiences depend on reliable end-to-end application behavior.

## Candidate contributions
- Tested the system and its user-facing workflows.
- Applied functional and regression testing practices.
- Reported reproducible quality issues and supported verification.

## Evidence boundary
Web and platform QA across client-facing technology. Internal project records remain confidential.

Public product reference: [Visit WTVGlobal](https://wtvglobal.com/). This reference establishes product context, not direct employment or execution results.

## Illustrative test design

18 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-WTVGLOBAL-001 | Event access eligibility | P0 | Registered/authorized actor gains correct access; others cannot join protected event. | NOT RUN |
| DEMO-WTVGLOBAL-002 | Event deep-link isolation | P0 | Access boundary upheld; no participant data disclosed. | NOT RUN |
| DEMO-WTVGLOBAL-003 | Event schedule timezone | P1 | Time conversion matches independent calculation. | NOT RUN |
| DEMO-WTVGLOBAL-004 | Event list/detail consistency | P1 | Correct title/date/status and route displayed. | NOT RUN |
| DEMO-WTVGLOBAL-005 | Join before/after event window | P0 | Access and state follow confirmed event schedule policy. | NOT RUN |
| DEMO-WTVGLOBAL-006 | Host versus attendee permissions | P0 | Privileged operations blocked; event remains unchanged. | NOT RUN |
| DEMO-WTVGLOBAL-007 | Media playback basic | P1 | Playback starts and time progresses; no claim about production streaming capacity. | NOT RUN |
| DEMO-WTVGLOBAL-008 | Playback failure | P1 | Useful error/retry, no false playing indicator. | NOT RUN |
| DEMO-WTVGLOBAL-009 | Connection lost while playing | P1 | Documented buffering/recovery; no false live status. | NOT RUN |
| DEMO-WTVGLOBAL-010 | Audio/video controls | P1 | UI corresponds to actual supported media state. | NOT RUN |
| DEMO-WTVGLOBAL-011 | Rejoin event after refresh | P1 | Access state and documented rejoin behavior correct. | NOT RUN |
| DEMO-WTVGLOBAL-012 | Concurrent event tabs | P1 | Active controls/media apply only to selected event; no state leakage. | NOT RUN |
| DEMO-WTVGLOBAL-013 | Responsive virtual event layout | P1 | Join/player/help controls remain accessible and legible. | NOT RUN |
| DEMO-WTVGLOBAL-014 | Participant data privacy | P0 | Only explicitly permitted fields appear. | NOT RUN |
| DEMO-WTVGLOBAL-015 | Registration validation | P1 | Correct validation and idempotency; no external email or real registration. | NOT RUN |
| DEMO-WTVGLOBAL-016 | Event status stale response | P1 | Selected event state stays correct; old response cannot overwrite. | NOT RUN |
| DEMO-WTVGLOBAL-017 | Accessibility | P1 | Core approved interactions are accessible. | NOT RUN |
| DEMO-WTVGLOBAL-018 | Post-event replay availability | P1 | Availability and access obey fixture policy. | NOT RUN |
