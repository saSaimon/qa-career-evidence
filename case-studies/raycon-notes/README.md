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
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-RAYCON-NOTES-01 | Recording lifecycle | P0 | Recording length and saved audio are consistent with the action sequence. |
| DEMO-RAYCON-NOTES-02 | Bluetooth pairing | P0 | Device identity and connection status are accurate; reconnect does not duplicate recordings. |
| DEMO-RAYCON-NOTES-03 | Transfer recovery | P0 | The completed transfer matches source duration/content; no reconciliation loss. |
| DEMO-RAYCON-NOTES-04 | AI transcription | P1 | Transcript stays grounded in the sample; omissions or unsupported additions are recorded. |
| DEMO-RAYCON-NOTES-05 | Summary grounding | P1 | Response reflects the source; invented decisions are flagged. |
| DEMO-RAYCON-NOTES-06 | Note persistence | P0 | Content remains available and consistent across reopen. |
| DEMO-RAYCON-NOTES-07 | Cross-platform parity | P1 | Behavior follows the same stated requirements; platform-specific differences are documented. |
| DEMO-RAYCON-NOTES-08 | Firmware flow | P0 | Firmware result and device/app reported version reconcile; no unapproved upgrade. |

## Source provenance (no private links)
Professional context: hands-on Android/iOS regression, audio recording and transfer, firmware, AI responses and test reporting. Actual private defect records, recordings and workbooks are not published.
