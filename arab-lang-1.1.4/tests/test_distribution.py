# -*- coding: utf-8 -*-
import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class DistributionTests(unittest.TestCase):
 def test_linux_install_run_upgrade_uninstall(self):
  if sys.platform!='linux': self.skipTest('Linux installation only')
  with tempfile.TemporaryDirectory(prefix='تثبيت عرب ') as d:
   home=Path(d);dest=home/'تطبيق عرب';links=home/'أوامر';pkgs=home/'مكتبات'
   env={**os.environ,'HOME':str(home),'ARAB_INSTALL_DIR':str(dest),'ARAB_BIN_DIR':str(links),'ARAB_HOME':str(pkgs)}
   def run(args,expected=0,input=''):
    p=subprocess.run(args,env=env,capture_output=True,text=True,encoding='utf-8',input=input,timeout=60)
    self.assertEqual(p.returncode,expected,p.stdout+p.stderr);return p
   run(['bash',str(ROOT/'install/install.sh')]);self.assertTrue((dest/'.arab-installed').is_file())
   self.assertIn('1.1.7-preview',run([str(links/'arab'),'اعرض','الإصدار']).stdout)
   p=run([str(links/'arab'),'شغل',str(ROOT/'examples/برنامج_شامل.arab')],input='خالد\n٥\n');self.assertIn('المجموع: 15',p.stdout)
   run([str(links/'عرب'),'ثبت','مكتبة','مكتبة_الإحصاء']);self.assertTrue(pkgs.is_dir())
   run(['bash',str(ROOT/'install/install.sh')]);self.assertTrue(Path(str(dest)+'.previous').is_dir())
   run(['bash',str(ROOT/'install/install.sh')],expected=1)
   run(['bash',str(ROOT/'install/uninstall.sh')]);self.assertFalse(dest.exists());self.assertFalse((links/'arab').exists());self.assertTrue(pkgs.exists());self.assertTrue(Path(str(dest)+'.previous').exists())
 @unittest.skipUnless(sys.platform == 'linux', 'Linux shell installer test')
 def test_installer_does_not_replace_other_command(self):
  with tempfile.TemporaryDirectory() as d:
   links=Path(d)/'bin';links.mkdir();(links/'arab').write_text('private',encoding='utf-8')
   env={**os.environ,'ARAB_INSTALL_DIR':str(Path(d)/'dest'),'ARAB_BIN_DIR':str(links)}
   p=subprocess.run(['bash',str(ROOT/'install/install.sh')],env=env,capture_output=True)
   self.assertNotEqual(p.returncode,0);self.assertEqual((links/'arab').read_text(),'private');self.assertFalse((Path(d)/'dest').exists())
 @unittest.skipUnless(sys.platform == 'linux', 'Linux shell installer test')
 def test_installer_inside_source_rejected(self):
  env={**os.environ,'ARAB_INSTALL_DIR':str(ROOT/'bad-install'),'ARAB_BIN_DIR':str(Path(tempfile.gettempdir())/'arab-test-noninstalled-bin')}
  p=subprocess.run(['bash',str(ROOT/'install/install.sh')],env=env,capture_output=True)
  self.assertNotEqual(p.returncode,0);self.assertFalse((ROOT/'bad-install').exists())
 def test_frozen_without_python_path(self):
  runtime=ROOT/'runtime/linux-x64/arab'
  if sys.platform != 'linux':self.skipTest('Linux runtime isolation test')
  if not runtime.exists():self.skipTest('Linux bundle not built')
  with tempfile.TemporaryDirectory() as d:
   env={'PATH':'/not-present','HOME':d,'ARAB_HOME':str(Path(d)/'packages'),'LANG':'C'}
   for args in [('اعرض','الإصدار'),('ثبت','مكتبة','مكتبة_الإحصاء'),('شغل',str(ROOT/'examples/مكتبة_الإحصاء.arab'))]:
    p=subprocess.run([str(runtime),*args],env=env,capture_output=True,text=True,encoding='utf-8')
    self.assertEqual(p.returncode,0,p.stderr)
   self.assertEqual(p.stdout,'6\n5.0\n')
 def test_all_json_files(self):
  count=0
  for p in ROOT.rglob('*.json'):
   if any(x in p.parts for x in ('node_modules','.git','.vscode-test','reports','backups','.test-vscode-user')):continue
   json.loads(p.read_text(encoding='utf-8-sig'));count+=1
  self.assertGreater(count,4)
if __name__=='__main__':unittest.main(verbosity=2)
