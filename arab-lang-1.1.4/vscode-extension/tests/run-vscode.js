'use strict';
const path=require('path');
const fs=require('fs');
const os=require('os');
async function main(){
 const {runTests}=require('@vscode/test-electron');
 await runTests({
  vscodeExecutablePath:process.env.VSCODE_EXECUTABLE || undefined,
  extensionDevelopmentPath:process.env.ARAB_INSTALLED_EXTENSION || path.resolve(__dirname,'..'),
  extensionTestsPath:path.resolve(__dirname,process.env.ARAB_TEST_SUITE || 'integration.js'),
  launchArgs:['--no-sandbox','--disable-gpu','--disable-workspace-trust','--skip-welcome','--skip-release-notes','--remote-debugging-port=9223','--password-store=basic','--user-data-dir='+fs.mkdtempSync(path.join(os.tmpdir(),'arab-vscode-profile-')),fs.mkdtempSync(path.join(os.tmpdir(),'arab-workspace-'))],
  extensionTestsEnv:{...process.env,ARAB_REPORT_DIR:process.env.ARAB_REPORT_DIR||path.resolve(__dirname,'../../reports')}
 });
}
main().catch(error=>{console.error(error);process.exit(1);});
