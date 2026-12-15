
// ARAB — لغة البرمجة العربية
// تشغيل البرامج وفحص الأخطاء والإكمال التلقائي داخل VS Code

'use strict';

const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');
const { TextDecoder } = require('util');

const LANGUAGE_ID = 'arab';
const SUPPORTED_EXTENSIONS = ['.يمن', '.arab', '.خالد'];

const KEYWORDS = [
    'اطبع', 'اسأل', 'إذا', 'كان', 'وإلا', 'طالما', 'لكل', 'في',
    'دالة', 'أرجع', 'صنف', 'استورد', 'من', 'صحيح', 'خطأ', 'فارغ',
    'توقف', 'تابع', 'حاول', 'التقط', 'و', 'أو', 'ليس', 'أس',
    'اجعل', 'كرر', 'مرات', 'باسم', 'مكتبة', 'طول', 'نوع', 'مدى',
    'قائمة', 'نص', 'عدد', 'فرز'
];

const LIBRARIES = [
    'الرياضيات', 'الملفات', 'قواعد_البيانات', 'الواجهات',
    'الشبكات', 'النصوص', 'الزمن', 'العشوائية',
    'بايثون', 'مكتبة_المصفوفات', 'مكتبة_البيانات',
    'مكتبة_الرسوم', 'مكتبة_الصور', 'مكتبة_التعلم', 'مكتبة_الإحصاء', 'مكتبة_الحساب_العلمي', 'مكتبة_طلبات_الويب', 'مكتبة_الفاروق'
];

let output;
let diagnostics;
let activeProcesses = new Set();
let diagnosticTimers = new Map();
let diagnosticVersions = new Map();

// فك ترميز مخرجات المحرك مع الحفاظ على النص العربي.
function decodeProcessOutput(value) {
    if (value === null || value === undefined) {
        return '';
    }

    if (typeof value === 'string') {
        return value;
    }

    if (!Buffer.isBuffer(value)) {
        return String(value);
    }

    if (value.length === 0) {
        return '';
    }

    return new TextDecoder('utf-8', { fatal: true }).decode(value);
}

function isArabFile(document) {
    if (!document || document.isUntitled) {
        return false;
    }

    return SUPPORTED_EXTENSIONS.includes(
        path.extname(document.fileName).normalize('NFC').toLowerCase()
    );
}

function getExtensionRoot() {
    return __dirname;
}

async function getEngine(uri) { return require('./environment').resolveEngine(uri); }

async function executeEngine(argumentsList, filePath, sourceText, uri) {
    const engine = await getEngine(uri);
    return new Promise((resolve, reject) => {

        if (!engine) {
            reject(
                new Error(
                    'لم يتم العثور على محرك لغة عرب داخل الإضافة. ' +
                    'يرجى التحقق من وجود المحرك المضمّن.'
                )
            );
            return;
        }

        let child;

        try {
            child = execFile(
                engine.executable,
                [
                    ...engine.args,
                    ...argumentsList,
                    filePath
                ],
                {
                    cwd: filePath === '-' ? engine.cwd : path.dirname(filePath),

                    // استقبال البيانات الخام لمنع تلف العربية.
                    encoding: 'buffer',

                    windowsHide: true,
                    maxBuffer: 20 * 1024 * 1024,
                    timeout: 15000,

                    env: {
                        ...process.env,
                        PYTHONUNBUFFERED: '1',
                        PYTHONUTF8: '1',
                        PYTHONIOENCODING: 'utf-8'
                    }
                },
                (error, stdout, stderr) => {
                    if (child) {
                        activeProcesses.delete(child);
                    }

                    let result;
                    try { result = {stdout: decodeProcessOutput(stdout), stderr: decodeProcessOutput(stderr)}; }
                    catch (error) { reject(new Error('رد المحرك ليس UTF-8 صالحاً: '+error.message)); return; }

                    if (error && !(error.code === 1 && result.stdout.trim().startsWith('{'))) {
                        error.stdout = result.stdout;
                        error.stderr = result.stderr;

                        reject(error);
                        return;
                    }

                    resolve(result);
                }
            );

            activeProcesses.add(child);
            child.stdin.on('error', () => {});
            child.stdin.end(sourceText === undefined ? undefined : sourceText, 'utf8');

        } catch (error) {
            reject(error);
        }
    });
}

function showError(message) {
    vscode.window.showErrorMessage(message);
}

function showWarning(message) {
    vscode.window.showWarningMessage(message);
}

function writeOutput(message) {
    if (output) {
        output.appendLine(String(message));
    }
}

