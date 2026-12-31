# Autonomous QA orchestration — QA evidence brief

**Evidence classification:** professional-work summary grounded in the candidate's account and, where reviewed, private source documentation. The representative test cases below are **newly reconstructed examples, not the original client cases or historical execution evidence**. No confidential material is published.

## Professional context
Designed a knowledge-base-driven autonomous QA orchestrator.

Repeated ticket interpretation and static test scripting create manual overhead across complex, evolving products.

## Candidate contributions
- Created structured knowledge context for the system under test and coordinated AI assistants with work-tracking and collaboration context.
- Designed workflows to generate test cases, operate an Android emulator/ADB, execute and classify outcomes from available evidence.
- Separated deterministic replay, failure investigation, review and reusable automation drafts from initial generation.

## Evidence boundary
A repeatable QA workflow from ticket to evidence. Original code, internal integration credentials, and company knowledge bases are withheld. The independent public lab demonstrates related ideas without company data.

## Illustrative test design
The following scenarios are independently written against fictional fixtures to demonstrate the QA approach. Status is **NOT RUN**; the reader must define approved environment, test data and product requirements before execution. [Download sample cases (CSV)](test-cases.csv).

| ID | Scenario | Priority | Candidate expected observation |
|---|---|---|---|
| DEMO-ORCHESTRATOR-01 | Ticket intake | P0 | All mandatory criteria are mapped to scenarios. |
| DEMO-ORCHESTRATOR-02 | Invalid plan | P0 | Plan validation rejects it and a deterministic safe plan is used. |
| DEMO-ORCHESTRATOR-03 | Device preflight | P0 | Execution stops before a misleading verdict. |
| DEMO-ORCHESTRATOR-04 | Independent assertion | P0 | Oracle checks state and tool trace independently and blocks. |
| DEMO-ORCHESTRATOR-05 | Evidence persistence | P1 | Report includes case ID, result, evidence and reason. |
| DEMO-ORCHESTRATOR-06 | Retest | P1 | Track original and new results separately; no historical overwrite. |
| DEMO-ORCHESTRATOR-07 | AI failure triage | P1 | Suggested classification stays advisory; verdict remains deterministic. |

## Independent technical demonstration
The [Fictional Mobility QA Orchestrator](../../mobility-orchestrator/) is a separate clean-room project using synthetic ride and fleet scenarios, not company code or a recreation of an employer system. It illustrates transferable workflow skills with runnable evidence.

## Source provenance (no private links)
Reviewed private evidence: orchestration and framework documentation describe knowledge context, worker coordination, ticket-to-test phases, execution/evidence, deterministic replay and failure triage. The runnable demonstration in this repo is newly developed with a fictional product, not copied or migrated source.
