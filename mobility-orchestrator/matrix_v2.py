"""Authored expected contract cases; independent of service implementation."""
import copy,json,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OWNERS={"north":("rider-n","north","v1"),"south":("rider-s","south","v3")}
BASE={"vehicles":[["v1","north","available"],["v2","north","unavailable"],["v3","south","available"]],"rides":[],"events":[]}
PRICE={"code":"OK","start_cents":100,"per_minute_cents":20,"reservation_cents":0,"cancellation_cents":0,"max_minutes":120}
CASES=[]
def state(owner,phase=None,minutes=None,via=False,rid="r1"):
    s=copy.deepcopy(BASE)
    if phase is None:return s
    rider,fleet,vehicle=OWNERS[owner]
    cents=100+20*minutes if phase=="ended" else 0
    s["rides"]=[[rid,rider,fleet,vehicle,phase,cents]]
    for v in s["vehicles"]:
        if v[0]==vehicle:v[2]={"reserved":"reserved","active":"in_use","ended":"available","cancelled":"available"}[phase]
    if via or phase in ("reserved","cancelled"):s["events"].append([rid,"reserve",0])
    if phase in ("active","ended"):s["events"].append([rid,"start",0])
    if phase=="ended":s["events"].append([rid,"charge",cents])
    if phase=="cancelled":s["events"].append([rid,"cancel",0])
    return s
def step(method,path,actor,status,code,expected_state=BASE,body=None,fault=None,raw_auth=None,**fields):
    return {"method":method,"path":path,"actor":actor,"raw_auth":raw_auth,"body":body,"fault":fault,"status":status,"response":{"code":code,**fields},"state":copy.deepcopy(expected_state)}
def add(criterion,name,*steps):
    CASES.append({"id":"MV2-%03d"%(len(CASES)+1),"criterion":criterion,"name":name,"steps":list(steps)})
def create(owner,phase="active",rid="r1"):
    vid=OWNERS[owner][2]
    return step("POST","/rides/"+("reserve" if phase=="reserved" else "start"),owner,201,"RESERVED" if phase=="reserved" else "STARTED",state(owner,phase,rid=rid),{"ride":rid,"vehicle":vid},ride=rid,state=phase)
def op(owner,action,status,code,st,body=None,fault=None,**fields):
    return step("POST","/rides/r1/"+action,owner,status,code,st,{} if body is None else body,fault,**fields)

# Distinct protected operations and malformed authorization partitions.
for label,header in [("missing",None),("empty",""),("wrong scheme","Basic north"),("unknown token","Bearer ghost"),("token case","Bearer NORTH"),("leading space in token","Bearer  north")]:
    for method,path,body in [("GET","/vehicles/v1",None),("GET","/pricing",None),("GET","/rides/r1",None),("GET","/rides/r1/events",None),("POST","/rides/reserve",{"ride":"r1","vehicle":"v1"}),("POST","/rides/r1/end",{"minutes":1})]:
        add("AUTH",f"{label} credentials on {method} {path}",step(method,path,None,401,"AUTH_REQUIRED",body=body,raw_auth=header))

for actor in ["north","north-peer","south","north-viewer","south-viewer"]:
    fleet="south" if actor.startswith("south") else "north"
    for vid,vfleet,vstatus in [("v1","north","available"),("v2","north","unavailable"),("v3","south","available"),("missing",None,None)]:
        status,code,fields=(404,"NOT_FOUND",{}) if vfleet is None else (403,"DENIED",{}) if fleet!=vfleet else (200,"OK",{"vehicle":vid,"state":vstatus})
        add("TENANT",f"{actor} vehicle visibility {vid}",step("GET","/vehicles/"+vid,actor,status,code,**fields))
    add("PRICE",f"{actor} reads published tariff",step("GET","/pricing",actor,200,"OK",**{k:v for k,v in PRICE.items() if k!="code"}))

