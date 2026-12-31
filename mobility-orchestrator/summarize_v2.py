"""Verify actual evidence consistency and create concise reviewer-facing summary."""
from pathlib import Path
from collections import Counter
import hashlib,json,csv
ROOT=Path(__file__).resolve().parent
E=ROOT/"evidence"
cases=json.loads((ROOT/"matrix-v2.json").read_text()); ids=[c["id"] for c in cases]
digest=hashlib.sha256((ROOT/"matrix-v2.json").read_bytes()).hexdigest()
runs=[]
for name in ("clean","tenant","false_success","duplicate_charge","silent_write","pricing","all"):
    report=json.loads((E/f"v2-{name}"/"report.json").read_text())
    rows=report["rows"];summary=report["summary"]
    assert [r["id"] for r in rows]==ids and report["matrix_sha256"]==digest
    assert all(r["verdict"]==("PASS" if all(all(t["checks"].values()) for t in r["trace"]) else "FAIL") for r in rows)
    counts=Counter(r["verdict"] for r in rows)
    assert counts["PASS"]==summary["passed"] and counts["FAIL"]==summary["failed"] and not summary["errors"]
    assert summary["http_completed"]==sum(len(r["trace"]) for r in rows)
    checks=[x for r in rows for t in r["trace"] for x in t["checks"].values()]
    assert len(checks)==summary["checks_total"] and sum(checks)==summary["checks_passed"]
    assert summary["gate"]==("PASS" if name=="clean" else "BLOCKED")
    runs.append({"name":name,**summary,"failed_case_ids":[r["id"] for r in rows if r["verdict"]=="FAIL"]})
result={"case_count":len(cases),"matrix_sha256":digest,"local_only":True,"runs":runs,"scope":"Deterministic synthetic API contract, not an industry benchmark or actual hardware integration; repeated mutation executions do not add unique cases."}
(E/"v2-regression-summary.json").write_text(json.dumps(result,indent=2)+"\n")
lines=["# V2 regression evidence","","All cases executed sequentially against a fresh in-memory SQLite database and a temporary loopback-only HTTP server per scenario. Independent SQL compares exact vehicle, ride and ordered event rows after every HTTP step. The v1 evidence and actual v1 local Ollama plan are preserved separately.","","| Run | Unique catalogue | Pass | Fail | Errors | HTTP steps | Checks passed/total | Gate |","|---|---:|---:|---:|---:|---:|---:|---|"]
for r in runs:
    lines.append(f"| [{r['name']}](v2-{r['name']}/summary.json) | {r['scheduled']} | {r['passed']} | {r['failed']} | {r['errors']} | {r['http_completed']} | {r['checks_passed']}/{r['checks_total']} | {r['gate']} |")
lines.extend(["","## Case coverage","","| Criterion | Cases |","|---|---:|"])
for c,n in sorted(Counter(c["criterion"] for c in cases).items()):lines.append(f"| {c} | {n} |")
lines.extend(["","[Catalogue and expected results](../matrix-v2.csv) · [Clean execution CSV](v2-clean/results.csv) · [Combined mutation execution CSV](v2-all/results.csv) · [Planner unit tests](v2-planner-tests.txt)","","All five injected faults were detected (5/5 mutation score), including two cases where HTTP/response alone falsely pass the duplicate charge and silent mutation exposes inconsistent persisted state. Neither this score nor 262/262 on synthetic cases establishes production readiness, real device reliability, live tariffs, security certification, or LLM quality. The new v2 runs use deterministic selection; the separate v1 Ollama report is the only actual model inference evidence."])
(E/"V2-RESULTS.md").write_text("\n".join(lines)+"\n")
print("Verified",len(cases),"cases,",len(runs),"runs")
