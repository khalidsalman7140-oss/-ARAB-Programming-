# -*- coding: utf-8 -*-
"""Tests execute the actual CLI/interpreter; they never supply fabricated runtime output."""
import contextlib, importlib, io, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from arab.interpreter import مفسر, خطأ_تشغيل
from arab.lexer import tokenize
from arab.parser import parse
from arab.validation import validate

class EngineTests(unittest.TestCase):
 def run_code(self, code, input_text=''):
  stream=io.StringIO()
  with contextlib.redirect_stdout(stream), contextlib.redirect_stdin(io.StringIO(input_text)) if hasattr(contextlib,'redirect_stdin') else contextlib.nullcontext():
   from unittest.mock import patch
   with patch('sys.stdin',io.StringIO(input_text)):
    مفسر().نفذ_مصدر(code)
  return stream.getvalue()
 def test_arithmetic_digits(self): self.assertEqual(self.run_code('اطبع(٢ + ۳ * 4، ١٫٥ + ۲٫۵، 2 أس 3 أس 2)'), '14 4.0 512\n')
 def test_unicode_exact(self):
  value='العربية English 123 ١٢٣ ۱۲۳ ؟ ، ! 😀'
  self.assertEqual(self.run_code('اطبع('+json.dumps(value,ensure_ascii=False)+')'),value+'\n')
 def test_combining_marks(self): self.assertEqual(self.run_code('اجعل مُتغيّر = ٥\nاطبع(مُتغيّر)'), '5\n')
 def test_variables_types(self): self.assertEqual(self.run_code('اجعل س = ٣\nس += ٤\nاطبع(س، نوع(س)، نوع(صحيح)، نوع(فارغ))'), '7 عدد منطقي فارغ\n')
 def test_condition(self):self.assertEqual(self.run_code('إذا صحيح:\n    اطبع("أ")\nوإلا:\n    اطبع("ب")'), 'أ\n')
 def test_loops(self):self.assertEqual(self.run_code('اجعل س = ٠\nطالما س < ٣:\n    س += ١\n    إذا س == ٢:\n        تابع\n    اطبع(س)\nلكل ن في مدى(١، ٤):\n    إذا ن == ٣:\n        توقف\n    اطبع(ن)\nكرر ٢ مرات:\n    اطبع("ر")'), '1\n3\n1\n2\nر\nر\n')
 def test_functions_closure(self): self.assertEqual(self.run_code('دالة خارجي(س):\n    دالة داخلي(ص):\n        أرجع س + ص\n    أرجع داخلي\nاجعل د = خارجي(٧)\nاطبع(د(٥))'), '12\n')
 def test_recursive(self):self.assertEqual(self.run_code('دالة عاملي(ن):\n    إذا ن <= ١:\n        أرجع ١\n    أرجع ن * عاملي(ن - ١)\nاطبع(عاملي(٥))'), '120\n')
 def test_class(self):self.assertEqual(self.run_code('صنف طالب:\n    دالة بناء(ذات، اسم):\n        ذات.اسم = اسم\n    دالة عرض(ذات):\n        أرجع ذات.اسم\nاجعل ط = طالب("خالد")\nاطبع(ط.عرض())'), 'خالد\n')
 def test_lists_dicts(self):self.assertEqual(self.run_code('اجعل ق = [١، ٢]\nق[٠] = ٨\nاجعل د = {"اسم": "عرب"}\nد["اسم"] = "جديد"\nاطبع(ق[٠]، د["اسم"])'), '8 جديد\n')
 def test_input(self): self.assertEqual(self.run_code('اجعل اسم = اسأل("الاسم: ")\nاطبع("أهلاً"، اسم)','خالد\n'), 'الاسم: أهلاً خالد\n')
 def test_eof_is_error(self):
  with self.assertRaises(خطأ_تشغيل):self.run_code('اسأل()')
 def test_errors(self):
  for code in ('اطبع(١ / ٠)','اطبع(غير_معرف)','اطبع([١][٣])','اجعل س = 1\nس[0] = 3'):
   with self.subTest(code=code),self.assertRaises(خطأ_تشغيل): self.run_code(code)
 def test_try(self): self.assertIn('قسمة على صفر', self.run_code('حاول:\n    اطبع(١ / ٠)\nالتقط رسالة:\n    اطبع(رسالة)'))
 def test_short_circuit(self):self.assertEqual(self.run_code('اطبع(صحيح أو (١ / ٠)، خطأ و (١ / ٠))'), 'True False\n')
 def test_context_validation(self):
  for source in ('أرجع 1','توقف','تابع','طالما صحيح:\n    دالة س():\n        توقف'):
   with self.subTest(source=source),self.assertRaises(Exception):validate(parse(tokenize(source)))
 def test_statement_separator(self):
  with self.assertRaises(Exception):validate(parse(tokenize('اطبع(1) اطبع(2)')))
 def test_stdlib_math_text(self):self.assertEqual(self.run_code('استورد الرياضيات باسم ر\nمن النصوص استورد وصل\nاطبع(ر.جذر(٨١)، ر.أس(٢، ٣)، وصل(["أ"، "ب"]، "-"))'), '9.0 8 أ-ب\n')
 def test_files(self):
  with tempfile.TemporaryDirectory() as d:
   name=json.dumps(str(Path(d)/'ملف عربي.txt'),ensure_ascii=False)
   self.assertEqual(self.run_code(f'استورد الملفات\nالملفات.اكتب({name}، "نص عربي ١۲")\nاطبع(الملفات.اقرأ({name}))\nالملفات.احذف({name})'), 'نص عربي ١۲\n')
 def test_sqlite(self):
  self.assertEqual(self.run_code('استورد قواعد_البيانات باسم ق\nاجعل اتصال = ق.اتصل(":memory:")\nاتصال.نفذ("CREATE TABLE t (n TEXT)")\nاتصال.نفذ("INSERT INTO t VALUES (?)"، ["عرب"])\nاطبع(اتصال.استعلم("SELECT n FROM t")[٠]["n"])\nاتصال.أغلق()'), 'عرب\n')
 def test_bom(self):self.assertEqual(self.run_code('\ufeffاطبع("نعم")'), 'نعم\n')
 def test_module_import(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/'حساب.arab').write_text('دالة ضعف(س):\n    أرجع س * ٢\n',encoding='utf-8')
   output=io.StringIO()
   with contextlib.redirect_stdout(output):مفسر().نفذ_مصدر('استورد حساب\nمن حساب استورد ضعف باسم ض\nاطبع(حساب.ضعف(٣)، ض(٤))',str(root/'برنامج.arab'))
   self.assertEqual(output.getvalue(),'6 8\n')
 def test_cyclic_import(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/'أ.arab').write_text('استورد ب',encoding='utf-8');(root/'ب.arab').write_text('استورد أ',encoding='utf-8')
   with self.assertRaisesRegex(خطأ_تشغيل,'دائري'):مفسر().نفذ_مصدر('استورد أ',str(root/'برنامج.arab'))
 def test_cli_arabic_path_input(self):
  with tempfile.TemporaryDirectory(prefix='مسار عربي ') as d:
   p=Path(d)/'أول برنامج.arab';p.write_text('اطبع(اسأل("الاسم: "))',encoding='utf-8-sig')
   result=subprocess.run([sys.executable,str(ROOT/'arab.py'),'شغل',str(p)],input='عرب ۱۲\n',text=True,encoding='utf-8',capture_output=True)
   self.assertEqual(result.returncode,0,result.stderr);self.assertEqual(result.stdout,'الاسم: عرب ۱۲\n')
 def test_cli_check_stdin_error(self):
  p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'افحص','-'],input='إذا :',text=True,encoding='utf-8',capture_output=True)
  self.assertEqual(p.returncode,1);self.assertTrue(json.loads(p.stdout)['أخطاء']);self.assertNotIn('Traceback',p.stderr)
 def test_cli_missing_arg(self):
  p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'افحص'],text=True,encoding='utf-8',capture_output=True)
  self.assertEqual(p.returncode,2);self.assertNotIn('Traceback',p.stderr)
 def test_cli_invalid_utf8(self):
  with tempfile.TemporaryDirectory() as d:
   name=Path(d)/'bad.arab';name.write_bytes(b'\xff\xfe')
   for command in ('افحص','شغل'):
    p=subprocess.run([sys.executable,str(ROOT/'arab.py'),command,str(name)],capture_output=True,text=True,encoding='utf-8')
    self.assertEqual(p.returncode,1);self.assertNotIn('Traceback',p.stderr)
 def test_network_json(self):self.assertEqual(self.run_code('استورد الشبكات باسم ش\nاطبع(ش.جيسون_من_نص(ش.نص_من_جيسون({"اسم": "عرب"}))["اسم"])'), 'عرب\n')
 def test_random_time(self):
  self.assertEqual(self.run_code('استورد العشوائية باسم ع\nاستورد الزمن باسم ز\nاطبع(ع.بين(٣، ٣)، طول(ز.تاريخ()))'),'3 10\n')

if __name__=='__main__':unittest.main(verbosity=2)
