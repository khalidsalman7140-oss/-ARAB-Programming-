from pathlib import Path
import json, os, subprocess, tempfile, venv, sys
r=Path(__file__).resolve().parents[1]; results=[]
with tempfile.TemporaryDirectory(prefix='اختبار الفاروق ') as tmp:
 p=Path(tmp); venv.EnvBuilder(with_pip=True).create(p/'venv'); exe=p/'venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python'); env={**os.environ,'ARAB_HOME':str(p/'packages'),'PIP_INDEX_URL':'https://pypi.org/simple','PIP_DISABLE_PIP_VERSION_CHECK':'1'}
 def run(name,args,needle='',code=0,stdin=''):
  proc=subprocess.run([str(exe),*map(str,args)],cwd=p,env=env,capture_output=True,encoding='utf-8',text=True,input=stdin,timeout=120)
  passed=proc.returncode==code and needle in proc.stdout+proc.stderr
  results.append(dict(test=name,expected=dict(code=code,contains=needle),actual=dict(code=proc.returncode,stdout=proc.stdout,stderr=proc.stderr),status='PASS' if passed else 'FAIL'))
  if not passed:raise RuntimeError(results[-1])
  return proc.stdout
 cli=[r/'vscode-extension/engine-source/arab.py']
 try:
  run('تثبيت الغلاف والحزمة الفعلية من PyPI',cli+['ثبت','مكتبة','مكتبة_الفاروق'],'تم تثبيت')
  run('النسخة المعتمدة',['-c','from importlib.metadata import version;print(version("alfarouqai"))'],'0.3.0a2')
  run('مثال تفاعلي من الإضافة',cli+['شغل',r/'vscode-extension/examples/الفاروق.arab'],'عدد الكلمات: 3',stdin='عرب تحلل النص\n')
  (p/'بيانات.csv').write_text('درجة\n10\n20\n',encoding='utf-8-sig');(p/'نص.txt').write_text('نص عربي صحيح',encoding='utf-8-sig')
  f=p/'فحص.arab';f.write_text('''استورد مكتبة_الفاروق باسم ف
اطبع(ف.حلل_العربية("أَهلاً بالعربية")["data"]["word_count"])
اطبع(ف.حلل_جدولا("بيانات.csv")["data"]["columns"]["درجة"]["mean"])
اطبع(ف.اقرأ_نصا("نص.txt")["data"]["text"])
اطبع(ف.ابحث("عرب لغة برمجة حقيقية"، "برمجة")["data"]["rows"][٠]["text"])
اطبع(ف.اخف_بيانات("عنوان test@example.com")["data"]["text"])
''',encoding='utf8')
  run('نتائج خمسة محولات محلية',cli+['شغل',f],'2\n15.0\nنص عربي صحيح\nعرب لغة برمجة حقيقية\nعنوان [EMAIL]')
  run('تحقق',cli+['تحقق','من','المكتبات'],'[سليمة] مكتبة_الفاروق')
  run('تحديث الغلاف المثبّت',cli+['حدث','مكتبة','مكتبة_الفاروق'],'تم تثبيت')
  run('إزالة الغلاف',cli+['احذف','مكتبة','مكتبة_الفاروق'],'تم حذف')
  run('عدم الاستيراد بعد الإزالة',cli+['شغل',f],'غير مثبتة',code=1)
 finally:
  (r/'reports/farouq-113.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
  for x in results:print(x['status'],x['test'])
