#!/usr/bin/env python3
"""Validate concrete preview assets, never promote unresolved acceptance gates to PASS."""
from pathlib import Path
import hashlib,json,re,struct,sys
ROOT=Path(__file__).resolve().parents[1];EXT=ROOT/'vscode-extension'
package=json.loads((EXT/'package.json').read_text())
assert package['name']=='arab-lang' and package['publisher']=='KhalidSalman'
assert package['version']=='1.1.4' and package.get('preview') is True
assert '1.1.4-preview' in (ROOT/'arab/cli.py').read_text()
commands={x['command'] for x in package['contributes']['commands']}
for name in ['run','welcome','setupPython','manageLibraries','environment','doctor','guide','guideEnglish']:
 assert 'arab.'+name in commands,name
for walkthrough in package['contributes']['walkthroughs']:
 for step in walkthrough['steps']:
  for command in re.findall(r'command:([\w.]+)',step['description']):assert command in commands,command
for relative in ['extension.js','environment.js','engine-resolution.js','welcome.js','media/welcome.html','engine-source/arab.py','docs/GUIDE_AR.md','docs/GUIDE_EN.md','docs/PUBLISH_AR_EN.md','icons/arab.png','README.md']:
 assert (EXT/relative).is_file(),relative
png=(EXT/package['icon']).read_bytes();assert png[:8]==b'\x89PNG\r\n\x1a\n';width,height=struct.unpack('>II',png[16:24]);assert width>=128 and height>=128
for file in (ROOT/'arab').rglob('*.py'):
 relative=file.relative_to(ROOT/'arab');assert file.read_bytes()==(EXT/'engine-source/arab'/relative).read_bytes(),relative
assert (ROOT/'LICENSE').read_bytes()==(EXT/'LICENSE').read_bytes(),'license mismatch'
report=ROOT/'reports/unit-tests.json'
if report.exists():
 data=json.loads(report.read_text());assert data['failures']==0 and data['errors']==0,data
print(json.dumps({'manifest':'PASS','version':package['version'],'icon':[width,height],'commands':len(commands),'source_sync':'PASS','production_ready':False,'limits':['CPython dependency','Arabic Terminal shaping/RTL','Windows local acceptance not executed','No live publication']},ensure_ascii=False,indent=2))