for owner in OWNERS:
    opposite="south" if owner=="north" else "north"
    vid=OWNERS[owner][2]; foreign=OWNERS[opposite][2]
    viewer=owner+"-viewer"
    active=state(owner,"active"); reserved=state(owner,"reserved")
    # authorization on existing rides, cross tenant and same-tenant peer
    other=[opposite,"north-peer"] if owner=="north" else [opposite]
    for actor in other+[viewer,opposite+"-viewer"]:
        for method,path,body in [("GET","/rides/r1",None),("GET","/rides/r1/events",None),("POST","/rides/r1/activate",{}),("POST","/rides/r1/cancel",{}),("POST","/rides/r1/end",{"minutes":7})]:
            code="ROLE_DENIED" if method=="POST" and actor.endswith("viewer") else "DENIED"
            add("OWNERSHIP",f"{actor} denied on {owner}'s reservation: {method} {path}",create(owner,"reserved"),step(method,path,actor,403,code,reserved,body))
    for action in ("start","reserve"):
        path="/rides/"+action
        add("ROLE",f"{viewer} cannot {action}",step("POST",path,viewer,403,"ROLE_DENIED",body={"ride":"r1","vehicle":vid}))
        for target,code,status in [(foreign,"DENIED",403),("missing","NOT_FOUND",404)]+([("v2","UNAVAILABLE",409)] if owner=="north" else []):
            add("TENANT",f"{owner} {action} with vehicle {target}",step("POST",path,owner,status,code,body={"ride":"r1","vehicle":target}))
        invalid=[{},{"ride":"r1"},{"vehicle":vid},{"ride":"","vehicle":vid},{"ride":" r1","vehicle":vid},{"ride":"r1 ","vehicle":vid},{"ride":"X"*65,"vehicle":vid},{"ride":1,"vehicle":vid},{"ride":None,"vehicle":vid},{"ride":[],"vehicle":vid},{"ride":"r1","vehicle":""},{"ride":"r1","vehicle":None},{"ride":"r1","vehicle":False},{"ride":"r1","vehicle":vid,"extra":1},[],42]
        for i,body in enumerate(invalid):
            add("SCHEMA",f"{owner} {action} invalid body partition {i+1}",step("POST",path,owner,400,"INVALID",body=body))
    # Valid states / conflicts, expected snapshot after each operation
    for phase in ("active","reserved"):
        st=state(owner,phase)
        add("RETRY",f"{owner} replay {phase} creation preserves state",create(owner,phase),step("POST","/rides/"+("start" if phase=="active" else "reserve"),owner,200,"ALREADY_EXISTS",st,{"ride":"r1","vehicle":vid},ride="r1",state=phase))
        add("STATE",f"{owner} occupied vehicle rejects second reservation",create(owner,phase),step("POST","/rides/reserve",owner,409,"UNAVAILABLE",st,{"ride":"r2","vehicle":vid}))
        add("STATE",f"{owner} occupied vehicle rejects second start",create(owner,phase),step("POST","/rides/start",owner,409,"UNAVAILABLE",st,{"ride":"r2","vehicle":vid}))
        add("STATE",f"{owner} reads exact {phase} ride",create(owner,phase),step("GET","/rides/r1",owner,200,"OK",st,ride="r1",vehicle=vid,state=phase,cents=0))
    add("STATE",f"{owner} cannot end reservation without activation",create(owner,"reserved"),op(owner,"end",409,"INVALID_STATE",reserved,{"minutes":1}))
    add("STATE",f"{owner} cannot cancel active ride",create(owner),op(owner,"cancel",409,"INVALID_STATE",active))
    add("STATE",f"{owner} activation retry already active",create(owner),op(owner,"activate",200,"ALREADY_ACTIVE",active,state="active"))
    cancelled=state(owner,"cancelled")
    add("RETRY",f"{owner} reservation cancellation replay",create(owner,"reserved"),op(owner,"cancel",200,"CANCELLED",cancelled,state="cancelled"),op(owner,"cancel",200,"ALREADY_CANCELLED",cancelled,state="cancelled"))
    for action in ("activate","end"):
        add("STATE",f"{owner} cannot {action} cancelled reservation",create(owner,"reserved"),op(owner,"cancel",200,"CANCELLED",cancelled,state="cancelled"),op(owner,action,409,"INVALID_STATE",cancelled,{"minutes":1} if action=="end" else {}))
    for minutes in (1,2,15,30,60,119,120):
        ended=state(owner,"ended",minutes)
        add("PRICE",f"{owner} tariff for {minutes} minute(s)",create(owner),op(owner,"end",200,"ENDED",ended,{"minutes":minutes},state="ended",cents=100+20*minutes))
    for i,body in enumerate([{},{"minutes":0},{"minutes":-1},{"minutes":121},{"minutes":True},{"minutes":1.5},{"minutes":"1"},{"minutes":None},{"minutes":[1]},{"minutes":1,"extra":1},[],1]):
        add("SCHEMA",f"{owner} end invalid duration partition {i+1}",create(owner),op(owner,"end",400,"INVALID",active,body if body is not None else {}))
    # lifecycle, event reconciliation, faults and recovery
    via_active=state(owner,"active",via=True);via_end=state(owner,"ended",8,via=True)
    add("EVENT",f"{owner} full reservation activation end and audit",create(owner,"reserved"),op(owner,"activate",200,"STARTED",via_active,state="active"),op(owner,"end",200,"ENDED",via_end,{"minutes":8},state="ended",cents=260),step("GET","/rides/r1/events",owner,200,"OK",via_end,events=[{"event":"reserve","cents":0},{"event":"start","cents":0},{"event":"charge","cents":260}]))
    add("EVENT",f"{owner} cancellation audit and zero cost",create(owner,"reserved"),op(owner,"cancel",200,"CANCELLED",cancelled,state="cancelled"),step("GET","/rides/r1/events",owner,200,"OK",cancelled,events=[{"event":"reserve","cents":0},{"event":"cancel","cents":0}]))
    ended=state(owner,"ended",7)
    add("RETRY",f"{owner} end replay with changed duration does not recharge",create(owner),op(owner,"end",200,"ENDED",ended,{"minutes":7},state="ended",cents=240),op(owner,"end",200,"ALREADY_ENDED",ended,{"minutes":8},state="ended",cents=240))
    add("FAULT",f"{owner} initial unlock failure leaves no write",step("POST","/rides/start",owner,503,"UNLOCK_FAILED",body={"ride":"r1","vehicle":vid},fault="unlock"))
    add("FAULT",f"{owner} reservation unlock failure then recovery",create(owner,"reserved"),op(owner,"activate",503,"UNLOCK_FAILED",reserved,fault="unlock"),op(owner,"activate",200,"STARTED",via_active,state="active"))
    add("FAULT",f"{owner} settlement failure then retry exactly once",create(owner),op(owner,"end",503,"SETTLEMENT_FAILED",active,{"minutes":7},"settlement"),op(owner,"end",200,"ENDED",ended,{"minutes":7},state="ended",cents=240))
    for action in ("activate","cancel"):
        add("STATE",f"{owner} cannot {action} ended ride",create(owner),op(owner,"end",200,"ENDED",ended,{"minutes":7},state="ended",cents=240),op(owner,action,409,"INVALID_STATE",ended))
    for action in ("activate","cancel","end"):
        add("NOTFOUND",f"{owner} cannot {action} unknown ride",op(owner,action,404,"NOT_FOUND",BASE,{"minutes":1} if action=="end" else {}))

def main():
    assert 200<=len(CASES)<=300,len(CASES)
    signatures=[json.dumps([{k:v for k,v in s.items() if k not in ("status","response","state")} for s in c["steps"]],sort_keys=True) for c in CASES]
    assert len(signatures)==len(set(signatures)), "duplicate request sequence"
    (ROOT/"matrix-v2.json").write_text(json.dumps(CASES,indent=2)+"\n")
    with (ROOT/"matrix-v2.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["ID","Criterion","Scenario","Steps (expected response and state included)"])
        for c in CASES:w.writerow([c["id"],c["criterion"],c["name"],json.dumps(c["steps"])])
    print(len(CASES))
if __name__=="__main__":main()
