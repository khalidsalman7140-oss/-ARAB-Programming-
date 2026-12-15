'use strict';
const test=require('node:test');const assert=require('node:assert/strict');const fs=require('fs');const os=require('os');const path=require('path');const {execFileSync}=require('child_process');
const {probe,resolvePython,fromDirectory}=require('../engine-resolution');
test('real Python version and path are probed, not assumed',async()=>{const actual=await resolvePython();assert(actual);assert.equal(actual.info.version[0],3);assert(actual.info.version[1]>=10);assert(fs.existsSync(actual.executable));});
test('bad configured interpreter fails instead of silently choosing a different runtime',async()=>{assert.equal(await resolvePython({configured:path.join(os.tmpdir(),'arab-missing-interpreter-no-file')}),null);});
test('command arguments cannot be injected via pythonPath',async()=>{assert.equal(await probe('python3 -c "print(1)"'),null);});
test('workspace virtualenv is found and actually executed',async()=>{const root=fs.mkdtempSync(path.join(os.tmpdir(),'arab-venv-resolution-'));const base=await resolvePython();execFileSync(base.executable,['-m','venv',path.join(root,'.arab-venv')]);try{const actual=await resolvePython({workspace:root});assert(actual.info.venv);assert(actual.executable.includes('.arab-venv'));}finally{fs.rmSync(root,{recursive:true,force:true});}});
test('directory-to-interpreter path is platform-specific',()=>{assert.equal(fromDirectory(os.tmpdir(),'win32'),path.join(os.tmpdir(),'Scripts/python.exe'));});
