'use strict';
const vscode = require('vscode');
const path = require('path');
const fs = require('fs');
const os = require('os');
const { resolvePython, probe } = require('./engine-resolution');
let cache, cacheKey, status;
const root = __dirname;
function workspaceRoot(uri=vscode.window.activeTextEditor?.document.uri) {
    return (uri && vscode.workspace.getWorkspaceFolder(uri)?.uri.fsPath) || (vscode.workspace.workspaceFolders?.length===1 ? vscode.workspace.workspaceFolders[0].uri.fsPath : undefined);
}
function environmentOptions(uri) {
    const config = vscode.workspace.getConfiguration('arab',uri);
    return { configured: config.get('pythonPath', ''), selected: vscode.workspace.getConfiguration('python',uri).get('defaultInterpreterPath', ''), workspace: workspaceRoot(uri) };
}
async function resolveEngine(uri=vscode.window.activeTextEditor?.document.uri) {
    if (!vscode.workspace.isTrusted) throw new Error('يلزم الوثوق بمجلد المشروع قبل تشغيل أي كود.');
    const config = vscode.workspace.getConfiguration('arab',uri);
    const exe = config.get('executablePath', '');
    const customSource = config.get('enginePath', '');
    const mode = config.get('runtimeMode', 'auto');
    const options = environmentOptions(uri);
    const key = JSON.stringify([exe, customSource, mode, options]);
    if (cache && cacheKey === key) return cache;
    if (exe) {
        if (!path.isAbsolute(exe) || !fs.existsSync(exe)) throw new Error('arab.executablePath غير موجود أو ليس مساراً مطلقاً.');
        return { executable: exe, args: [], cwd: path.dirname(exe), kind: 'custom', env: {} };
    }
    const entry = customSource || path.join(root, 'engine-source', 'arab.py');
    if (!fs.existsSync(entry)) throw new Error('ملف المحرك غير موجود: ' + entry);
    let result;
    if (mode !== 'bundled' || options.configured || customSource) {
        const python = await resolvePython(options);
        if (python) result = { executable: python.executable, args: ['-X', 'utf8', '-u', entry], cwd: path.dirname(entry), kind: 'python', info: python.info, env: {} };
        else if (mode === 'python' || options.configured || customSource) throw new Error('لم يوجد Python 3.10+ صالح. استخدم أمر «عرب: إعداد بيئة Python» أو صحح arab.pythonPath.');
    }
    if (!result) {
        const folder = path.join(root, 'runtime', `${process.platform}-${process.arch}`);
        const bundled = path.join(folder, process.platform === 'win32' ? 'arab.exe' : 'arab');
        if (fs.existsSync(bundled) && fs.existsSync(path.join(folder, 'runtime.json'))) result = { executable: bundled, args: [], cwd: folder, kind: 'bundled', env: {} };
    }
    if (!result) throw new Error('لا Python 3.10+ ولا حزمة تنفيذية مناسبة لهذا النظام. ثبّت Python من python.org ثم أعد المحاولة.');
    cacheKey = key; cache = result;
    if (status) { status.text = result.kind === 'python' ? `$(symbol-key) عرب · Python ${result.info.version.join('.')}` : '$(package) عرب · محرك مضمّن'; status.tooltip = result.executable; }
    return result;
}
function invalidate() { cache = undefined; cacheKey = undefined; }
async function taskProcess(name, executable, args, cwd, wait = false) {
    const task = new vscode.Task({type:'arab', action:name, invocation:require('crypto').randomUUID()}, vscode.TaskScope.Global, name, 'ARAB', new vscode.ProcessExecution(executable, args, {cwd,env:{PYTHONUTF8:'1',PYTHONIOENCODING:'utf-8',PYTHONUNBUFFERED:'1'}}));
    task.presentationOptions={reveal:vscode.TaskRevealKind.Always,focus:true,panel:vscode.TaskPanelKind.New,echo:true,close:false,showReuseMessage:false};
    if (!wait) return vscode.tasks.executeTask(task);
    let processListener, endListener, timer;
    const matches = event => event.execution.task.definition.invocation === task.definition.invocation;
    const completion = new Promise((resolve,reject)=>{
        processListener=vscode.tasks.onDidEndTaskProcess(event=>{if(matches(event)){event.exitCode===0?resolve(event.execution):reject(new Error('فشلت المهمة برمز '+event.exitCode+'؛ راجع Terminal.'));}});
        endListener=vscode.tasks.onDidEndTask(event=>{if(matches(event))reject(new Error('انتهت المهمة دون رمز خروج؛ راجع Terminal.'));});
        timer=setTimeout(()=>reject(new Error('انتهت مهلة التحقق؛ راجع Terminal.')),180000);
    });
    try { return await Promise.all([vscode.tasks.executeTask(task),completion]).then(([,execution])=>execution); }
    finally {clearTimeout(timer);processListener.dispose();endListener.dispose();}
}
async function setupFarouq() {
    let engine=await resolveEngine();
    if(engine.kind!=='python' || !engine.info.venv || !engine.info.pip){await setupPython();engine=await resolveEngine();}
    if(engine.kind!=='python' || !engine.info.venv || !engine.info.pip) throw new Error('يلزم Python افتراضي يحوي pip؛ راجع إعداد المحرك المخصص.');
    const cwd=workspaceRoot()||os.homedir();
    await taskProcess('تثبيت الفاروق • عرب',engine.executable,[...engine.args,'ثبت','مكتبة','مكتبة_الفاروق'],cwd,true);
    vscode.window.showInformationMessage('عرب × الفاروق: اكتمل تثبيت المكتبة المحلية. افتح مثال الفاروق من قائمة الأمثلة.');
    return true;
}
async function setupPython() {
    if (!vscode.workspace.isTrusted) throw new Error('يلزم الوثوق بالمشروع أولاً.');
    const uri=vscode.window.activeTextEditor?.document.uri;
    const scope=uri && vscode.workspace.getWorkspaceFolder(uri)?.uri;
    const options=environmentOptions(scope);
    const base = await resolvePython({...options,strictConfigured:false});
    if (!base) { await vscode.env.openExternal(vscode.Uri.parse('https://www.python.org/downloads/')); throw new Error('ثبّت Python 3.10+ من الموقع الرسمي، ثم أعد أمر الإعداد.'); }
    const folder=workspaceRoot() || path.join(os.homedir(),'.عرب','projects');
    const destination=path.join(folder,'.arab-venv');
    const python=path.join(destination,process.platform==='win32'?'Scripts/python.exe':'bin/python');
    if (fs.existsSync(destination) && !fs.existsSync(python)) throw new Error('مجلد .arab-venv موجود لكنه غير صالح؛ انقله أو أصلحه أولاً.');
    if (!fs.existsSync(python)) {
        fs.mkdirSync(folder,{recursive:true});
        await taskProcess('إعداد بيئة Python لعرب',base.executable,['-m','venv',destination],folder,true);
    }
    const info=await probe(python);
    if (!info || !info.info.venv || !info.info.pip) throw new Error('فشل التحقق من venv/pip؛ راجع Terminal. في Linux قد يلزم python3-venv.');
    const target=scope?vscode.ConfigurationTarget.WorkspaceFolder:workspaceRoot()?vscode.ConfigurationTarget.Workspace:vscode.ConfigurationTarget.Global;
    const config=vscode.workspace.getConfiguration('arab',scope);
    await config.update('pythonPath',python,target);
    await config.update('runtimeMode','python',target);
    invalidate(); await resolveEngine(scope);
    vscode.window.showInformationMessage('تم إنشاء بيئة Python والتحقق منها. تستطيع الآن تشغيل عرب وإدارة مكتباتها.');
    return {python,venv:true,pip:true};
}
async function manageLibraries() {
    if (!vscode.workspace.isTrusted) throw new Error('يلزم الوثوق بالمشروع.');
    const selected=await vscode.window.showQuickPick([
        {label:'مكتبة_الفاروق',description:'AlFarouqAI 0.3.0a2: تحليل محلي؛ يتطلب تثبيتاً صريحاً'},
        {label:'مكتبة_الإحصاء',description:'مكتوبة بعرب؛ مجموع ومتوسط؛ بلا اعتماديات خارجية'},
        {label:'مكتبة_المصفوفات',description:'NumPy: مصفوفات ومتوسط وجبر خطي'},
        {label:'مكتبة_البيانات',description:'Pandas: جداول وCSV وتجميع'},
        {label:'مكتبة_الرسوم',description:'Matplotlib: رسوم PNG، لا نافذة تفاعلية'},
        {label:'مكتبة_الصور',description:'Pillow: فتح الصور وتعديلها وحفظها'},
        {label:'مكتبة_التعلم',description:'scikit-learn: انحدار خطي، لا ذكاء عام'},
        {label:'مكتبة_الحساب_العلمي',description:'SciPy: تكامل شبه منحرف ومسافات'},
        {label:'مكتبة_طلبات_الويب',description:'Requests: GET/POST وJSON؛ استخدم وجهات موثوقة'}
    ],{title:'مكتبات عرب — راجع الوظيفة والمتطلبات قبل التثبيت'});
    if (!selected) return;
    const action=await vscode.window.showQuickPick([{label:'معلومات',detail:'عرض المتطلبات دون تثبيت'},{label:'ثبت',detail:'يُنزّل اعتماديات عند غيابها؛ يلزم إنترنت وصلاحيات كتابة'},{label:'حدث',detail:'تحديث الغلاف ضمن السجل المضمّن'},{label:'احذف',detail:'حذف غلاف عرب فقط؛ لا حذف اعتماديات مشتركة'}],{title:selected.label});
    if (!action) return;
    let engine=await resolveEngine();
    if (['ثبت','حدث'].includes(action.label) && selected.label!=='مكتبة_الإحصاء' && (engine.kind!=='python' || !engine.info.venv)) throw new Error('أنشئ بيئة افتراضية من أمر إعداد Python قبل تثبيت مكتبة علمية.');
    const task=await taskProcess(`${action.label} ${selected.label}`,engine.executable,[...engine.args,action.label,'مكتبة',selected.label],workspaceRoot()||os.homedir());
    return task;
}
function register(context) {
    status=vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right,10);status.text='$(symbol-key) عرب';status.command='arab.environment';status.show();context.subscriptions.push(status);
    const commands={setupPython,setupFarouq,manageLibraries,environment:async()=>{const engine=await resolveEngine();const message=engine.kind==='python'?`Python ${engine.info.version.join('.')} | venv=${engine.info.venv} | pip=${engine.info.pip}\n${engine.executable}`:`محرك ${engine.kind}: ${engine.executable}`;vscode.window.showInformationMessage(message);return engine;},doctor:async()=>{const engine=await resolveEngine();return taskProcess('فحص بيئة عرب',engine.executable,[...engine.args,'بيئة'],workspaceRoot()||os.homedir());}};
    for(const [name,fn] of Object.entries(commands))context.subscriptions.push(vscode.commands.registerCommand('arab.'+name,async()=>{try{return await fn();}catch(error){vscode.window.showErrorMessage(error.message,'دليل الإعداد').then(choice=>{if(choice)vscode.commands.executeCommand('arab.guide');});return null;}}));
    context.subscriptions.push(vscode.workspace.onDidChangeConfiguration(event=>{if(event.affectsConfiguration('arab')||event.affectsConfiguration('python.defaultInterpreterPath'))invalidate();}));
}
module.exports={register,resolveEngine,invalidate};
