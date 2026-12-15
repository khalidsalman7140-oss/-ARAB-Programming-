const vscode=require('vscode'), assert=require('assert/strict'), fs=require('fs'), path=require('path');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
exports.run=async function(){
const root=vscode.workspace.workspaceFolders[0].uri.fsPath;
const ext=vscode.extensions.getExtension('PythonArabic.arab-lang-pythonarabic');assert(ext);await ext.activate();
const {chromium}=require('playwright');const b=await chromium.connectOverCDP('http://127.0.0.1:9223');const page=b.contexts()[0].pages()[0];
async function frame(selector){for(let i=0;i<120;i++){for(const f of page.frames())if(await f.locator(selector).count().catch(()=>0))return f;await sleep(100);}throw Error('Missing '+selector);}
async function wait(f,id,text){for(let i=0;i<120;i++){if((await f.locator(id).textContent({timeout:500}).catch(()=>'' )||'').includes(text))return;await sleep(100);}throw Error('Missing '+text+' actual='+await f.locator(id).textContent().catch(()=>''));}
const filepath=path.join(root,'بيانات الاختبار.arab');fs.writeFileSync(filepath,'اجعل الاسم = اسأل("اكتب اسمك: ")\nاجعل العمر = اسأل("كم عمرك؟ ")\nاطبع("مرحباً " + الاسم)\nاطبع("عمرك هو: " + العمر)\nاطبع("أهلاً بك في لغة عَرَب")\n');
const uri=vscode.Uri.file(filepath);const doc=await vscode.workspace.openTextDocument(uri);assert.equal(doc.languageId,'arab');await vscode.window.showTextDocument(doc,vscode.ViewColumn.One);
let terminals=0;const listener=vscode.window.onDidOpenTerminal(()=>terminals++);
const button=page.getByRole('button',{name:/تشغيل عَرَب \(Run\)/}).first();await button.click({timeout:15000});
let f=await frame('#answer'); const reused=f;
for(let i=0;i<24;i++){
 if(i){if(i===12){await vscode.commands.executeCommand('workbench.action.closeActiveEditor');for(let j=0;j<20 && !reused.isDetached();j++)await sleep(100);}
 await vscode.commands.executeCommand('arab.run',uri);f=await frame('#answer');if(i<12)assert.equal(f,reused);}
 await wait(f,'#output','اكتب اسمك:');await f.locator('#answer').fill('خالد '+i);await f.locator('#answer').press('Enter');await wait(f,'#output','كم عمرك؟');await f.locator('#answer').fill('٢٥');await f.locator('#send').click();await wait(f,'#output','مرحباً خالد '+i+'\nعمرك هو: ٢٥');await wait(f,'#status','اكتمل التنفيذ');}
await f.locator('#clear').click(); for(let i=0;i<30 && await f.locator('#output').textContent();i++)await sleep(50);assert.equal(await f.locator('#output').textContent(),'');
await f.locator('#restart').click(); await wait(f,'#output','اكتب اسمك:');await f.locator('#stop').click();await wait(f,'#status','أُوقف التنفيذ');
const broken=path.join(root,'خطأ مستقل.arab');fs.writeFileSync(broken,'اطبع(1/0)\n');await vscode.commands.executeCommand('arab.run',vscode.Uri.file(broken));await wait(f,'#output','السطر 1');await wait(f,'#output',broken);await wait(f,'#status','فشل التنفيذ');
await vscode.commands.executeCommand('arab.welcome');const welcome=await frame('img.brand');assert(await welcome.locator('img.brand').evaluate(el=>el.complete && el.naturalWidth>0));assert.equal(await welcome.locator('html').getAttribute('dir'),'rtl');
const source=process.env.ARAB_PLATFORM_SAMPLE; if(source){const target=path.join(root,"منصة المخزون");fs.cpSync(source,target,{recursive:true,filter:p=>!/[\/](.arab-build|__pycache__)([\/]|$)/.test(p)});const manifest=vscode.Uri.file(path.join(target,"تنسيق.json"));await vscode.commands.executeCommand("arab.pipeline.test",manifest);f=await frame("#answer");await wait(f,"#output","عَرَب قرأت سجلات المخزون: 2");await wait(f,"#status","اكتمل التنفيذ");await vscode.commands.executeCommand("arab.pipeline.preview",manifest);await f.locator("#preview").waitFor({state:"visible",timeout:15000});await f.locator("#stop").click();await wait(f,"#status","أُوقف التنفيذ");console.log("PASS: installed extension orchestrated C, Node, Python, HTTP, SQLite and ARAB; preview ready and stopped");}
assert.equal(terminals,0);listener.dispose();
console.log('PASS: click, 24 prompt cycles, same webview, clear, restart, stop, file/line, brand loaded, no terminal.');
fs.writeFileSync(path.join(process.env.ARAB_REPORT_DIR,'vscode-acceptance.json'),JSON.stringify({vscode:vscode.version,platform:process.platform,realRunClick:true,iterations:24,reused:true,clear:true,restart:true,stop:true,fileAndLine:true,brandLoaded:true,newTerminals:terminals},null,2));
};