function getDiagnosticPosition(error, document) {
    const lineNumber = Math.max(
        1,
        Number(error.سطر || error.line || 1)
    );

    const columnNumber = Math.max(
        1,
        Number(error.عمود || error.column || 1)
    );

    const line = Math.min(
        lineNumber - 1,
        Math.max(0, document.lineCount - 1)
    );

    const lineLength = document.lineAt(line).text.length;

    const column = Math.min(
        columnNumber - 1,
        lineLength
    );

    return {
        line,
        column,
        endColumn: Math.min(column + 1, lineLength)
    };
}

function createDiagnostic(item, document, severity) {
    const position = getDiagnosticPosition(item, document);

    const range = new vscode.Range(
        position.line,
        position.column,
        position.line,
        position.endColumn
    );

    const message =
        item.رسالة ||
        item.الرسالة ||
        item.message ||
        'لم يتم تحديد وصف الخطأ.';

    const diagnostic = new vscode.Diagnostic(
        range,
        String(message),
        severity
    );

    diagnostic.source = 'لغة عرب';

    return diagnostic;
}

async function checkDocument(document) {
    if (!vscode.workspace.isTrusted) return false;
    if (!isArabFile(document)) {
        return;
    }

    const version = document.version;

    diagnosticVersions.set(
        document.uri.toString(),
        version
    );

    try {
        const result = await executeEngine(
            ['افحص'],
            '-',
            document.getText(), document.uri
        );

        if (
            document.isClosed ||
            document.version !== version ||
            diagnosticVersions.get(
                document.uri.toString()
            ) !== version
        ) {
            return false;
        }

        const text = result.stdout.trim();

        if (!text) {
            diagnostics.delete(document.uri);

            if (result.stderr.trim()) {
                writeOutput(
                    `تعذر فحص الملف: ${result.stderr.trim()}`
                );
            }

            return;
        }

        let report;

        try {
            report = JSON.parse(text);
        } catch (_) {
            diagnostics.delete(document.uri);

            writeOutput(
                `نتيجة الفحص غير مفهومة في الملف: ${path.basename(document.fileName)}`
            );

            writeOutput(text);

            if (result.stderr) {
                writeOutput(result.stderr);
            }

            return;
        }

        const errors = Array.isArray(report.أخطاء)
            ? report.أخطاء
            : Array.isArray(report.errors)
                ? report.errors
                : [];

        const warnings = Array.isArray(report.تحذيرات)
            ? report.تحذيرات
            : Array.isArray(report.warnings)
                ? report.warnings
                : [];

        const items = [];

        for (const error of errors) {
            items.push(
                createDiagnostic(
                    error,
                    document,
                    vscode.DiagnosticSeverity.Error
                )
            );
        }

        for (const warning of warnings) {
            items.push(
                createDiagnostic(
                    warning,
                    document,
                    vscode.DiagnosticSeverity.Warning
                )
            );
        }

        diagnostics.set(document.uri, items);

        if (errors.length > 0) {
            writeOutput(
                `نتيجة الفحص: ${errors.length} خطأ في ${path.basename(document.fileName)}`
            );
        } else if (warnings.length > 0) {
            writeOutput(
                `نتيجة الفحص: لا توجد أخطاء، ويوجد ${warnings.length} تحذير.`
            );
        }
        return true;

    } catch (error) {
        if (
            !document.isClosed &&
            diagnosticVersions.get(
                document.uri.toString()
            ) === version
        ) {
            diagnostics.delete(document.uri);

            writeOutput(
                `تعذر فحص الملف ${path.basename(document.fileName)}: ${error.message}`
            );
        }
        return false;
    }
}

function scheduleCheck(document) {
    if (!isArabFile(document)) {
        return;
    }

    const key = document.uri.toString();

    const oldTimer = diagnosticTimers.get(key);

    if (oldTimer) {
        clearTimeout(oldTimer);
    }

    const timer = setTimeout(() => {
        diagnosticTimers.delete(key);
        checkDocument(document);
    }, 500);

    diagnosticTimers.set(key, timer);
}

