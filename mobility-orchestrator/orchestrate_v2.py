"""Deterministic ticket catalogue runner, exact HTTP and independent SQL oracle."""
import argparse,csv,hashlib,http.client,json
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from mobility_v2 import serve
ROOT=Path(__file__).resolve().parent
MUTATIONS=("tenant","false_success","duplicate_charge","silent_write","pricing")
def validate_plan(ticket,cases,proposed=None):
    ids=[c["id"] for c in cases]
    criteria=ticket["criteria"]
    if len(ids)!=len(set(ids)) or len(criteria)!=len(set(criteria)) or set(criteria)!={c["criterion"] for c in cases}:raise ValueError("Catalogue/ticket integrity")
    proposed=ids if proposed is None else proposed
    if not isinstance(proposed,list) or any(type(x) is not str for x in proposed) or len(proposed)!=len(set(proposed)) or set(proposed)!=set(ids):raise ValueError("Incomplete, duplicate or unapproved plan")
    return proposed

def request(port,s):
    h={"Content-Type":"application/json"}
    if s["actor"] is not None:h["Authorization"]="Bearer "+s["actor"]
    elif s["raw_auth"] is not None:h["Authorization"]=s["raw_auth"]
    if s["fault"]:h["X-Fictional-Fault"]=s["fault"]
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=3)
    try:
        c.request(s["method"],s["path"],body=json.dumps(s["body"]) if s["method"]=="POST" else None,headers=h)
        r=c.getresponse()
        return r.status,json.loads(r.read())
    finally:c.close()

def oracle(db):
    # Independent SQL state oracle: exact persisted row content and event order.
    return {"vehicles":[list(r) for r in db.execute("SELECT id,fleet,state FROM vehicles ORDER BY id")],
            "rides":[list(r) for r in db.execute("SELECT id,rider,fleet,vehicle,state,cents FROM rides ORDER BY id")],
            "events":[list(r) for r in db.execute("SELECT ride,event,cents FROM events ORDER BY rowid")]}
def execute(c,mutation):
    row={k:c[k] for k in ("id","criterion","name")};trace=[]
    try:
        with serve(mutation) as (port,db):
            for s in c["steps"]:
                status,body=request(port,s);actual=oracle(db)
                checks={"http":status==s["status"],"response":body==s["response"],"vehicles":actual["vehicles"]==s["state"]["vehicles"],"rides":actual["rides"]==s["state"]["rides"],"events":actual["events"]==s["state"]["events"]}
                trace.append({"request":{k:s[k] for k in ("method","path","actor","raw_auth","body","fault")},"expected":{"http":s["status"],"response":s["response"],"state":s["state"]},"actual":{"http":status,"response":body,"state":actual},"checks":checks})
        row["verdict"]="PASS" if all(all(x["checks"].values()) for x in trace) else "FAIL"
    except Exception as e:
        row.update(verdict="ERROR",error=type(e).__name__+": "+str(e))
    row["trace"]=trace
    return row

def run(cases,ticket,mutation):
    ids=validate_plan(ticket,cases);by={c["id"]:c for c in cases}
    rows=[execute(by[id],mutation) for id in ids];counts=Counter(r["verdict"] for r in rows)
    checks=[v for r in rows for t in r["trace"] for v in t["checks"].values()]
    categories={}
    for cat in sorted(set(c["criterion"] for c in cases)):
        cr=[r for r in rows if r["criterion"]==cat];categories[cat]={"scheduled":len(cr),"passed":sum(r["verdict"]=="PASS" for r in cr),"failed":sum(r["verdict"]=="FAIL" for r in cr),"errors":sum(r["verdict"]=="ERROR" for r in cr)}
    summary={"designed":len(cases),"scheduled":len(ids),"executed":len(rows),"passed":counts["PASS"],"failed":counts["FAIL"],"errors":counts["ERROR"],"http_completed":sum(len(r["trace"]) for r in rows),"checks_passed":sum(checks),"checks_total":len(checks),"gate":"PASS" if counts["PASS"]==len(ids) else "BLOCKED"}
    return {"synthetic":True,"version":2,"timestamp_utc":datetime.now(timezone.utc).isoformat(),"ticket":ticket["id"],"planner":"deterministic validated exact mandatory IDs","matrix_sha256":hashlib.sha256((ROOT/"matrix-v2.json").read_bytes()).hexdigest(),"mutation":mutation,"summary":summary,"categories":categories,"rows":rows}
def save(report,out):
    out.mkdir(parents=True,exist_ok=False);(out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    (out/"summary.json").write_text(json.dumps({k:v for k,v in report.items() if k!="rows"},indent=2)+"\n")
    with (out/"results.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["ID","Criterion","Scenario","Verdict","HTTP completed","Failed checks","Trace JSON"])
        for r in report["rows"]:w.writerow([r["id"],r["criterion"],r["name"],r["verdict"],len(r["trace"]),"; ".join(f"{i+1}:{k}" for i,t in enumerate(r["trace"]) for k,v in t["checks"].items() if not v),json.dumps(r["trace"],separators=(",",":"))])
def main():
    p=argparse.ArgumentParser();p.add_argument("--mutation",choices=("none",*MUTATIONS,"all"),default="none");p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    result=run(json.loads((ROOT/"matrix-v2.json").read_text()),json.loads((ROOT/"ticket-v2.json").read_text()),a.mutation)
    save(result,a.output);print(json.dumps(result["summary"],indent=2))
    return 0 if result["summary"]["gate"]=="PASS" else 1
if __name__=="__main__":raise SystemExit(main())
