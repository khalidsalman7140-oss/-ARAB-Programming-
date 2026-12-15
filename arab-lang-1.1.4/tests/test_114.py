import contextlib,io,json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from arab.interpreter import مفسر

class Release114(unittest.TestCase):
 def test_numeric_precision_arabic_and_tabs(self):
  text=io.StringIO()
  with contextlib.redirect_stdout(text):
   مفسر().نفذ_مصدر('اطبع(عدد("۹۰۰۷۱۹۹۲۵۴۷۴۰۹۹۳"))\nإذا صحيح:\n\tاطبع(عدد("١٫٥"), "أ\tب")')
  self.assertEqual(text.getvalue(),'9007199254740993\n1.5 أ\tب\n')
 def test_diagnostics_non_decimal_and_large(self):
  for bad in ['اطبع(²)','اطبع('+'9'*5000+')']:
   with self.subTest(bad=bad[:10]):
    p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'افحص','-'],input=bad,text=True,capture_output=True,encoding='utf8');self.assertEqual(p.returncode,1);self.assertTrue(json.loads(p.stdout)['أخطاء']);self.assertNotIn('Traceback',p.stderr)
 def test_library_search(self):
  for query,code,part in [('NumPy',0,'مكتبة_المصفوفات'),('الفَارُوق',0,'مكتبة_الفاروق'),('zzz-unmatched',1,'لا نتائج')]:
   p=subprocess.run([sys.executable,str(ROOT/'arab.py'),'ابحث','مكتبة',query],capture_output=True,text=True,encoding='utf8');self.assertEqual(p.returncode,code);self.assertIn(part,p.stdout)
