'use strict';
const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const FIRST = '# أول برنامج بلغة عرب\nاجعل الاسم = اسأل("ما اسمك؟ ")\nاطبع("مرحباً يا", الاسم)\nاطبع("عرب | English | 123 | ١٢٣ | ۱۲۳ | ؟ ، !")\n';
let panel;
function register(context) {
    const root = context.extensionPath;
    async function create() {
        const uri = await vscode.window.showSaveDialog({ defaultUri: vscode.Uri.file(path.join(vscode.workspace.workspaceFolders?.[0]?.uri.fsPath || require('os').homedir(), 'أول برنامج.arab')), filters: { 'لغة عرب': ['arab'] } });
        if (!uri) return;
        if (fs.existsSync(uri.fsPath)) { vscode.window.showWarningMessage('الملف موجود؛ لن يُستبدل. افتحه من المحرر.'); return; }
        await vscode.workspace.fs.writeFile(uri, Buffer.from(FIRST, 'utf8'));
        return vscode.window.showTextDocument(await vscode.workspace.openTextDocument(uri));
    }
    async function guide() { return vscode.commands.executeCommand('markdown.showPreview', vscode.Uri.file(path.join(root, 'docs', 'GUIDE_AR.md'))); }
    async function examples() {
        const folder = path.join(root, 'examples');
        const names = fs.readdirSync(folder).filter(n => n.endsWith('.arab'));
        const name = await vscode.window.showQuickPick(names, { title: 'اختر مثالاً؛ سيُفتح في نسخة جديدة قابلة للحفظ' });
        if (!name) return;
        const document = await vscode.workspace.openTextDocument({ language: 'arab', content: fs.readFileSync(path.join(folder, name), 'utf8') });
        return vscode.window.showTextDocument(document);
    }
    async function firstRun() {
        const editor = await create();
        if (editor) return vscode.commands.executeCommand('arab.run', editor.document.uri);
    }
    function welcome(section = '') {
        if (panel) { panel.reveal(); panel.webview.postMessage({ section }); return; }
        panel = vscode.window.createWebviewPanel('arab.welcome', 'أهلاً بك في لغة عرب', vscode.ViewColumn.One, { enableScripts: true, localResourceRoots: [vscode.Uri.file(path.join(root, 'media'))] });
        const nonce = crypto.randomBytes(20).toString('hex');
        let html = fs.readFileSync(path.join(root, 'media', 'welcome.html'), 'utf8');
        html = html.replaceAll('{{nonce}}', nonce).replaceAll('{{version}}', context.extension.packageJSON.version).replaceAll('{{brand}}',panel.webview.asWebviewUri(vscode.Uri.file(path.join(root,'media','identity.jpg'))).toString()).replaceAll('{{csp}}',panel.webview.cspSource);
        panel.webview.html = html;
        const report = () => vscode.commands.executeCommand('markdown.showPreview', vscode.Uri.file(path.join(root,'docs','ENGINE_REPORT.md')));
        const routes = { report, setupFarouq: () => vscode.commands.executeCommand('arab.setupFarouq'), newFile: create, examples, guide, firstRun,
            setupPython: () => vscode.commands.executeCommand('arab.setupPython'),
            environment: () => vscode.commands.executeCommand('arab.environment'),
            manageLibraries: () => vscode.commands.executeCommand('arab.manageLibraries'),
            guideEnglish: () => vscode.commands.executeCommand('arab.guideEnglish'),
            repository: () => vscode.env.openExternal(vscode.Uri.parse('https://github.com/khalidsalman7140-oss/arab-lang-1.1.4-source')),
            help: () => vscode.env.openExternal(vscode.Uri.parse('https://github.com/khalidsalman7140-oss/arab-lang-1.1.4-source/issues')) };
        const receiver = panel.webview.onDidReceiveMessage(message => { if (typeof message?.command === 'string' && Object.hasOwn(routes, message.command)) Promise.resolve(routes[message.command]()).catch(error => vscode.window.showErrorMessage(String(error.message))); });
        panel.onDidDispose(() => { receiver.dispose(); panel = undefined; });
        if (section) panel.webview.postMessage({ section });
    }
    const commands = { engineReport: () => vscode.commands.executeCommand('markdown.showPreview', vscode.Uri.file(path.join(root,'docs','ENGINE_REPORT.md'))), welcome: () => welcome(), newFile: create, examples, guide,
        variables: () => welcome('variables'), libraries: () => welcome('libraries'), firstRun,
        terminalHelp: () => welcome('terminal'), guideEnglish: () => vscode.commands.executeCommand('markdown.showPreview', vscode.Uri.file(path.join(root,'docs','GUIDE_EN.md'))) };
    for (const [name, callback] of Object.entries(commands)) context.subscriptions.push(vscode.commands.registerCommand('arab.' + name, callback));
    if (vscode.workspace.getConfiguration('arab').get('showWelcome', true) && !context.globalState.get('welcomeVersion')) {
        welcome();
        vscode.window.showInformationMessage('عرب • ابدأ البرمجة بالعربية — أنشئ ملف .arab، اكتب بالعربية وشغّل في نافذة عَرَب.', 'إعداد Python', 'الدليل', 'ملف جديد').then(choice => { if (choice === 'إعداد Python') vscode.commands.executeCommand('arab.setupPython'); if (choice === 'الدليل') guide(); if (choice === 'ملف جديد') create(); });
        context.globalState.update('welcomeVersion', context.extension.packageJSON.version);
    }
    context.subscriptions.push({ dispose() { if (panel) panel.dispose(); } });
}
module.exports = { register };
