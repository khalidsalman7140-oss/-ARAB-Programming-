#!/usr/bin/env python3
"""Execute examples and fenced ARAB snippets; record observed output, not marketing claims."""
from pathlib import Path
import json,os,re,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[1];results=[]
with tempfile.TemporaryDirectory(prefix='arab-examples-') as tmp:
 folder=Path(tmp);env={**os.environ,'ARAB_HOME':str(folder/'libraries'),'PYTHONUTF8':'1'}
 for name in ['مكتبة_الإحصاء','مكتبة_المصفوفات','مكتبة_البيانات']:
  subprocess.run([sys.executable,str(ROOT/'arab.py'),'ثبت','مكتبة',name],env=env,cwd=tmp,capture_output=True,check=True)
 def run(name,path,input_text):
  p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'شغل',str(path)],env=env,cwd=tmp,input=input_text,capture_output=True,text=True,encoding='utf-8',timeout=30)
  results.append({'test':name,'method':'actual CLI subprocess','expected':{'exit':0},'actual':{'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr},'status':'PASS' if p.returncode==0 else 'FAIL'})
 for file in sorted((ROOT/'examples').rglob('*')):
  if file.name in ('الفاروق.arab','دفتر_المصروفات.arab'): continue  # separate networked test in tests/run_farouq.py
  if file.suffix in ('.arab','.يمن','.خالد'):
   run(str(file.relative_to(ROOT)),file,'خالد\n٥\n' if file.name=='برنامج_شامل.arab' else 'نص عربي English ١۲\n٥\n')
 for name in ['docs/GUIDE_AR.md','docs/GUIDE_EN.md','vscode-extension/README.md']:
  for index,source in enumerate(re.findall(r'```arab\n(.*?)```',(ROOT/name).read_text(),re.S),1):
   file=folder/('example-'+str(len(results))+'.arab');file.write_text(source,encoding='utf-8');run(name+' block '+str(index),file,'٥\n')
(ROOT/'reports/examples-1.1.1.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Executed {len(results)} examples/documentation blocks; failures: {sum(x["status"]!="PASS" for x in results)}')
for x in results:
 if x['status']!='PASS':print(x)
assert all(x['status']=='PASS' for x in results)
