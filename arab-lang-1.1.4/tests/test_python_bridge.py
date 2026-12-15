# -*- coding: utf-8 -*-
import contextlib, io, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from arab.interpreter import مفسر, خطأ_تشغيل
from arab.stdlib import بايثون as bridge
from arab import python_packages

class PythonBridgeTests(unittest.TestCase):
 def execute(self,source):
  out=io.StringIO()
  with contextlib.redirect_stdout(out):مفسر().نفذ_مصدر(source)
  return out.getvalue()
 def test_real_python_module(self):
  self.assertEqual(self.execute('استورد بايثون باسم ب\nاجعل ر = ب.استورد("math")\nاطبع(ب.استدع(ر، "sqrt"، [٨١]))'),'9.0\n')
 def test_arabic_aliases(self):
  self.assertEqual(self.execute('استورد بايثون باسم ب\nاجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"، "عاملي": "factorial"})\nاطبع(ر.جذر(٨١)، ر.عاملي(٥))'),'9.0 120\n')
 def test_keywords(self):
  self.assertEqual(self.execute('استورد بايثون باسم ب\nاجعل ج = ب.استورد("json")\nاطبع(ب.استدع(ج، "dumps"، [{"اسم": "عرب"}]، {"ensure_ascii": خطأ}))'),'{"اسم": "عرب"}\n')
 def test_python_file(self):
  with tempfile.TemporaryDirectory(prefix='ملف بايثون ') as d:
   p=Path(d)/'دوال.py';p.write_text('def اجمع(أ، ب):\n    return أ + ب\n'.replace('،',','),encoding='utf-8')
   self.assertEqual(self.execute('استورد بايثون باسم ب\nاجعل وحدة = ب.حمّل_ملف('+json.dumps(str(p),ensure_ascii=False)+')\nاطبع(وحدة.اجمع(٢، ٣))'),'5\n')
 def test_invalid_alias_rejected(self):
  with self.assertRaises(AttributeError):bridge.اربط(bridge.استورد('math'),{'غير_موجود':'not_a_function'})
 def test_python_exceptions_not_hidden(self):
  with self.assertRaises(خطأ_تشغيل):self.execute('استورد بايثون باسم ب\nاجعل ر = ب.استورد("math")\nاطبع(ر.sqrt(-١))')
 def test_invalid_requirement(self):
  for value in ['--index-url=https://invalid','colorama @ https://example.com/x.whl','colorama; python_version>="3"']:
   with self.subTest(value=value),self.assertRaises(ValueError):python_packages._requirement(value)
 def test_no_global_pip_mutation(self):
  if sys.prefix!=sys.base_prefix:self.skipTest('Run this guard check outside venv')
  self.assertEqual(python_packages.main(['ثبت','colorama==0.4.6']),2)
 def test_environment_json(self):
  p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'بيئة'],capture_output=True,text=True,encoding='utf-8')
  self.assertEqual(p.returncode,0,p.stderr);self.assertIn('المفسر',json.loads(p.stdout))
if __name__=='__main__':unittest.main(verbosity=2)
