#!/usr/bin/env python3
"""Copy the existing current engine into VSIX; never select historical executables."""
from pathlib import Path
import shutil,packaging
ROOT=Path(__file__).resolve().parents[1];EXT=ROOT/'vscode-extension'
for name in ('engine-source','runtime'):
 target=EXT/name
 if target.exists():shutil.rmtree(target)
(EXT/'engine-source').mkdir()
shutil.copy2(ROOT/'arab.py',EXT/'engine-source/arab.py')
shutil.copytree(ROOT/'arab',EXT/'engine-source/arab',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
shutil.copytree(Path(packaging.__file__).parent,EXT/'engine-source/packaging',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
if (ROOT/'runtime').exists():shutil.copytree(ROOT/'runtime',EXT/'runtime')
if (ROOT/'licenses').exists():shutil.copytree(ROOT/'licenses',EXT/'licenses',dirs_exist_ok=True)
if (ROOT/'THIRD_PARTY_NOTICES.md').exists():shutil.copy2(ROOT/'THIRD_PARTY_NOTICES.md',EXT/'THIRD_PARTY_NOTICES.md')
print('تم نسخ المصدر والمحرك الحاليين. لا تنس مراجعة منصة runtime وتراخيصها وإعادة الاختبارات.')