let runCounter = 0;
async function run(uri, inTerminal = false) {
    if (!vscode.workspace.isTrusted) {
        showWarning('التشغيل متاح في مساحة عمل موثوقة فقط.');
        return;
    }
    let document = uri instanceof vscode.Uri ? await vscode.workspace.openTextDocument(uri) : vscode.window.activeTextEditor?.document;
    if (!document) { showWarning('افتح ملف .arab أولاً.'); return; }
    if (document.isUntitled || document.isDirty) {
        if (!(await document.save())) { showWarning('لم يُحفظ الملف؛ أُلغي التشغيل.'); return; }
        if(document.isUntitled) document = vscode.window.activeTextEditor?.document || document;
    }
    if (!isArabFile(document)) { showWarning('احفظ البرنامج بامتداد .arab.'); return; }
    let engine;
    try { engine = await getEngine(document.uri); } catch (error) { showError(error.message); return; }
    if (!engine) { showError('تعذر العثور على المحرك. افتح دليل التثبيت من صفحة الترحيب.'); return; }
    const file = document.fileName;
    if (!inTerminal) return require('./run-view').run(engine,file,()=>run(document.uri));
    const execution = new vscode.ProcessExecution(engine.executable, [...engine.args,'شغل',file], {
        cwd:path.dirname(file),env:{PYTHONUTF8:'1',PYTHONIOENCODING:'utf-8',PYTHONUNBUFFERED:'1'}
    });
    const task = new vscode.Task({type:'arab',run:++runCounter}, vscode.workspace.getWorkspaceFolder(document.uri)||vscode.TaskScope.Global, `عَرَب — ${path.basename(file)}`, 'ARAB', execution);
    task.presentationOptions={reveal:vscode.TaskRevealKind.Always,focus:true,panel:vscode.TaskPanelKind.New,echo:false,close:false};
    return vscode.tasks.executeTask(task);
}

async function checkCurrentFile() {
    const editor = vscode.window.activeTextEditor;

    if (!editor) {
        showWarning('افتح ملفاً برمجياً أولاً.');
        return;
    }

    const document = editor.document;

    if (!isArabFile(document)) {
        showWarning('افتح ملفاً بامتداد .arab للفحص.');
        return;
    }

    const saved = await document.save();

    if (!saved) {
        showError('تعذر حفظ الملف قبل الفحص.');
        return;
    }

    const checked = await checkDocument(document);
    if (!checked) { showError('تعذر إكمال الفحص؛ راجع سجل تشخيص الإضافة.'); return; }

    const current = diagnostics.get(document.uri) || [];

    if (
        current.some(
            item => item.severity === vscode.DiagnosticSeverity.Error
        )
    ) {
        vscode.window.showWarningMessage(
            'اكتمل الفحص، وتم العثور على أخطاء. راجع مواضعها في المحرر.'
        );
    } else {
        vscode.window.showInformationMessage(
            'اكتمل فحص البرنامج. لا توجد أخطاء مسجلة.'
        );
    }
}

function registerCompletions(context) {
    const provider = vscode.languages.registerCompletionItemProvider(
        LANGUAGE_ID,
        {
            provideCompletionItems() {
                const words = [
                    ...new Set([
                        ...KEYWORDS,
                        ...LIBRARIES
                    ])
                ];

                return words.map(word => {
                    const item = new vscode.CompletionItem(
                        word,
                        vscode.CompletionItemKind.Keyword
                    );

                    item.detail = LIBRARIES.includes(word) ? (word.startsWith('مكتبة_') ? 'مكتبة اختيارية: تحتاج تثبيتاً؛ العلمية تتطلب Python' : 'مكتبة قياسية') : 'كلمة في لغة عرب';
                    item.insertText = word;

                    return item;
                });
            }
        }
    );

    context.subscriptions.push(provider);
}

