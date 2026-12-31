"""Clean-room fictional local mobility service v2. No real devices or payment."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
import json, sqlite3, threading

ACTORS = {
    "north": ("rider-n", "north", "rider"),
    "north-peer": ("rider-peer", "north", "rider"),
    "south": ("rider-s", "south", "rider"),
    "north-viewer": ("viewer-n", "north", "viewer"),
    "south-viewer": ("viewer-s", "south", "viewer"),
}

class Store:
    def __init__(self, mutation="none"):
        self.mutation=mutation; self.lock=threading.RLock()
        self.db=sqlite3.connect(":memory:",check_same_thread=False)
        self.db.executescript("""
        CREATE TABLE vehicles(id TEXT PRIMARY KEY, fleet TEXT, state TEXT);
        CREATE TABLE rides(id TEXT PRIMARY KEY, rider TEXT, fleet TEXT, vehicle TEXT, state TEXT, cents INTEGER);
        CREATE TABLE events(ride TEXT, event TEXT, cents INTEGER);
        INSERT INTO vehicles VALUES('v1','north','available'),('v2','north','unavailable'),('v3','south','available');
        """)
    def mutated(self,name): return self.mutation in (name,"all")
    def handle(self,method,path,actor,body,fault):
        if actor is None: return 401,{"code":"AUTH_REQUIRED"}
        rider,fleet,role=actor
        parts=path.strip("/").split("/")
        if method=="POST" and role!="rider": return 403,{"code":"ROLE_DENIED"}
        with self.lock,self.db:
            if method=="GET" and len(parts)==2 and parts[0]=="vehicles":
                v=self.db.execute("SELECT fleet,state FROM vehicles WHERE id=?",(parts[1],)).fetchone()
                if not v: return 404,{"code":"NOT_FOUND"}
                if v[0]!=fleet and not self.mutated("tenant"): return 403,{"code":"DENIED"}
                return 200,{"code":"OK","vehicle":parts[1],"state":v[1]}
            if method=="GET" and path=="/pricing":
                return 200,{"code":"OK","start_cents":100,"per_minute_cents":20,"reservation_cents":0,"cancellation_cents":0,"max_minutes":120}
            if method=="POST" and path in ("/rides/start","/rides/reserve"):
                if not isinstance(body,dict) or set(body)!={"ride","vehicle"} or any(type(body[k]) is not str or not body[k] or len(body[k])>64 or body[k].strip()!=body[k] for k in body): return 400,{"code":"INVALID"}
                rid,vid=body["ride"],body["vehicle"]
                v=self.db.execute("SELECT fleet,state FROM vehicles WHERE id=?",(vid,)).fetchone()
                if not v: return 404,{"code":"NOT_FOUND"}
                if v[0]!=fleet and not self.mutated("tenant"): return 403,{"code":"DENIED"}
                old=self.db.execute("SELECT rider,fleet,vehicle,state FROM rides WHERE id=?",(rid,)).fetchone()
                if old:
                    if old[:3]!=(rider,fleet,vid): return 409,{"code":"CONFLICT"}
                    return 200,{"code":"ALREADY_EXISTS","ride":rid,"state":old[3]}
                if v[1]!="available": return 409,{"code":"UNAVAILABLE"}
                reserve=path.endswith("reserve")
                if not reserve and fault=="unlock":
                    if self.mutated("false_success"): return 201,{"code":"STARTED","ride":rid,"state":"active"}
                    return 503,{"code":"UNLOCK_FAILED"}
                state="reserved" if reserve else "active"
                self.db.execute("INSERT INTO rides VALUES(?,?,?,?,?,0)",(rid,rider,fleet,vid,state))
                self.db.execute("UPDATE vehicles SET state=? WHERE id=?",("reserved" if reserve else "in_use",vid))
                self.db.execute("INSERT INTO events VALUES(?,?,0)",(rid,"reserve" if reserve else "start"))
                return 201,{"code":"RESERVED" if reserve else "STARTED","ride":rid,"state":state}
            if len(parts) in (2,3) and parts[0]=="rides":
                rid=parts[1]
                row=self.db.execute("SELECT rider,fleet,vehicle,state,cents FROM rides WHERE id=?",(rid,)).fetchone()
                if not row: return 404,{"code":"NOT_FOUND"}
                if (rider,fleet)!=row[:2] and not self.mutated("tenant"): return 403,{"code":"DENIED"}
                vid,state,cents=row[2:]
                if len(parts)==2 and method=="GET":
                    return 200,{"code":"OK","ride":rid,"vehicle":vid,"state":state,"cents":cents}
                if len(parts)==3 and parts[2]=="events" and method=="GET":
                    events=[{"event":e,"cents":c} for e,c in self.db.execute("SELECT event,cents FROM events WHERE ride=? ORDER BY rowid",(rid,))]
                    return 200,{"code":"OK","events":events}
                if len(parts)!=3 or method!="POST": return 404,{"code":"NOT_FOUND"}
                op=parts[2]
                if op in ("activate","cancel") and body!={}: return 400,{"code":"INVALID"}
                if op=="activate":
                    if state=="active": return 200,{"code":"ALREADY_ACTIVE","state":state}
                    if state!="reserved": return 409,{"code":"INVALID_STATE"}
                    if fault=="unlock":
                        if self.mutated("false_success"): return 200,{"code":"STARTED","state":"active"}
                        return 503,{"code":"UNLOCK_FAILED"}
                    self.db.execute("UPDATE rides SET state='active' WHERE id=?",(rid,))
                    self.db.execute("UPDATE vehicles SET state='in_use' WHERE id=?",(vid,))
                    self.db.execute("INSERT INTO events VALUES(?,?,0)",(rid,"start"))
                    return 200,{"code":"STARTED","state":"active"}
                if op=="cancel":
                    if state=="cancelled": return 200,{"code":"ALREADY_CANCELLED","state":state}
                    if state!="reserved": return 409,{"code":"INVALID_STATE"}
                    self.db.execute("UPDATE rides SET state='cancelled' WHERE id=?",(rid,))
                    self.db.execute("UPDATE vehicles SET state='available' WHERE id=?",(vid,))
                    self.db.execute("INSERT INTO events VALUES(?,?,0)",(rid,"cancel"))
                    return 200,{"code":"CANCELLED","state":"cancelled"}
                if op=="end":
                    if not isinstance(body,dict) or set(body)!={"minutes"} or type(body["minutes"]) is not int or not 1<=body["minutes"]<=120: return 400,{"code":"INVALID"}
                    if state=="ended":
                        if self.mutated("duplicate_charge"): self.db.execute("INSERT INTO events VALUES(?,?,?)",(rid,"charge",cents))
                        return 200,{"code":"ALREADY_ENDED","state":state,"cents":cents}
                    if state!="active": return 409,{"code":"INVALID_STATE"}
                    if fault=="settlement":
                        if self.mutated("silent_write"): self.db.execute("UPDATE rides SET state='ended' WHERE id=?",(rid,))
                        return 503,{"code":"SETTLEMENT_FAILED"}
                    cents=100+20*body["minutes"]
                    if self.mutated("pricing"): cents+=20
                    self.db.execute("UPDATE rides SET state='ended',cents=? WHERE id=?",(cents,rid))
                    self.db.execute("UPDATE vehicles SET state='available' WHERE id=?",(vid,))
                    self.db.execute("INSERT INTO events VALUES(?,?,?)",(rid,"charge",cents))
                    return 200,{"code":"ENDED","state":"ended","cents":cents}
        return 404,{"code":"NOT_FOUND"}

def handler(store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def process(self,method):
            actor=ACTORS.get(self.headers.get("Authorization","").removeprefix("Bearer ")) if self.headers.get("Authorization","").startswith("Bearer ") else None
            data=None
            try:
                if method=="POST":
                    n=int(self.headers.get("Content-Length","0"))
                    if not 0<n<=2048: raise ValueError()
                    data=json.loads(self.rfile.read(n))
                status,body=store.handle(method,urlparse(self.path).path,actor,data,self.headers.get("X-Fictional-Fault"))
            except (ValueError,TypeError): status,body=400,{"code":"INVALID"}
            raw=json.dumps(body).encode()
            self.send_response(status); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(raw))); self.end_headers(); self.wfile.write(raw)
        def do_GET(self): self.process("GET")
        def do_POST(self): self.process("POST")
    return Handler

@contextmanager
def serve(mutation="none"):
    store=Store(mutation); server=ThreadingHTTPServer(("127.0.0.1",0),handler(store))
    t=threading.Thread(target=server.serve_forever,kwargs={"poll_interval":.005},daemon=True); t.start()
    try: yield server.server_port,store.db
    finally: server.shutdown();t.join(5);server.server_close();store.db.close()
