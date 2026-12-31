"""Independent fictional fleet platform for local QA only."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse
import json,sqlite3,threading
class Store:
    def __init__(self,mutation="none"):
        self.mutation=mutation;self.lock=threading.RLock()
        self.db=sqlite3.connect(":memory:",check_same_thread=False)
        self.db.executescript("""
        CREATE TABLE vehicles(id TEXT PRIMARY KEY, fleet TEXT NOT NULL, state TEXT NOT NULL);
        CREATE TABLE rides(id TEXT PRIMARY KEY, rider TEXT, fleet TEXT, vehicle TEXT, state TEXT, cents INTEGER);
        CREATE TABLE events(ride TEXT, event TEXT, cents INTEGER);
        INSERT INTO vehicles VALUES('v1','north','available'),('v2','north','unavailable'),('v3','south','available');
        """)
    def snapshot(self):
        with self.lock:
            return {"vehicles":dict(self.db.execute("SELECT id,state FROM vehicles").fetchall()),
                    "rides":{r[0]:{"state":r[1],"cents":r[2]} for r in self.db.execute("SELECT id,state,cents FROM rides")},
                    "events":[list(r) for r in self.db.execute("SELECT ride,event,cents FROM events ORDER BY rowid")]}
    def handle(self,method,path,actor,body,fault):
        if actor is None:return 401,{"code":"AUTH_REQUIRED"}
        rider,fleet=actor
        with self.lock:
            parts=path.strip("/").split("/")
            if method=="GET" and len(parts)==2 and parts[0]=="vehicles":
                v=self.db.execute("SELECT fleet,state FROM vehicles WHERE id=?",(parts[1],)).fetchone()
                if not v:return 404,{"code":"NOT_FOUND"}
                if v[0]!=fleet and self.mutation not in ("tenant","all"):return 403,{"code":"DENIED"}
                return 200,{"code":"OK","vehicle":parts[1],"state":v[1]}
            if method=="POST" and path=="/rides/start":
                if not isinstance(body,dict) or set(body)!={"vehicle","ride"} or not all(isinstance(body[x],str) and body[x] for x in body):return 400,{"code":"INVALID"}
                v=self.db.execute("SELECT fleet,state FROM vehicles WHERE id=?",(body["vehicle"],)).fetchone()
                if not v:return 404,{"code":"NOT_FOUND"}
                if v[0]!=fleet and self.mutation not in ("tenant","all"):return 403,{"code":"DENIED"}
                old=self.db.execute("SELECT rider,fleet,vehicle,state FROM rides WHERE id=?",(body["ride"],)).fetchone()
                if old:
                    if old[:3]!=(rider,fleet,body["vehicle"]):return 409,{"code":"CONFLICT"}
                    return 200,{"code":"ALREADY_STARTED","ride":body["ride"],"state":old[3]}
                if v[1]!="available":return 409,{"code":"UNAVAILABLE"}
                if fault=="unlock":
                    if self.mutation in ("false_success","all"):return 200,{"code":"STARTED","ride":body["ride"],"state":"active"}
                    return 503,{"code":"UNLOCK_FAILED"}
                self.db.execute("INSERT INTO rides VALUES(?,?,?,?,?,?)",(body["ride"],rider,fleet,body["vehicle"],"active",0))
                self.db.execute("UPDATE vehicles SET state='in_use' WHERE id=?",(body["vehicle"],))
                self.db.execute("INSERT INTO events VALUES(?,?,?)",(body["ride"],"start",0));self.db.commit()
                return 200,{"code":"STARTED","ride":body["ride"],"state":"active"}
            if len(parts) in (2,3) and parts[0]=="rides":
                r=self.db.execute("SELECT rider,fleet,vehicle,state,cents FROM rides WHERE id=?",(parts[1],)).fetchone()
                if not r:return 404,{"code":"NOT_FOUND"}
                if (rider,fleet)!=r[:2] and self.mutation not in ("tenant","all"):return 403,{"code":"DENIED"}
                if len(parts)==2 and method=="GET":return 200,{"code":"OK","state":r[3],"cents":r[4]}
                if len(parts)==3 and parts[2]=="end" and method=="POST":
                    if not isinstance(body,dict) or set(body)!={"minutes"} or type(body["minutes"]) is not int or not 1<=body["minutes"]<=120:return 400,{"code":"INVALID"}
                    if r[3]=="ended":
                        if self.mutation in ("duplicate_charge","all"):
                            self.db.execute("INSERT INTO events VALUES(?,?,?)",(parts[1],"charge",r[4]));self.db.commit()
                        return 200,{"code":"ALREADY_ENDED","state":"ended","cents":r[4]}
                    if fault=="settlement":
                        if self.mutation in ("silent_write","all"):
                            self.db.execute("UPDATE rides SET state='ended' WHERE id=?",(parts[1],));self.db.commit()
                        return 503,{"code":"SETTLEMENT_FAILED"}
                    cents=100+20*body["minutes"]  # fictional integer tariff, no real payments
                    self.db.execute("UPDATE rides SET state='ended',cents=? WHERE id=?",(cents,parts[1]))
                    self.db.execute("UPDATE vehicles SET state='available' WHERE id=?",(r[2],))
                    self.db.execute("INSERT INTO events VALUES(?,?,?)",(parts[1],"charge",cents));self.db.commit()
                    return 200,{"code":"ENDED","state":"ended","cents":cents}
            return 404,{"code":"NOT_FOUND"}

def handler(store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def process(self,method):
            try:
                if method=="POST":
                    n=int(self.headers.get("Content-Length","0"))
                    if not 0<n<=2048:raise ValueError()
                    data=json.loads(self.rfile.read(n))
                else:data=None
                actor={"Bearer demo-north":("rider-n","north"),"Bearer demo-south":("rider-s","south")}.get(self.headers.get("Authorization"))
                status,body=store.handle(method,urlparse(self.path).path,actor,data,self.headers.get("X-Fictional-Fault"))
            except (ValueError,TypeError):status,body=400,{"code":"INVALID"}
            raw=json.dumps(body).encode()
            self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
        def do_GET(self):self.process("GET")
        def do_POST(self):self.process("POST")
    return Handler

@contextmanager
def serve(mutation="none"):
    store=Store(mutation);server=ThreadingHTTPServer(("127.0.0.1",0),handler(store))
    t=threading.Thread(target=server.serve_forever,kwargs={"poll_interval":.01},daemon=True);t.start()
    try:yield server.server_port,store
    finally:server.shutdown();t.join(5);server.server_close();store.db.close()