function activate(context) {
    output = vscode.window.createOutputChannel(
        'عرب — تشخيص الإضافة فقط'
    );

    diagnostics =
        vscode.languages.createDiagnosticCollection(
            LANGUAGE_ID
        );

    context.subscriptions.push(
        output,
        diagnostics
    );

    context.subscriptions.push(
        vscode.commands.registerCommand(
            'arab.run',
            uri => run(uri).catch(error => showError(error.message))
        ),

        vscode.commands.registerCommand(
            'arab.check',
            checkCurrentFile
        ),

        vscode.workspace.onDidSaveTextDocument(document => {
            scheduleCheck(document);
        }),

        vscode.workspace.onDidChangeTextDocument(event => {
            scheduleCheck(event.document);
        }),

        vscode.workspace.onDidCloseTextDocument(document => {
            const key = document.uri.toString();

            const timer = diagnosticTimers.get(key);

            if (timer) {
                clearTimeout(timer);
                diagnosticTimers.delete(key);
            }

            diagnosticVersions.delete(key);
            diagnostics.delete(document.uri);
        }),

        vscode.window.onDidChangeActiveTextEditor(editor => {
            if (editor) {
                scheduleCheck(editor.document);
            }
        })
    );

    registerCompletions(context);
    require('./environment').register(context);
    require('./run-view').register(context);
    context.subscriptions.push(vscode.commands.registerCommand('arab.runArabic',uri=>run(uri).catch(error=>showError(error.message))));
    context.subscriptions.push(vscode.commands.registerCommand('arab.runTerminal',uri=>run(uri,true).catch(e=>showError(e.message))),
        vscode.commands.registerCommand('arab.runProject',async()=>{
            if(!vscode.workspace.isTrusted) return showWarning('يلزم الوثوق بمجلد المشروع.');
            const doc=vscode.window.activeTextEditor?.document;
            const candidates=await vscode.workspace.findFiles('**/إعدادات_المشروع.json','**/{node_modules,.arab-venv,.git}/**',100);
            const nearest=doc && candidates.filter(u=>{const rel=path.relative(path.dirname(u.fsPath),doc.fileName);return rel && !rel.startsWith('..'+path.sep) && rel!=='..' && !path.isAbsolute(rel);}).sort((a,b)=>b.fsPath.length-a.fsPath.length)[0];
            const item=nearest || (candidates.length===1 ? candidates[0] : await vscode.window.showQuickPick(candidates.map(u=>({label:vscode.workspace.asRelativePath(u),uri:u})),{placeHolder:'اختر مشروع عَرَب'}).then(x=>x?.uri));
            if(!item){if(!candidates.length)showWarning('لا يوجد إعدادات_المشروع.json في مساحة العمل.');return;}
            try{await launch(item);}catch(e){showError(e.message);}
            async function launch(u){const root=path.dirname(u.fsPath);await require('./run-view').run(await getEngine(u),root,()=>launch(u),root);}
        }));
    for (const action of ['بناء','اختبار','معاينة','خطة']) context.subscriptions.push(vscode.commands.registerCommand('arab.pipeline.'+({بناء:'build',اختبار:'test',معاينة:'preview',خطة:'plan'}[action]), async (uri)=>{
        if(!vscode.workspace.isTrusted) return showWarning('يلزم الوثوق بمجلد المشروع قبل تشغيل أدواته.');
        try {
            const found=uri?.fsPath && path.basename(uri.fsPath)==='تنسيق.json' ? [uri] : await vscode.workspace.findFiles('**/تنسيق.json','**/{node_modules,.git,.arab-build,.arab-venv}/**',100);
            const selected=found.length===1?found[0]:await vscode.window.showQuickPick(found.map(u=>({label:vscode.workspace.asRelativePath(u),uri:u})),{placeHolder:'اختر بيان التنسيق'}).then(x=>x?.uri);
            if(!selected){if(!found.length)showWarning('لم يُعثر على تنسيق.json');return;}
            const root=path.dirname(selected.fsPath);
            const args=['مشروع','نسق',action==='خطة'?'خطة':'نفذ',root,...(action==='خطة'?[]:[action])];
            const launch=async()=>require('./run-view').run(await getEngine(selected),selected.fsPath,launch,root,args);
            await launch();
        } catch(error) {showError(error.message);}
    }));
    require('./welcome').register(context);
    context.subscriptions.push(vscode.languages.registerHoverProvider(LANGUAGE_ID, {
        provideHover(document, position) {
            const range = document.getWordRangeAtPosition(position, /[\p{L}\p{M}_][\p{L}\p{M}\p{N}_]*/u);
            if (!range) return;
            const word = document.getText(range);
            const help = { 'اطبع': 'اطبع(قيمة، ...) — طباعة إلى نافذة التشغيل أو الطرفية.', 'اسأل': 'اسأل(رسالة) — قراءة الإدخال من نافذة التشغيل أو الطرفية.', 'اجعل': 'اجعل الاسم = قيمة — إسناد متغير.', 'دالة': 'دالة الاسم(معاملات): ثم كتلة مزاحة بأربع مسافات.', 'استورد': 'استيراد مكتبة قياسية أو وحدة .arab محلية.' };
            if (help[word]) return new vscode.Hover(help[word], range);
        }
    }));

    getEngine().then(engine => writeOutput('بيئة التشغيل: ' + engine.executable)).catch(error => writeOutput(error.message));
    writeOutput('امتداد الملفات الأساسي: .arab');
    writeOutput('الإضافة جاهزة للعمل داخل VS Code.');

    if (vscode.window.activeTextEditor) {
        scheduleCheck(
            vscode.window.activeTextEditor.document
        );
    }
}

function deactivate() {
    for (const timer of diagnosticTimers.values()) {
        clearTimeout(timer);
    }

    diagnosticTimers.clear();
    diagnosticVersions.clear();

    for (const child of activeProcesses) {
        try {
            child.kill();
        } catch (_) {
            // تجاهل أخطاء إنهاء العمليات.
        }
    }

    activeProcesses.clear();
}

module.exports = {
    activate,
    deactivate,
    getEngine
};
