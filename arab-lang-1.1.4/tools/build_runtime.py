#!/usr/bin/env python3
"""Platform-local CPython bundle. This does NOT create a Python-independent runtime."""
from pathlib import Path
import argparse, json, platform, shutil, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--work-dir',default=str(ROOT/'.build-runtime'));args=parser.parse_args()
 arch={'x86_64':'x64','AMD64':'x64','aarch64':'arm64','arm64':'arm64'}.get(platform.machine(),platform.machine())
 system={'Windows':'win32','Linux':'linux','Darwin':'darwin'}[platform.system()];target=ROOT/'runtime'/f'{system}-{arch}'
 work=Path(args.work_dir).resolve();work.mkdir(parents=True,exist_ok=True)
 command=[sys.executable,'-m','PyInstaller','--noconfirm','--clean','--onedir','--console','--name','arab',
 '--distpath',str(work/'dist'),'--workpath',str(work/'temp'),'--specpath',str(work),
 '--paths',str(ROOT),'--collect-submodules','arab.stdlib','--hidden-import','arab.pkm',
 '--hidden-import','packaging.specifiers','--exclude-module','numpy','--exclude-module','pandas',
 '--exclude-module','matplotlib','--exclude-module','PIL','--exclude-module','sklearn',
 '--exclude-module','tkinter','--exclude-module','readline',str(ROOT/'arab.py')]
 subprocess.run(command,cwd=ROOT,check=True)
 if target.exists():shutil.rmtree(target)
 target.parent.mkdir(exist_ok=True);shutil.copytree(work/'dist'/'arab',target)
 metadata={'version':'1.1.7-preview','platform':system,'arch':arch,'runtime':'CPython '+platform.python_version(),
 'pythonIndependent':False,'separatePythonInstallRequired':False,'buildSystem':platform.platform(),
 'glibc':platform.libc_ver(),'optionalScientificPackagesBundled':False}
 (target/'runtime.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding='utf-8')
 executable=target/('arab.exe' if system=='win32' else 'arab')
 subprocess.run([str(executable),'اعرض','الإصدار'],check=True)
 print(target)

if __name__=='__main__':main()
