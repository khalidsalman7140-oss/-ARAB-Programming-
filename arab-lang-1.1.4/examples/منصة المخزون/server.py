import json, sqlite3, subprocess, os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent
DB=ROOT/'.arab-build/stock.sqlite'
PORT=int(os.getenv('ARAB_STOCK_PORT','8766'))
with sqlite3.connect(DB) as db: db.executescript((ROOT/'schema.sql').read_text(encoding='utf-8'))
class Handler(BaseHTTPRequestHandler):
    def send(self,data,kind,code=200):
        self.send_response(code);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    def json(self,data,code=200): self.send(json.dumps(data,ensure_ascii=False).encode(),'application/json; charset=utf-8',code)
    def do_GET(self):
        if self.path=='/health': return self.json({'ready':True})
        if self.path=='/api/stock':
            with sqlite3.connect(DB) as db: rows=db.execute('SELECT id,name,quantity FROM stock ORDER BY id').fetchall()
            data=[dict(id=i,name=name,quantity=n,reorder=int(subprocess.check_output([ROOT/'.arab-build/stock',str(n)],timeout=2))) for i,name,n in rows]
            return self.json(data)
        files={'/':('index.html','text/html'),'/app.js':('app.js','application/javascript'),'/style.css':('style.css','text/css')}
        if self.path in files:
            f,kind=files[self.path];return self.send((ROOT/'web'/f).read_bytes(),kind+'; charset=utf-8')
        self.json({'error':'غير موجود'},404)
    def do_POST(self):
        if self.path!='/api/stock': return self.json({'error':'غير موجود'},404)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<4096: raise ValueError()
            obj=json.loads(self.rfile.read(n)); ident=obj['id'];qty=obj['quantity']
            if type(ident) is not int or type(qty) is not int or not 0<=qty<=100000 or not 0<ident<=100000: raise ValueError()
        except (ValueError,KeyError,TypeError): return self.json({'error':'بيانات غير صالحة'},400)
        with sqlite3.connect(DB) as db:
            if db.execute('UPDATE stock SET quantity=? WHERE id=?',(qty,ident)).rowcount!=1:return self.json({'error':'غير موجود'},404)
        self.json({'updated':True})
ThreadingHTTPServer(('127.0.0.1',PORT),Handler).serve_forever()
