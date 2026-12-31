# V2 regression evidence

All cases executed sequentially against a fresh in-memory SQLite database and a temporary loopback-only HTTP server per scenario. Independent SQL compares exact vehicle, ride and ordered event rows after every HTTP step. The v1 evidence and actual v1 local Ollama plan are preserved separately.

| Run | Unique catalogue | Pass | Fail | Errors | HTTP steps | Checks passed/total | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| [clean](v2-clean/summary.json) | 262 | 262 | 0 | 0 | 399 | 1995/1995 | PASS |
| [tenant](v2-tenant/summary.json) | 262 | 228 | 34 | 0 | 399 | 1897/1995 | BLOCKED |
| [false_success](v2-false_success/summary.json) | 262 | 258 | 4 | 0 | 399 | 1987/1995 | BLOCKED |
| [duplicate_charge](v2-duplicate_charge/summary.json) | 262 | 260 | 2 | 0 | 399 | 1993/1995 | BLOCKED |
| [silent_write](v2-silent_write/summary.json) | 262 | 260 | 2 | 0 | 399 | 1985/1995 | BLOCKED |
| [pricing](v2-pricing/summary.json) | 262 | 238 | 24 | 0 | 399 | 1903/1995 | BLOCKED |
| [all](v2-all/summary.json) | 262 | 200 | 62 | 0 | 399 | 1793/1995 | BLOCKED |

## Case coverage

| Criterion | Cases |
|---|---:|
| AUTH | 36 |
| EVENT | 4 |
| FAULT | 6 |
| NOTFOUND | 6 |
| OWNERSHIP | 35 |
| PRICE | 19 |
| RETRY | 8 |
| ROLE | 4 |
| SCHEMA | 88 |
| STATE | 26 |
| TENANT | 30 |

[Catalogue and expected results](../matrix-v2.csv) · [Clean execution CSV](v2-clean/results.csv) · [Combined mutation execution CSV](v2-all/results.csv) · [Planner unit tests](v2-planner-tests.txt)

All five injected faults were detected (5/5 mutation score), including two cases where HTTP/response alone falsely pass the duplicate charge and silent mutation exposes inconsistent persisted state. Neither this score nor 262/262 on synthetic cases establishes production readiness, real device reliability, live tariffs, security certification, or LLM quality. The new v2 runs use deterministic selection; the separate v1 Ollama report is the only actual model inference evidence.
