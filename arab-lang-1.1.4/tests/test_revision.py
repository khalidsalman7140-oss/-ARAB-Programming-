import json, os, subprocess, sys, tempfile, threading, unittest
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT = Path(__file__).resolve().parents[1]

class RevisionTests(unittest.TestCase):
    def cli(self,*args, env=None, data=''):
        return subprocess.run([sys.executable,str(ROOT/'arab.py'),*map(str,args)],input=data,env=env,capture_output=True,text=True,encoding='utf8',timeout=30)

    def test_terminal_transcript_preserves_stdin_stdout_stderr_and_exit(self):
        with tempfile.TemporaryDirectory() as temp:
            source=Path(temp)/'ملف عربي.arab'; log=Path(temp)/'output.jsonl'
            source.write_text('اجعل اسم = اسأل("الاسم: ")\nاطبع("أهلاً English ١٢٣ ۱۲۳"، اسم)\nاطبع(١ / ٠)',encoding='utf-8-sig')
            plain=self.cli('شغل',source,data='سارة\n'); extra=self.cli('شغل_بعرض',source,log,data='سارة\n')
            self.assertEqual((plain.stdout,plain.stderr,plain.returncode),(extra.stdout,extra.stderr,extra.returncode))
            self.assertEqual(extra.returncode,1)
            rows=[json.loads(line) for line in log.read_text(encoding='utf8').splitlines()]
            self.assertEqual(''.join(text for tag,text in rows if tag=='out'),plain.stdout)
            self.assertEqual(''.join(text for tag,text in rows if tag=='err'),plain.stderr)
            before=log.read_bytes(); self.assertNotEqual(self.cli('شغل_بعرض',source,log).returncode,0);self.assertEqual(before,log.read_bytes())

    def test_nfc_filename_fallback(self):
        import unicodedata
        with tempfile.TemporaryDirectory() as temp:
            name=Path(temp)/'أول.arab';name.write_text('اطبع("صحيح")',encoding='utf8')
            self.assertEqual(self.cli('شغل',Path(temp)/unicodedata.normalize('NFD',name.name)).stdout,'صحيح\n')

    def test_actual_scipy_requests_install_use_and_remove(self):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                data='{"رسالة":"أهلاً"}'.encode();self.send_response(200);self.send_header('Content-Type','application/json; charset=utf-8');self.end_headers();self.wfile.write(data)
            def log_message(self,*args):pass
        with tempfile.TemporaryDirectory() as temp, ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
            try:
                env={**os.environ,'ARAB_HOME':temp}; names=['مكتبة_الحساب_العلمي','مكتبة_طلبات_الويب']
                for name in names:
                    p=self.cli('ثبت','مكتبة',name,env=env);self.assertEqual(p.returncode,0,p.stdout+p.stderr)
                program=Path(temp)/'حساب.arab'; program.write_text('استورد مكتبة_الحساب_العلمي باسم ح\nاستورد مكتبة_طلبات_الويب باسم ش\nاطبع(ح.تكامل([٠، ٢، ٤]، [٠، ١، ٢])، ح.مسافة([٠، ٠]، [٣، ٤]))\nاطبع(ش.جيسون("http://127.0.0.1:'+str(server.server_port)+'")["رسالة"])',encoding='utf8')
                p=self.cli('شغل',program,env=env);self.assertEqual(p.stdout,'4.0 5.0\nأهلاً\n',p.stderr)
                self.assertEqual(self.cli('تحقق','من','المكتبات',env=env).returncode,0)
                for name in names:
                    self.assertEqual(self.cli('حدث','مكتبة',name,env=env).returncode,0)
                    self.assertEqual(self.cli('احذف','مكتبة',name,env=env).returncode,0)
                self.assertNotEqual(self.cli('شغل',program,env=env).returncode,0)
            finally:server.shutdown();t.join()
