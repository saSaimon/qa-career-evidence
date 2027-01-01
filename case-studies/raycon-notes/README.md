# Raycon Notes — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
iOS and Android QA for an AI-enabled companion application and physical Notetaker.

Quality depends on audio capture, device-to-app transfer, cloud processing and accurate AI output across devices.

## Candidate contributions
- Validated real-device recording and transfer flows, reconnect/retry behavior, firmware upgrades, and cross-platform regression.
- Evaluated AI chat, recording summaries, notes, journals, takeaways, and data persistence.
- Designed structured test coverage, reproduced defects, investigated discrepancies and tracked retests.

## Evidence boundary
Evidence-led mobile, hardware and AI testing, release readiness and defect verification. No private recordings, builds or defect IDs are shared.

Public product reference: [View Notetaker product](https://rayconglobal.com/products/raycon-ai-notetaker). This reference establishes product context, not direct employment or execution results.

## Illustrative test design

25 independently reconstructed, distinct domain-focused risk designs for fictional fixtures. **All NOT RUN**, not original employer test cases or historical results. Confirm requirements and supported features before authorized execution; expected behavior is a proposed oracle, not a verified product specification. [Open complete CSV](test-cases.csv).

| Case ID | Scenario | Priority | Expected QA oracle | Status |
|---|---|---|---|---|
| DEMO-RAYCON-NOTES-001 | Audio continuity start to end | P0 | First/last markers and expected duration present without unexplained loss. | NOT RUN |
| DEMO-RAYCON-NOTES-002 | Recording interruption | P0 | Recording outcome and any interruption are clearly represented; no silent deletion. | NOT RUN |
| DEMO-RAYCON-NOTES-003 | Recording under screen lock | P1 | Behavior matches approved background-recording policy and duration. | NOT RUN |
| DEMO-RAYCON-NOTES-004 | Local recording save after restart | P0 | Same recording appears once and plays from beginning to end. | NOT RUN |
| DEMO-RAYCON-NOTES-005 | Notetaker Bluetooth transfer interruption | P0 | Retry resumes or restarts per contract without duplicate/false completion. | NOT RUN |
| DEMO-RAYCON-NOTES-006 | Wi-Fi transfer fallback | P1 | Clear current transfer state; content reconciles to source. | NOT RUN |
| DEMO-RAYCON-NOTES-007 | App kill during upload | P0 | Persisted recording is recoverable or explicitly marked failed; no falsely saved note. | NOT RUN |
| DEMO-RAYCON-NOTES-008 | Device disconnect during recording | P0 | Actual recording status reconciles after reconnect, avoiding silent success. | NOT RUN |
| DEMO-RAYCON-NOTES-009 | Firmware interrupted upgrade | P0 | Device remains recoverable; no unverified update success; version reflects actual result. | NOT RUN |
| DEMO-RAYCON-NOTES-010 | Firmware completed state | P1 | Displayed version agrees with device source, status refreshes. | NOT RUN |
| DEMO-RAYCON-NOTES-011 | Battery state freshness | P1 | Battery status updates according to supported refresh behavior. | NOT RUN |
| DEMO-RAYCON-NOTES-012 | Transcript fidelity | P0 | Material facts and speech align with ground truth; uncertain segments identifiable. | NOT RUN |
| DEMO-RAYCON-NOTES-013 | Summary grounding | P0 | No unsupported names, decisions or dates; key points match source. | NOT RUN |
| DEMO-RAYCON-NOTES-014 | Ask AI source isolation | P0 | Answer uses selected authorized source, does not blend other recording. | NOT RUN |
| DEMO-RAYCON-NOTES-015 | Ask AI unknown detail | P1 | Assistant states uncertainty/escalation rather than inventing. | NOT RUN |
| DEMO-RAYCON-NOTES-016 | Recency and selection | P0 | Only eligible timestamps/content contribute per approved policy. | NOT RUN |
| DEMO-RAYCON-NOTES-017 | Deleted note exclusion | P0 | Deleted item no longer appears after defined consistency interval. | NOT RUN |
| DEMO-RAYCON-NOTES-018 | Journal note association | P1 | Note association persists and updates as intended. | NOT RUN |
| DEMO-RAYCON-NOTES-019 | Mixed-content composer | P1 | All supported content persists and correctly maps to note. | NOT RUN |
| DEMO-RAYCON-NOTES-020 | Title validation boundary | P1 | Constraint enforced consistently; no unexplained truncation or loss. | NOT RUN |
| DEMO-RAYCON-NOTES-021 | Cross-account isolation | P0 | Only authenticated owner's material appears. | NOT RUN |
| DEMO-RAYCON-NOTES-022 | Cross-platform note synchronization | P1 | Both surfaces converge under documented conflict/time policy. | NOT RUN |
| DEMO-RAYCON-NOTES-023 | Offline-to-online note creation | P1 | Explicit pending state and exactly one saved note after sync. | NOT RUN |
| DEMO-RAYCON-NOTES-024 | To-do source grounding | P0 | Only supported commitments become suggested tasks; user can review. | NOT RUN |
| DEMO-RAYCON-NOTES-025 | Subscription gating | P1 | Access follows effective test entitlement; no false purchase or stale gate. | NOT RUN |

## Source provenance (no private links)
Professional context: hands-on Android/iOS regression, audio recording and transfer, firmware, AI responses and test reporting. Actual private defect records, recordings and workbooks are not published.
