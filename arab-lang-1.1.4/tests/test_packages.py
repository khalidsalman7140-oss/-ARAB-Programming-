# -*- coding: utf-8 -*-
import contextlib, importlib, io, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from arab import pkm
from arab.interpreter import مفسر

class PackageTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory(prefix='مكتبات عرب ')
  self.patches=[patch.object(pkm,'بيت_عرب',self.temp.name),patch.object(pkm,'مجلد_المكتبات',str(Path(self.temp.name)/'مكتبات'))]
  for p in self.patches:p.start()
 def tearDown(self):
  for p in self.patches:p.stop()
  self.temp.cleanup()
 def test_native_lifecycle(self):
  name='مكتبة_الإحصاء'
  self.assertEqual(pkm.اعرض(),0);self.assertEqual(pkm.معلومات(name),0);self.assertFalse(pkm.مثبتة(name))
  self.assertEqual(pkm.ثبت(name),0);self.assertTrue(pkm.مثبتة(name));self.assertEqual(pkm.تحقق(),0)
  out=io.StringIO()
  with contextlib.redirect_stdout(out):مفسر().نفذ_مصدر('استورد مكتبة_الإحصاء باسم إ\nاطبع(إ.مجموع([١، ٢، ٣])، إ.متوسط([٤، ٦]))')
  self.assertEqual(out.getvalue(),'6 5.0\n');self.assertEqual(pkm.حدث(name),0);self.assertEqual(pkm.احذف(name),0);self.assertFalse(pkm.مثبتة(name))
 def test_unknown_rejected(self):
  self.assertEqual(pkm.ثبت('../اسم'),1);self.assertFalse(pkm.مثبتة('../اسم'));self.assertEqual(pkm.معلومات('غير_موجودة'),1)
 def test_update_missing(self): self.assertEqual(pkm.حدث('مكتبة_الإحصاء'),1)
 def test_corruption_detected(self):
  self.assertEqual(pkm.ثبت('مكتبة_الإحصاء'),0);Path(pkm._مسار('مكتبة_الإحصاء')).write_text('اطبع("تغير")',encoding='utf-8');self.assertEqual(pkm.تحقق(),1)
 def test_failed_import_rolls_back(self):
  name='مكتبة_الإحصاء';self.assertEqual(pkm.ثبت(name),0);old=Path(pkm._مسار(name)).read_bytes();card=Path(pkm._مسار_بطاقة(name)).read_bytes()
  with patch.dict(pkm.NATIVE[name],{'المصدر':'إذا :'}):self.assertEqual(pkm.حدث(name),1)
  self.assertEqual(Path(pkm._مسار(name)).read_bytes(),old);self.assertEqual(Path(pkm._مسار_بطاقة(name)).read_bytes(),card)
 def test_distribution_names_versions(self):
  self.assertEqual(pkm.DISTRIBUTIONS['PIL'][0],'Pillow');self.assertEqual(pkm.DISTRIBUTIONS['sklearn'][0],'scikit-learn')
  self.assertEqual(pkm._الاعتماديات_جاهزة(['numpy','PIL','sklearn','pandas','matplotlib']),[])
 def test_pip_failure_is_reported(self):
  # fault injection to exercise rollback; not a claim of downloading from PyPI
  name='مكتبة_الصور'
  with patch.object(pkm,'_الاعتماديات_جاهزة',return_value=['PIL']),patch.object(pkm.subprocess,'run',return_value=subprocess.CompletedProcess([],1)):
   self.assertEqual(pkm.ثبت(name),1);self.assertFalse(pkm.مثبتة(name))
 def test_frozen_scientific_install_rejected(self):
  with patch.object(sys,'frozen',True,create=True),patch.object(pkm,'_الاعتماديات_جاهزة',return_value=['PIL']):self.assertEqual(pkm.ثبت('مكتبة_الصور'),1)
 def test_scientific_bridges_real_results(self):
  for name in ['مكتبة_المصفوفات','مكتبة_البيانات','مكتبة_الرسوم','مكتبة_الصور','مكتبة_التعلم']:self.assertEqual(pkm.ثبت(name),0)
  out=io.StringIO()
  image=Path(self.temp.name)/'صورة.png';chart=Path(self.temp.name)/'رسم.png'
  from PIL import Image
  Image.new('RGB',(12,8),(50,100,150)).save(image)
  code='''استورد نمباي باسم م
اجعل مصفوفة = م.أنشئ([١، ٢، ٣])
اطبع(م.مجموع(مصفوفة))
استورد pandas باسم ب
اجعل جدول = ب.أنشئ_جدول({"س": [١، ٢، ٣]})
اطبع(ب.مجموع_عمود(جدول، "س"))
استورد سكيت_ليرن باسم ت
اجعل نموذج = ت.انحدار_خطي()
نموذج.درّب([١، ٢، ٣]، [٢، ٤، ٦])
اطبع(نموذج.تنبأ([٤])[٠])
استورد matplotlib باسم ر
اجعل شكل = ر.خط([١، ٢]، [٣، ٤])
ر.احفظ(شكل، CHART)
استورد مكتبة_الصور باسم ص
اجعل صورة = ص.افتح(IMAGE)
اجعل مصغرة = ص.غيّر_الحجم(صورة، ٦، ٤)
اطبع(ص.حجم(مصغرة)[٠])
'''.replace('CHART',json.dumps(str(chart),ensure_ascii=False)).replace('IMAGE',json.dumps(str(image),ensure_ascii=False))
  with contextlib.redirect_stdout(out):مفسر().نفذ_مصدر(code)
  lines=out.getvalue().splitlines();self.assertEqual(lines[:2],['6.0','6.0']);self.assertAlmostEqual(float(lines[2]),8.0);self.assertEqual(lines[3],'6');self.assertTrue(chart.is_file());self.assertGreater(chart.stat().st_size,1000)

if __name__=='__main__':unittest.main(verbosity=2)
