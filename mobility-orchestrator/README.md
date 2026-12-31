# Fictional Mobility QA Orchestrator

An independent, AI-assisted portfolio demonstration inspired by general ticket-to-test QA orchestration practices and mobility-domain experience. **This is not OTORide, Skootel or any employer's code, test suite, hardware or production integration.** All vehicles, rides, users, tariff and API operations are fictional, and the database is in memory.

## What is demonstrated

- Ticket acceptance criteria drive a scenario catalogue. All mandatory scenarios must be selected; optional Ollama planning only proposes an order.
- Actual localhost HTTP service and SQLite state, isolated fresh databases per scenario.
- Independent assertions on HTTP status, response code/fields, vehicle and ride state and charge-event history.
- Intentional mutations emulate cross-tenant exposure, false unlock claims, duplicate settlement and silent state changes.
- JSON and CSV reports expose evidence for each case; failures block the release gate.

```mermaid
flowchart LR
    T[Ticket and six acceptance criteria] --> P[Constrained planner]
    P --> R[HTTP scenario runner]
    R --> S[Fictional fleet service]
    S --> D[SQLite state and events]
    R --> O[Independent oracle]
    D --> O
    O --> G[Pass or Blocked gate]
```

## Verified local results

| Run | Passed / scheduled | Gate |
|---|---:|---|
| Framework unit tests | 6 / 6 | PASS |
| Deterministic clean service | 16 / 16 | PASS |
| All four intentional mutation types | 9 / 16 | BLOCKED |
| Local Ollama Qwen2.5 1.5B plan | 16 / 16 | PASS; plan accepted |

See [clean report](evidence/clean/report.json), [mutation report](evidence/mutations/report.json) and [local AI-plan report](evidence/ai-plan/report.json). The underlying verdicts are determined by the independent checks, not the LLM.

## Run

Python 3.14 or 3.15 recommended, standard library only.

```bash
cd mobility-orchestrator
python3.15 -m unittest discover -s tests -v
python3.15 orchestrate.py --output runs/clean-01
python3.15 orchestrate.py --mutation all --output runs/mutations-01
```

The intentionally defective run exits 1 when release is correctly blocked. Choose new result folders when repeating. For optional local inference, start Ollama, install the supported model if needed, then run:

```bash
python3.15 orchestrate.py --planner ollama --output runs/ai-01
```

No real devices or third-party target services are involved. In a genuine system, use an approved isolated QA tenant, verified authentication/authorization, actual device adapters, independent expectations, approved test data and human release review. This prototype is not an implementation of a client's business rules.

## Expanded v2: 262 unique contract scenarios

V2 is a separately authored **fictional** API contract, not a replacement for the original v1 evidence above. The synthetic service adds exact rider/tenant and viewer role boundaries, reservation/activation/cancellation, a zero-cost reservation/cancellation and integer tariff, idempotent replies, and persisted audit events. The planner validates exact mandatory ticket IDs, rejects missing/unknown/duplicate selections, and accepts only reordering. No real model is used for v2; the original actual Ollama-assisted plan is retained separately.

- [Ticket and requirements](ticket-v2.json) · [262-case catalogue and expected HTTP/SQL state](matrix-v2.csv)
- [Regression evidence and coverage breakdown](evidence/V2-RESULTS.md) · [Clean case-level actual/expected evidence](evidence/v2-clean/results.csv)
- [Combined mutation case-level evidence](evidence/v2-all/results.csv) · [Machine-readable mutation summaries](evidence/v2-regression-summary.json)
- [Planner integrity unit evidence](evidence/v2-planner-tests.txt)

**Verified:** 262/262 clean cases passed, 399 actual HTTP steps, 1,995/1,995 exact status/JSON/SQL checks; each of five intentional mutation types blocked release, with 62 unique cases failing in the combined mutant. Every case uses its own loopback-only service and fresh database; compare every response and exact persisted vehicle/ride/audit rows after every step. No product sign-off, real-time device control, actual payment, vulnerability certification or load/capacity claim. Requests, checks, and repeated mutant runs are not counted as distinct scenarios. No employer code or data.

```bash
python3.15 -B matrix_v2.py
python3.15 -B -m unittest discover -s tests -v
python3.15 -B orchestrate_v2.py --output runs/v2-clean
python3.15 -B orchestrate_v2.py --mutation all --output runs/v2-mutants
# An exit of 1 is expected for mutant runs, meaning the regression gate blocked release.
```

Other supported individual mutations are `tenant`, `false_success`, `duplicate_charge`, `silent_write`, and `pricing`. New output directories are required on every run, and only synthetic loopback HTTP is issued. Scripts use the Python standard library.
