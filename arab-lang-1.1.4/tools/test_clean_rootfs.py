from pathlib import Path
import subprocess,shutil,json,os,re,tempfile
r=Path(__file__).resolve().parents[1];root=Path(tempfile.mkdtemp(prefix='arab-clean-root-'))
shutil.copytree(r/'runtime/linux-x64',root/'arab',dirs_exist_ok=True)
shutil.copytree(r/'examples',root/'cases',dirs_exist_ok=True)
(root/'tmp').mkdir(exist_ok=True);(root/'home').mkdir(exist_ok=True)
files=[root/'arab/arab',*list((root/'arab').rglob('*.so*'))]
libs=set()
for f in files:
 if not f.is_file():continue
 p=subprocess.run(['ldd',str(f)],capture_output=True,text=True)
 for path in re.findall(r'(/[^\s()]+)',p.stdout):
  if Path(path).is_file() and not str(root) in path:libs.add(path)
for lib in libs:
 dest=root/lib.lstrip('/');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(lib,dest)
results=[]
def run(name,args,input='',expected=0,contains=None):
 p=subprocess.run(['sudo','chroot',str(root),'/arab/arab',*args],env={'PATH':'/usr/bin:/bin','LANG':'C','HOME':'/home','ARAB_HOME':'/home/packages'},input=input,capture_output=True,text=True,encoding='utf-8',timeout=30)
 status=p.returncode==expected and (contains is None or contains in p.stdout+p.stderr)
 results.append(dict(test=name,method='sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained',expected={'code':expected,'contains':contains},actual={'code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},status='PASS' if status else 'FAIL'))
run('الإصدار دون Python مثبت',['اعرض','الإصدار'],contains='1.1.7-preview')
run('برنامج شامل داخل rootfs نظيف',['شغل','/cases/برنامج_شامل.arab'],input='خالد\n٥\n',contains='المجموع: 15')
run('UTF-8 مع locale=C',['شغل','/cases/اختبار_الترميز.arab'],input='عرب English ١۲\n',contains='وصل: عرب English ١۲')
run('تثبيت مكتبة عرب في rootfs',['ثبت','مكتبة','مكتبة_الإحصاء'],contains='تم تثبيت')
run('استيراد مكتبة عرب في rootfs',['شغل','/cases/مكتبة_الإحصاء.arab'],contains='6\n5.0')
run('فحص المكتبات في rootfs',['تحقق','من','المكتبات'],contains='سليمة')
run('SQLite في rootfs',['شغل','/cases/قاعدة_بيانات.arab'],contains='سارة')
run('علمية غير مضمّنة تفشل بوضوح',['ثبت','مكتبة','مكتبة_المصفوفات'],expected=1,contains='لا يمكن تثبيتها')
p=r/'reports/clean-rootfs.json';p.write_text(json.dumps({'rootfs_contains_system_python':False,'contains_bundled_CPython':True,'system_libraries':sorted(libs),'tests':results},ensure_ascii=False,indent=2),encoding='utf-8')
for x in results:print(x['status'],x['test'],x['actual'])
assert all(x['status']=='PASS' for x in results)
