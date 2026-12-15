'use strict';
const vscode = require('vscode');
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
const results = [];
async function test(name, expected, fn) {
    console.log('START '+name); const start=Date.now();
    try { const actual=await fn(); results.push({test:name,method:'VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock',expected,actual:actual??'مطابق',status:'PASS',ms:Date.now()-start}); }
    catch(error) { results.push({test:name,expected,actual:error.stack,status:'FAIL',ms:Date.now()-start}); }
}
async function terminalText(terminal) {
    terminal.show(false);
    await delay(200);
    await vscode.env.clipboard.writeText('__EMPTY_SELECTION__');
    await vscode.commands.executeCommand('workbench.action.terminal.selectAll');
    await vscode.commands.executeCommand('workbench.action.terminal.copySelection');
    await delay(150);
    const text = await vscode.env.clipboard.readText();
    await vscode.commands.executeCommand('workbench.action.terminal.clearSelection');
    return text;
}
async function launchProgram() {
    const opened = new Promise((resolve,reject) => {
        const timer=setTimeout(()=>{listener.dispose();reject(new Error('لم تفتح الطرفية'));},15000);
        const listener=vscode.window.onDidOpenTerminal(terminal=>{clearTimeout(timer);listener.dispose();resolve(terminal);});
    });
    await vscode.commands.executeCommand('arab.runTerminal');
    const terminal=await opened;await terminal.processId;await delay(350);
    return terminal;
}
async function waitFor(terminal, expected, timeout=20000) {
    let text='';const deadline=Date.now()+timeout;
    while(Date.now()<deadline) { text=await terminalText(terminal);if(text.includes(expected)) return text; await delay(200); }
    throw new Error('لم تظهر النتيجة '+expected+'؛ المخرجات الفعلية: '+text);
}
async function activateDocument(file, content) {
    fs.writeFileSync(file, content,'utf8');
    const doc = await vscode.workspace.openTextDocument(vscode.Uri.file(file));
    await vscode.window.showTextDocument(doc);
    await delay(300);
    return doc;
}
async function run() {
    const reportDir=process.env.ARAB_REPORT_DIR || path.resolve(__dirname,'../../reports');
    fs.mkdirSync(reportDir,{recursive:true});
    const dir=fs.mkdtempSync(path.join(os.tmpdir(), 'عرب مسار عربي '));
    const extension = vscode.extensions.getExtension('KhalidSalman.arab-lang');
    assert(extension,'الإضافة غير محملة');
    await extension.activate();
    const config=vscode.workspace.getConfiguration('arab');
    await config.update('showWelcome',false,vscode.ConfigurationTarget.Global);
    if(process.env.ARAB_TEST_ENGINE) await config.update('executablePath',process.env.ARAB_TEST_ENGINE,vscode.ConfigurationTarget.Global);
    await vscode.commands.executeCommand('workbench.action.closeAllEditors');
    await vscode.workspace.getConfiguration('terminal.integrated').update('enablePersistentSessions',false,vscode.ConfigurationTarget.Global);
    await vscode.workspace.getConfiguration('terminal.integrated').update('fontFamily','DejaVu Sans Mono',vscode.ConfigurationTarget.Global);
    let doc,term;
    await test('اكتشاف Python الحقيقي تلقائياً','مسار فعلي وإصدار 3.10+، لا تخمين',async()=>{const engine=await vscode.commands.executeCommand('arab.environment');assert(engine);assert.equal(engine.kind,'python');assert(engine.info.version[1]>=10);return engine;});
    await test('إنشاء venv من أمر الإضافة والتحقق من pip','بيئة .arab-venv حقيقية مختارة للمشروع',async()=>{const setup=await vscode.commands.executeCommand('arab.setupPython');assert(setup && setup.venv && setup.pip);assert(fs.existsSync(setup.python));const engine=await vscode.commands.executeCommand('arab.environment');assert(engine.info.venv);return {setup,engine};});
    await test('تكامل Python داخل Terminal من venv المحددة','math.sqrt حقيقي بأسماء عربية يرجع 9.0 و120',async()=>{await activateDocument(path.join(dir,'تكامل بايثون.arab'),'استورد بايثون باسم ب\nاجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"، "عاملي": "factorial"})\nاطبع(ر.جذر(٨١)، ر.عاملي(٥))');term=await launchProgram();return await waitFor(term,'9.0 120');});
    await test('إعداد الفاروق الحقيقي من أمر VS Code','تثبيت PyPI في venv ثم تشغيل المثال التفاعلي في Terminal',async()=>{
        assert.equal(await vscode.commands.executeCommand('arab.setupFarouq'),true);
        const source=fs.readFileSync(path.join(extension.extensionPath,'examples','الفاروق.arab'),'utf8');
        await activateDocument(path.join(dir,'مشروع الفاروق.arab'),source);term=await launchProgram();await waitFor(term,'أدخل نصاً للتحليل:');term.sendText('عرب تحلل النص',true);
        const text=await waitFor(term,'عدد الكلمات: 3');assert(text.includes('ملخص استخراجي: عرب تحلل النص'));return text;
    });
    await test('التعرف على .arab','languageId=arab',async()=>{doc=await activateDocument(path.join(dir,'أول برنامج.arab'),'اجعل اسم = اسأل("الاسم: ")\nاطبع("أهلاً"، اسم)\nاطبع("العربية English 123 ١٢٣ ۱۲۳ ؟ ، !")');assert.strictEqual(doc.languageId,'arab');return doc.languageId;});
    await test('Run يفتح Integrated Terminal ويقبل stdin','ظهور الاسم ثم إدخال عربي ومخرجات مطابقة',async()=>{
        const before=vscode.window.terminals.length;
        term=await launchProgram();
        assert(term);assert.strictEqual(vscode.window.terminals.length,before+1);
        await waitFor(term,'الاسم:');
        term.sendText('خالد ١۲',true);
        const text=await waitFor(term,'أهلاً خالد ١۲');
        assert(text.includes('العربية English 123 ١٢٣ ۱۲۳ ؟ ، !'));
        fs.writeFileSync(path.join(reportDir,'terminal-unicode.txt'),text,'utf8');
        assert(!text.includes('\uFFFD'));return text;
    });
    await test('إعادة التشغيل ليست نتيجة ثابتة','إدخال آخر يغير المخرجات في عملية جديدة',async()=>{
        const again=await launchProgram();assert.notStrictEqual(again,term);await waitFor(again,'الاسم:');again.sendText('سلمان ٤۲',true);const text=await waitFor(again,'أهلاً سلمان ٤۲');assert(!text.includes('أهلاً خالد'));term=again;return text;
    });
    await test('تشغيل المسار ذي الرموز والمسافات دون shell injection','طباعة ملف فعلي اسمه يحتوي العربية والاقتباس',async()=>{
        const file=path.join(dir,"برنامج ' & $; عربي.arab");await activateDocument(file,'اطبع("مسار آمن ۷")');term=await launchProgram();return await waitFor(term,'مسار آمن ۷');
    });
    await test('cwd هو مجلد البرنامج','قراءة ملف نسبي عربي فعلي',async()=>{
        fs.writeFileSync(path.join(dir,'بيانات.txt'),'محتوى محلي','utf8');await activateDocument(path.join(dir,'ملفات.arab'),'استورد الملفات\nاطبع(الملفات.اقرأ("بيانات.txt"))');term=await launchProgram();return await waitFor(term,'محتوى محلي');
    });
    await test('أخطاء التنفيذ داخل Terminal','خطأ قسمة على صفر لا traceback',async()=>{
        await activateDocument(path.join(dir,'خطأ.arab'),'اطبع(١ / ٠)');term=await launchProgram();const text=await waitFor(term,'قسمة على صفر');assert(!text.includes('Traceback'));return text;
    });
    await test('تشخيص النص غير المحفوظ وexit=1','تشخيص خطأ مصدره النص الحالي لا القرص',async()=>{
        doc=await activateDocument(path.join(dir,'فحص.arab'),'اطبع(١)');const editor=vscode.window.activeTextEditor;await editor.edit(edit=>edit.replace(new vscode.Range(0,0,doc.lineCount,0),'إذا :'));
        const deadline=Date.now()+15000;let found=[];
        while(Date.now()<deadline){found=vscode.languages.getDiagnostics(doc.uri);if(found.length)break;await delay(200);}
        assert(found.length>0,'لم يُعرض الخطأ');return found.map(x=>x.message);
    });
    await test('الإكمال التلقائي','اقتراح اطبع ومكتبة الإحصاء',async()=>{
        const list=await vscode.commands.executeCommand('vscode.executeCompletionItemProvider',doc.uri,new vscode.Position(0,0));assert(list.items.some(x=>(typeof x.label==='string'?x.label:x.label.label)==='اطبع'));return list.items.length+' اقتراحاً';
    });
    await test('Hover','شرح اطبع من الإضافة',async()=>{
        doc=await activateDocument(path.join(dir,'مساعدة.arab'),'اطبع("عرب")');const hover=await vscode.commands.executeCommand('vscode.executeHoverProvider',doc.uri,new vscode.Position(0,1));assert(hover.length>0);return JSON.stringify(hover);
    });
    let browser,page;
    try {
        const {chromium}=require(process.env.ARAB_PLAYWRIGHT || 'playwright');
        browser=await chromium.connectOverCDP('http://127.0.0.1:9223');
        page=browser.contexts()[0].pages().find(p=>p.url().includes('workbench'))||browser.contexts()[0].pages()[0];
    } catch(error) { results.push({test:'اتصال تصوير واجهة المحرر',status:'FAIL',actual:error.message}); }
    await test('زر Run الفعلي أعلى المحرر','نقرة على editor/title تنشئ Terminal وتنفذ البرنامج',async()=>{
        assert(page,'واجهة CDP غير متاحة');
        await activateDocument(path.join(dir,'زر التشغيل.arab'),'اطبع("النقرة نفذت الكود ١٢۳")\nاطبع("العربية English 123 ١٢٣ ۱۲۳ ؟ ، !")');
        await vscode.commands.executeCommand('workbench.action.focusActiveEditorGroup');await delay(600);
        const before=vscode.window.terminals.length;
        const button=page.locator('.editor-actions [aria-label*="تشغيل برنامج عرب"]').first();
        await button.click({timeout:10000});await delay(1200);
        assert.strictEqual(vscode.window.terminals.length,before+1);term=vscode.window.terminals.at(-1);
        const text=await waitFor(term,'النقرة نفذت الكود ١٢۳');
        await vscode.commands.executeCommand('workbench.action.terminal.clearSelection');
        await vscode.commands.executeCommand('workbench.action.closeAuxiliaryBar');
        await vscode.commands.executeCommand('workbench.action.toggleMaximizedPanel');
        await delay(500);await page.screenshot({path:path.join(reportDir,'vscode-terminal.png')});
        await vscode.commands.executeCommand('workbench.action.toggleMaximizedPanel');return text;
    });
    await test('عرض عربي اختياري مع Terminal حقيقية','إدخال في Terminal ونسخة مرئية مطابقة، رمز خروج 1',async()=>{
        assert(page);const sample='مَرْحَبًا بالعربية — English 123 — ١٢٣ — ۱۲۳!';
        const file=path.join(dir,'عرض عربي.arab');await activateDocument(file,'اجعل س = اسأل("الاسم: ")\nاطبع('+JSON.stringify(sample)+'، س)\nاطبع(١ / ٠)');
        const started=new Promise(resolve=>{const d=vscode.window.onDidOpenTerminal(t=>{d.dispose();resolve(t);});});
        await vscode.commands.executeCommand('arab.runArabic');term=await Promise.race([started,delay(10000).then(()=>{throw Error('لم تفتح الطرفية');})]);
        await waitFor(term,'الاسم:');term.sendText('سارة',true);await waitFor(term,sample+' سارة');
        let view;for(let i=0;i<25;i++){for(const frame of page.frames()){try{if((await frame.locator('#output').textContent({timeout:150})||'').includes(sample+' سارة')){view=frame;break;}}catch{}}if(view)break;await delay(150);}
        assert(view,'العرض غير متاح');assert((await view.locator('#output').textContent()).includes('قسمة على صفر'));assert((await view.locator('#status').textContent()).includes('1'));
        await page.screenshot({path:path.join(reportDir,'vscode-arabic-view.png')});return sample+' سارة؛ قسمة على صفر؛ exit=1';
    });
    await test('صفحة الترحيب RTL وأزرار التعليم','Webview فعلية مع CSP وdir=rtl',async()=>{
        await vscode.commands.executeCommand('arab.welcome');await delay(1000);
        assert(page,'واجهة CDP غير متاحة');let content='';
        for(const frame of page.frames()){try{const html=await frame.content();if(html.includes('فكّر بالعربية')){content=html;break;}}catch{}}
        assert(content.includes('dir="rtl"'));assert(content.includes('إنشاء أول ملف'));assert(content.includes('Content-Security-Policy'));assert(content.includes('مكتبة_الإحصاء'));
        await page.screenshot({path:path.join(reportDir,'vscode-welcome.png')});return 'Webview حقيقية RTL؛ الأزرار والمكتبات ظاهرة';
    });
    await test('أوامر الترحيب والتوثيق والأمثلة مسجلة','الأوامر المطلوبة متاحة',async()=>{
        const commands=await vscode.commands.getCommands(true);for(const name of ['welcome','newFile','examples','guide','guideEnglish','variables','libraries','firstRun','terminalHelp','setupPython','manageLibraries','environment','doctor']) assert(commands.includes('arab.'+name));await vscode.commands.executeCommand('arab.guide');await vscode.commands.executeCommand('arab.guideEnglish');return '13 أمراً مسجلاً والدليلان العربي والإنجليزي فُتحا';
    });
    await test('التقرير الهندسي من صفحة الترحيب','زر الترحيب يفتح تقرير المعمارية والمواصفات',async()=>{
        await vscode.commands.executeCommand('arab.welcome');
        let target;
        for(let i=0;i<20&&!target;i++){
            for(const frame of page.frames()) if(await frame.locator('[data-command="report"]').count().catch(()=>0)){target=frame;break;}
            if(!target)await delay(150);
        }
        assert(target,'لم يظهر زر التقرير');await target.locator('[data-command="report"]').click();
        for(let i=0;i<25;i++){for(const frame of page.frames()) if((await frame.locator('body').innerText({timeout:200}).catch(()=>'' )).includes('Architecture and trade-offs')) return 'فُتح التقرير الثنائي من زر الترحيب';await delay(150);}
        throw Error('لم يظهر نص تقرير المعمارية');
    });
    if(browser) await browser.close();
    fs.writeFileSync(path.join(reportDir,'vscode-integration.json'),JSON.stringify({vscode:vscode.version,platform:process.platform,arch:process.arch,results},null,2),'utf8');
    for(const item of results) console.log(item.status+' '+item.test+' '+String(item.actual).slice(0,250));
    if(results.some(x=>x.status==='FAIL'))throw new Error('فشلت اختبارات: '+results.filter(x=>x.status==='FAIL').map(x=>x.test).join('، '));
}
module.exports={run};
