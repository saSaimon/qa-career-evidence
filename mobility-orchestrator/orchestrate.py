"""Ticket → constrained planner → actual HTTP → independent state oracle → report."""
from pathlib import Path
from urllib.request import Request,urlopen
from datetime import datetime,timezone
import argparse,csv,http.client,json
from fleet_service import serve
ROOT=Path(__file__).resolve().parent
def catalogue():
    return json.loads((ROOT/"cases.json").read_text())
def required(ticket,cases):
    criteria=ticket["criteria"]
    if len(criteria)!=len(set(criteria)) or set(criteria)!={c["criterion"] for c in cases}:raise ValueError("Ticket must reference every mandatory criterion")
    return [c["id"] for c in cases if c["criterion"] in criteria]
def choose(ticket,cases,planner,model):
    ids=required(ticket,cases)
    if planner!="ollama":return ids,{"mode":"deterministic","status":"accepted"}
    try:
        prompt="Order these mandatory fictional scenario IDs for execution. Return JSON object with scenario_ids, all IDs exactly once. Ticket: "+json.dumps(ticket)+" IDs: "+json.dumps(ids)
        payload={"model":model,"prompt":prompt,"stream":False,"format":"json","options":{"temperature":0,"num_predict":250}}
        req=Request("http://127.0.0.1:11434/api/generate",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
        with urlopen(req,timeout=60) as r:ordered=json.loads(json.loads(r.read())["response"])["scenario_ids"]
        if not isinstance(ordered,list) or any(not isinstance(x,str) for x in ordered) or len(ordered)!=len(set(ordered)) or set(ordered)!=set(ids):raise ValueError("Incomplete or invalid plan")
        return ordered,{"mode":"ollama","model":model,"status":"accepted"}
    except Exception as ex:return ids,{"mode":"deterministic","status":"fallback","reason":type(ex).__name__}
def request(port,step):
    h={"Content-Type":"application/json"}
    if step.get("actor"):h["Authorization"]="Bearer demo-"+step["actor"]
    if step.get("fault"):h["X-Fictional-Fault"]=step["fault"]
    conn=http.client.HTTPConnection("127.0.0.1",port,timeout=5)
    try:
        conn.request(step["method"],step["path"],headers=h,body=json.dumps(step["body"]) if step["body"] is not None else None)
        r=conn.getresponse()
        return r.status,json.loads(r.read())
    finally:conn.close()
def execute(case,mutation):
    try:
        with serve(mutation) as (port,store):
            trace=[]
            for step in case["steps"]:
                status,body=request(port,step)
                check={"http":status==step["expected_http"],"code":body.get("code")==step["expected_code"],
                       "fields":all(body.get(k)==v for k,v in step["expected_fields"].items())}
                trace.append({"method":step["method"],"path":step["path"],"expected_http":step["expected_http"],"expected_code":step["expected_code"],"actual_http":status,"actual_body":body,"checks":check})
            current=store.snapshot();post=current==case["expected_state"]
            good=post and all(all(x["checks"].values()) for x in trace)
            return {"id":case["id"],"criterion":case["criterion"],"name":case["name"],"verdict":"PASS" if good else "FAIL",
                    "state_match":post,"expected_state":case["expected_state"],"actual_state":current,"trace":trace}
    except Exception as ex:return {"id":case["id"],"criterion":case["criterion"],"name":case["name"],"verdict":"ERROR","error":type(ex).__name__}
def run(ticket,planner="deterministic",model="qwen2.5:1.5b",mutation="none"):
    cases=catalogue();ids,meta=choose(ticket,cases,planner,model);by={c["id"]:c for c in cases}
    rows=[execute(by[id],mutation) for id in ids]
    passed=sum(r["verdict"]=="PASS" for r in rows);failed=sum(r["verdict"]=="FAIL" for r in rows);errors=len(rows)-passed-failed
    return {"synthetic":True,"ticket":ticket["id"],"timestamp":datetime.now(timezone.utc).isoformat(),"planner":meta,
            "mutation":mutation,"summary":{"scheduled":len(ids),"passed":passed,"failed":failed,"errors":errors,"gate":"PASS" if passed==len(ids) else "BLOCKED"},"rows":rows}
def main():
    p=argparse.ArgumentParser();p.add_argument("--ticket",type=Path,default=ROOT/"ticket.json");p.add_argument("--planner",choices=("deterministic","ollama"),default="deterministic");p.add_argument("--model",default="qwen2.5:1.5b")
    p.add_argument("--mutation",choices=("none","tenant","false_success","duplicate_charge","silent_write","all"),default="none")
    p.add_argument("--output",type=Path,required=True);a=p.parse_args();result=run(json.loads(a.ticket.read_text()),a.planner,a.model,a.mutation)
    a.output.mkdir(parents=True,exist_ok=False)
    (a.output/"report.json").write_text(json.dumps(result,indent=2)+"\n")
    with (a.output/"results.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(["ID","Criterion","Scenario","Verdict","State matched","Trace (JSON)"])
        for r in result["rows"]:w.writerow([r["id"],r["criterion"],r["name"],r["verdict"],r.get("state_match"),json.dumps(r.get("trace",[]))])
    print(json.dumps({"planner":result["planner"],"summary":result["summary"]},indent=2))
    return 0 if result["summary"]["gate"]=="PASS" else 1
if __name__=="__main__":raise SystemExit(main())
