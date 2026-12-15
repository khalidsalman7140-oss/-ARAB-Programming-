'use strict';
const vscode = require('vscode');
const {spawn} = require('node:child_process');
const {randomBytes} = require('node:crypto');
const {performance} = require('node:perf_hooks');
const path = require('node:path');
const LIMIT = 180000;
let panel, ready, active, last, stopping;
let preview;
let events = [], size = 0, trimmed = false, status = '', elapsed = 0, scheduled;

function publish() {
    if (scheduled) return;
    scheduled = setTimeout(() => {
        scheduled = undefined;
        if (panel && ready) void panel.webview.postMessage({events, status, elapsed: active ? performance.now()-active.start : elapsed, preview, running: !!active && !active.stop, trimmed, title: last?.title || '', restart: !!last});
    }, 40);
}
function append(kind, text) {
    if (text.length > LIMIT) { text = text.slice(-LIMIT); trimmed = true; }
    events.push([kind,text]); size += text.length;
    while (size > LIMIT || events.length > 1500) { size -= events.shift()[1].length; trimmed = true; }
    publish();
}
function stop() {
    if (!active || active.stop) return;
    const run = active;
    run.stop = true; status = 'جارٍ الإيقاف…'; publish();
    run.child.stdin.destroy(); run.child.kill('SIGTERM');
    run.killTimer = setTimeout(() => run.child.kill('SIGKILL'), 4500);
    run.killTimer.unref();
}
function render() {
    const nonce = randomBytes(18).toString('hex');
    panel.webview.html = `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'nonce-${nonce}'; script-src 'nonce-${nonce}'"><style nonce="${nonce}">
    body{margin:0;padding:1rem;color:var(--vscode-editor-foreground);font:16px/1.7 var(--vscode-font-family),sans-serif}header{border-bottom:1px solid var(--vscode-panel-border);padding-bottom:1rem}h1{margin:0;font-size:1.4rem}button,input{font:inherit;padding:.35rem .65rem}button{background:var(--vscode-button-background);color:var(--vscode-button-foreground);border:0;border-radius:4px}button:disabled{opacity:.5}form,nav{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.6rem}input{flex:1;min-width:8rem;color:var(--vscode-input-foreground);background:var(--vscode-input-background);border:1px solid var(--vscode-input-border)}main{white-space:pre-wrap;overflow-wrap:anywhere;unicode-bidi:plaintext;margin:.8rem 0}.err{color:var(--vscode-errorForeground)}
    </style></head><body><header><h1>عَرَب — مخرجات البرنامج</h1><bdi id="file"></bdi><div id="status" role="status"></div><nav><button id="stop">إيقاف</button><button id="restart">إعادة التشغيل</button><button id="preview" hidden>عرض التطبيق في المتصفح</button><button id="clear">مسح النتائج</button></nav><form id="stdin"><label for="answer">إدخال البرنامج</label><input dir="auto" id="answer" autocomplete="off" spellcheck="false" aria-label="إدخال البرنامج"><button id="send">إرسال</button></form></header><main id="output" aria-label="المخرجات"></main><script nonce="${nonce}">
    const api=acquireVsCodeApi(), el=id=>document.getElementById(id); let wasRunning=false, snapshot='';
    window.addEventListener('message',({data:d})=>{el('file').textContent=d.title;el('preview').hidden=!d.preview || !d.running;el('status').textContent=d.status+' · '+(d.elapsed/1000).toFixed(1)+' ث'+(d.trimmed?' · عرض آخر المخرجات فقط':'');el('stop').disabled=el('answer').disabled=el('send').disabled=!d.running;el('restart').disabled=!d.restart;if(d.running&&!wasRunning){el('answer').value='';el('answer').focus();}wasRunning=d.running;
      const next=JSON.stringify(d.events);if(next!==snapshot){snapshot=next;const follow=innerHeight+scrollY>=document.documentElement.scrollHeight-40;const fragment=document.createDocumentFragment();for(const [kind,text] of d.events){const s=document.createElement('span');s.className=kind==='err'?'err':'';s.textContent=text;fragment.append(s);}el('output').replaceChildren(fragment);if(follow)scrollTo(0,document.documentElement.scrollHeight);}});
    for(const type of ['stop','restart','clear','preview'])el(type).onclick=()=>api.postMessage({type});
    el('stdin').onsubmit=e=>{e.preventDefault();if(!el('answer').disabled){api.postMessage({type:'input',text:el('answer').value});el('answer').value='';el('answer').focus();}};
    api.postMessage({type:'ready'});
    </script></body></html>`;
}
function show() {
    if (panel) { panel.reveal(panel.viewColumn); publish(); return; }
    ready = false;
    const view = vscode.window.createWebviewPanel('arab.runView','عَرَب — مخرجات البرنامج',vscode.ViewColumn.Beside,{enableScripts:true,retainContextWhenHidden:true,localResourceRoots:[]});
    panel = view;
    const receiver = view.webview.onDidReceiveMessage(msg => {
        if (view !== panel) return;
        switch (msg?.type) {
        case 'preview': if(preview && active && !active.stop) void vscode.env.openExternal(vscode.Uri.parse(preview)); break;
        case 'ready': ready = true; publish(); break;
        case 'clear': events = []; size = 0; trimmed = false; publish(); break;
        case 'stop': stop(); break;
        case 'restart': if (last) void Promise.resolve(last.restart()).catch(e => {status='تعذر التشغيل';append('err',String(e.message));}); break;
        case 'input':
            if (active && !active.stop && typeof msg.text === 'string' && msg.text.length <= 16384 && !/[\r\n]/.test(msg.text)) {
                const stream = active.child.stdin;
                if (stream.writable && stream.writableLength < 65536) stream.write(msg.text+'\n','utf8');
                else append('err','\nتعذر إرسال الإدخال الآن.\n');
            }
            break;
        }
    });
    view.onDidDispose(()=>{receiver.dispose();if(panel===view){panel=undefined;ready=false;}});
    render();
}
async function run(engine, file, restart, projectRoot, customArgs) {
    if (!vscode.workspace.isTrusted || stopping) return;
    const ticket = {};
    run.ticket = ticket;
    if (active) { const old = active; stop(); await old.done; }
    if (ticket !== run.ticket || stopping) return;
    last = {title:path.basename(file), restart};
    preview=undefined;events=[];size=0;trimmed=false;elapsed=0;status='جارٍ التنفيذ…';
    show();
    const args = customArgs || (projectRoot ? ['مشروع','شغل',projectRoot] : ['شغل',file]);
    const child = spawn(engine.executable,[...engine.args,...args],{
        cwd:projectRoot || path.dirname(file),shell:false,windowsHide:true,
        env:{...process.env,...engine.env,PYTHONUTF8:'1',PYTHONIOENCODING:'utf-8',PYTHONUNBUFFERED:'1'},stdio:['pipe','pipe','pipe']
    });
    let resolve;
    const current = {child,start:performance.now(),done:new Promise(r=>{resolve=r;})};
    active=current;
    const clock=setInterval(publish,250);
    let tail='';
    child.stdout.setEncoding('utf8').on('data',s=>{append('out',s); if(customArgs?.[1]!=='نسق') return; const lines=(tail+s).split('\n');tail=lines.pop().slice(-2048);for(const line of lines){const m=/^معاينة: (http:\/\/127\.0\.0\.1:[1-9][0-9]{0,4}\/[^\s]*)$/.exec(line.trim());if(m)preview=m[1];}});
    child.stderr.setEncoding('utf8').on('data',s=>append('err',s));
    child.stdin.on('error',err=>{if(!current.stop && err.code!=='EPIPE')append('err',String(err.message));});
    child.on('error',err=>{current.failed=true;append('err',`تعذر تشغيل المحرك: ${err.message}\n`);});
    child.once('close',(code,signal)=>{
        clearInterval(clock);clearTimeout(current.killTimer);elapsed=performance.now()-current.start;
        active=undefined;status=current.stop?'أُوقف التنفيذ':current.failed?'تعذر التشغيل':code===0?'اكتمل التنفيذ':`فشل التنفيذ (${code ?? signal})`;
        resolve();publish();
    });
    publish();
}
function register(context) {
    stopping=false;
    context.subscriptions.push(vscode.commands.registerCommand('arab.lastOutput',show),{dispose(){stopping=true;stop();panel?.dispose();}});
}
module.exports={run,register};
