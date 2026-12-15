#!/usr/bin/env python3
"""Networked real-pip lifecycle in a disposable clean venv. Not part of offline unittest."""
from pathlib import Path
import json,os,subprocess,sys,tempfile,venv
ROOT=Path(__file__).resolve().parents[1]
results=[]
with tempfile.TemporaryDirectory(prefix='arab-real-pip-') as tmp:
 folder=Path(tmp);venv.EnvBuilder(with_pip=True).create(folder/'venv')
 python=folder/'venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
 env={**os.environ,'PYTHONUTF8':'1','PYTHONIOENCODING':'utf-8','ARAB_HOME':str(folder/'packages'),'PIP_INDEX_URL':'https://pypi.org/simple','PIP_TRUSTED_HOST':''}
 def run(name,args,expected=0,contains=None):
  p=subprocess.run([str(python),*args],env=env,input='',capture_output=True,text=True,encoding='utf-8',timeout=180)
  ok=p.returncode==expected and (contains is None or contains in p.stdout+p.stderr)
  results.append({'test':name,'method':'actual subprocess in new venv; real pip resolver/download/install/import/uninstall','expected':{'exit':expected,'contains':contains},'actual':{'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr},'status':'PASS' if ok else 'FAIL'})
  if not ok:raise AssertionError(name+'\n'+p.stdout+p.stderr)
 try:
  run('تثبيت متطلبات المحرك من الفهرس الحقيقي',['-m','pip','install','--no-input','packaging>=23.2,<27'])
  cli=[str(ROOT/'arab.py'),'بايثون']
  run('معاينة اعتماديات قبل التثبيت',cli+['خطة','colorama==0.4.6'],contains='colorama')
  run('تثبيت حزمة PyPI فعلية',cli+['ثبت','colorama==0.4.6'],contains='colorama')
  lock=json.loads((folder/'venv/arab-python-lock.json').read_text());assert any(p['name'].lower()=='colorama' and p['version']=='0.4.6' for p in lock['packages'])
  source=folder/'اختبار حقيقي.arab';source.write_text('استورد بايثون باسم ب\nاجعل أ = ب.استورد("colorama")\nاطبع(أ.__version__)\n',encoding='utf-8')
  run('استيراد الحزمة الحقيقية من برنامج عرب',[str(ROOT/'arab.py'),'شغل',str(source)],contains='0.4.6')
  run('معلومات حزمة فعلية',cli+['معلومات','colorama'],contains='0.4.6')
  run('تحديث حزمة مثبتة',cli+['حدث','colorama==0.4.6'],contains='colorama')
  run('تحقق الاعتماديات الفعلية',cli+['تحقق'],contains='No broken requirements')
  run('تثبيت NumPy حقيقياً من غلاف عربي داخل venv',[str(ROOT/'arab.py'),'ثبت','مكتبة','مكتبة_المصفوفات'],contains='تم تثبيت')
  run('تثبيت Pillow حقيقياً من غلاف عربي داخل venv',[str(ROOT/'arab.py'),'ثبت','مكتبة','مكتبة_الصور'],contains='تم تثبيت')
  science=folder/'مكتبات فعلية.arab';science.write_text('استورد مكتبة_المصفوفات باسم م\nاطبع(م.مجموع(م.أنشئ([١، ٢، ٣])))\nاستورد بايثون باسم ب\nاستورد مكتبة_الصور باسم ص\nاجعل وحدة = ب.استورد("PIL.Image")\nاجعل صورة = ب.استدع(وحدة، "new"، ["RGB"، [١٢، ٨]])\nاجعل مصغرة = ص.غيّر_الحجم(صورة، ٦، ٤)\nاطبع(ص.حجم(مصغرة)[٠])\n',encoding='utf-8')
  run('استخدام NumPy وPillow المثبتتين من برنامج عرب',[str(ROOT/'arab.py'),'شغل',str(science)],contains='6.0\n6')
  run('حذف حزمة فعلية',cli+['احذف','colorama'],contains='Successfully uninstalled')
  run('إثبات زوال الحزمة',['-I','-c','import importlib.util; assert importlib.util.find_spec("colorama") is None'])
 finally:
  path=ROOT/'reports/python-pip-integration.json';path.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
  print(json.dumps([{'test':x['test'],'status':x['status']} for x in results],ensure_ascii=False,indent=2))
