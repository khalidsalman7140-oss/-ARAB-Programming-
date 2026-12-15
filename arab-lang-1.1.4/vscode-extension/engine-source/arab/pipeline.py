"""Run a trusted project's native tools, with a dependency graph and JSONL evidence."""
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time
from urllib.parse import urlsplit
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler

FILE = 'تنسيق.json'


def engine_args():
    return [sys.executable] if getattr(sys, 'frozen', False) else [sys.executable, str(Path(__file__).resolve().parents[1] / 'arab.py')]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def loopback(address):
    if not isinstance(address, str): raise ValueError('رابط محلي مطلوب')
    u = urlsplit(address)
    if u.scheme != 'http' or u.hostname != '127.0.0.1' or not u.port or u.username or u.password:
        raise ValueError('المعاينة تدعم فقط http://127.0.0.1:PORT/')
    return address


class Pipeline:
    def __init__(self, root):
        from arab.project import inside
        self.root = root
        with inside(root, FILE).open(encoding='utf-8-sig') as f: config = json.load(f)
        if not isinstance(config,dict) or config.get('صيغة') != 1: raise ValueError('صيغة تنسيق غير مدعومة')
        self.tasks = config.get('مهام')
        if not isinstance(self.tasks,dict) or not 1 <= len(self.tasks) <= 128: raise ValueError('المهام: مطلوب بين 1 و128 مهمة')
        for name, task in self.tasks.items():
            if not name or len(name)>80 or not isinstance(task,dict): raise ValueError('بطاقة مهمة غير صالحة')
            cmd=task.get('أداة'); args=task.get('وسائط', []); deps=task.get('بعد', [])
            if not isinstance(cmd,str) or not re.fullmatch(r'[a-zA-Z0-9_+.-]+|عرب',cmd) or cmd.startswith(('.', '-')): raise ValueError('اسم أداة غير صالح: '+name)
            if not isinstance(args,list) or any(not isinstance(a,str) or '\x00' in a for a in args): raise ValueError('الوسائط مصفوفة نصوص: '+name)
            if not isinstance(deps,list) or any(not isinstance(d,str) or d not in self.tasks for d in deps): raise ValueError('اعتمادية غير معروفة: '+name)
            timeout=task.get('مهلة',120)
            if type(timeout) is not int or not 1<=timeout<=3600: raise ValueError('المهلة يجب أن تكون 1–3600 ثانية')
            cwd=inside(root,task.get('مجلد','.'))
            if not cwd.is_dir(): raise ValueError('مجلد المهمة غير موجود: '+name)
            if 'جاهزية' in task: loopback(task['جاهزية'])
        self.preview = config.get('معاينة'); self.running=[]
        if self.preview: loopback(self.preview)
        self.order(list(self.tasks))

    def order(self, names):
        seen=set(); visiting=set(); result=[]
        def visit(name):
            if name in visiting: raise ValueError('اعتمادية دائرية: '+name)
            if name in seen: return
            if name not in self.tasks: raise ValueError('مهمة غير معروفة: '+name)
            visiting.add(name)
            for d in self.tasks[name].get('بعد',[]): visit(d)
            visiting.remove(name);seen.add(name);result.append(name)
        for name in names: visit(name)
        return result

    def command(self, name):
        task=self.tasks[name]; tool=task['أداة']
        if tool=='عرب': cmd=engine_args()
        elif tool=='python3' and not getattr(sys,'frozen',False): cmd=[sys.executable]
        else:
            executable=shutil.which(tool)
            if not executable: raise ValueError('الأداة غير مثبتة أو غير موجودة في PATH: '+tool)
            if os.name=='nt' and Path(executable).suffix.lower() not in {'.exe','.com'}:
                raise ValueError('يلزم ملف تنفيذي مباشر؛ ملفات CMD/BAT ليست مدعومة')
            cmd=[os.path.abspath(executable)]
        return cmd+task.get('وسائط',[])

    def record(self, **event):
        self.log.write(json.dumps(event,ensure_ascii=False)+'\n');self.log.flush()

    def execute(self, names):
        from arab.project import inside
        plan=self.order(names)
        commands={n:self.command(n) for n in plan}  # no execution if a tool is missing
        log_dir=inside(self.root,'.arab-build');log_dir.mkdir(exist_ok=True)
        report=log_dir/(str(time.time_ns())+'.jsonl')
        print('سجل: '+str(report),flush=True)
        with report.open('x',encoding='utf-8') as self.log:
            self.record(event='plan', tasks=plan)
            old=None
            if os.name=='posix': old=signal.signal(signal.SIGTERM,lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
            try:
                for name in plan:
                    if any(p.poll() is not None for _,p in self.running): raise ValueError('خدمة انتهت قبل اكتمال سلسلة العمل')
                    self.start(name,commands[name]);
                if self.running and any('جاهزية' in self.tasks[n] for n in names):
                    if self.preview: print('معاينة: '+self.preview,flush=True)
                    print('الخدمات جاهزة. أوقف العملية لإنهائها.',flush=True)
                    while True:
                        for n,p in self.running:
                            if p.poll() is not None: raise ValueError(f'انتهت الخدمة {n} برمز {p.returncode}')
                        time.sleep(.2)
                self.record(event='finish',status='passed');return 0
            except KeyboardInterrupt:
                self.record(event='finish',status='stopped');return 130
            except (ValueError,OSError,subprocess.TimeoutExpired) as error:
                self.record(event='finish',status='failed',error=str(error));raise
            finally:
                for name,p in reversed(self.running):
                    self.terminate(p); self.record(event="service_exit",task=name,code=p.returncode)
                if old is not None: signal.signal(signal.SIGTERM,old)

    @staticmethod
    def terminate(p):
        if os.name=='posix':
            try: os.killpg(p.pid,signal.SIGTERM)
            except ProcessLookupError: return
        elif p.poll() is None: p.terminate()
        try: p.wait(timeout=2)
        except subprocess.TimeoutExpired: pass
        if os.name=='posix':
            try: os.killpg(p.pid,signal.SIGKILL)
            except ProcessLookupError: pass
        elif p.poll() is None: p.kill()
        p.wait()

    def start(self,name,cmd):
        from arab.project import inside
        task=self.tasks[name]; t=time.monotonic();url=task.get('جاهزية')
        self.record(event='start',task=name);print('▶ '+name,flush=True)
        if url:
            opener=build_opener(ProxyHandler({}),NoRedirect())
            try:
                with opener.open(url,timeout=.3): pass
            except OSError: pass
            else: raise ValueError('رابط الجاهزية مشغول قبل التشغيل: '+url)
        with (Path(self.log.name).parent/(Path(self.log.name).stem+'.'+str(time.time_ns())+'.log')).open('xb',buffering=0) as output:
            self.record(event='output',task=name,file=Path(output.name).name)
            child = subprocess.Popen(cmd,cwd=inside(self.root,task.get('مجلد','.')),stdin=subprocess.DEVNULL,stdout=output,stderr=subprocess.STDOUT,start_new_session=os.name=='posix',env={**os.environ,'PYTHONUNBUFFERED':'1','PYTHONUTF8':'1'})
            if url: self.running.append((name,child))
            try:
                if url:
                    while time.monotonic()-t < min(30,task.get('مهلة',120)):
                        if child.poll() is not None: raise ValueError(f'خرجت {name} برمز {child.returncode} قبل الجاهزية')
                        try:
                            with opener.open(url,timeout=.5) as response:
                                if response.status==200: break
                        except OSError: pass
                        time.sleep(.15)
                    else: raise ValueError('لم تصبح الخدمة جاهزة: '+name)
                    self.record(event='ready',task=name,url=url)
                    return
                cursor=0
                with open(output.name,'rb') as reader:
                    while child.poll() is None:
                        cursor=self.relay(reader,cursor)
                        if time.monotonic()-t > task.get('مهلة',120): raise ValueError('انتهت مهلة المهمة: '+name)
                        time.sleep(.06)
                    self.relay(reader,cursor,drain=True)
                self.record(event='exit',task=name,code=child.returncode,seconds=round(time.monotonic()-t,3))
                if child.returncode: raise ValueError(f'فشلت المهمة {name}: {child.returncode}')
            finally:
                if not url or sys.exc_info()[0]: self.terminate(child)

    @staticmethod
    def relay(reader,cursor,drain=False):
        # Only complete records while running, to preserve split UTF-8 characters.
        reader.seek(cursor)
        while True:
            b=reader.readline(65536)
            if not b: break
            if not drain and not b.endswith(b'\n') and len(b)<65536: break
            print(b.decode('utf-8',errors='replace'),end='',flush=True);cursor=reader.tell()
        return cursor


def main(args):
    if len(args)<2 or args[0] not in ('خطة','نفذ'):
        print('عَرَب مشروع نسق <خطة|نفذ> <مجلد> <مهمة...>',file=sys.stderr);return 2
    try:
        pipeline=Pipeline(Path(args[1]).resolve()); names=args[2:]
        if args[0]=='خطة':
            for name in pipeline.order(names or list(pipeline.tasks)):
                print(name+' ← '+', '.join(pipeline.tasks[name].get('بعد',[]))+' • '+pipeline.tasks[name]['أداة'])
            return 0
        if not names: raise ValueError('حدّد مهمة واحدة على الأقل')
        return pipeline.execute(names)
    except (ValueError,KeyError,OSError,subprocess.TimeoutExpired, UnicodeError) as e:
        print('خطأ التنسيق: '+str(e),file=sys.stderr);return 1
