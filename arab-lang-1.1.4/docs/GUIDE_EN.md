# ARAB Programming Language — Complete User & Maintainer Guide

## التشغيل والعرض العربي — Terminal and Arabic display (1.1.4)

زر **Run** يُنفذ في **Integrated Terminal** ويستقبل الإدخال فيها. أمر **لغة عرب: تشغيل مع عرض عربي** يُنفّذ في الطرفية نفسها، ويعرض بالتوازي نسخة قراءة من نص البرنامج في لوحة تتولى اتصاله واتجاهه عبر عارض المتصفح، بدون عكس المحارف. الإدخال في Terminal دائماً. المعاينة اختيارية ولا تصلح عارض Terminal نفسه. سجل مؤقت محدود يُحذف عند اكتمال المهمة بصورة عادية، وليس سجلاً دائماً. لا تلتقط المعاينة كتابة العمليات الأبناء إلى واصف الملف مباشرة، ولا تحاكي ANSI. استعملها مع المحرك الحالي، أو محرك مخصص يدعم `شغل_بعرض`.

**Run** always executes in an interactive Integrated Terminal. **تشغيل مع عرض عربي** additionally mirrors Python-level stdout/stderr into a browser-rendered reading panel, without rewriting the original text. Enter input in Terminal. This does not alter or fix the built-in terminal renderer. The temporary transcript is bounded; direct subprocess/native writes and ANSI emulation are not supported by the reading view. The core interpreter remains CPython-based.

### المكتبات الجديدة / newly tested wrappers
- `مكتبة_الحساب_العلمي`: SciPy؛ `تكامل(قيم، نقاط)` و`مسافة(أ، ب)`.
- `مكتبة_طلبات_الويب`: Requests؛ `احصل` و`جيسون` و`أرسل_جيسون`. اختُبر GET وJSON عبر خادم محلي حقيقي؛ POST ليس ضمن التغطية المنفذة هنا.
- OpenCV وPyTorch وTensorFlow وFastAPI وFlask ليست أغلفة مدعومة أو مختبرة في هذا الإصدار. وجود جسر Python لا يساوي اعتماد توافقها.


**1.1.4 preview.** ARAB retains its existing lexer, parser, AST interpreter, library wrappers, terminal execution and tests. Its interpreter is implemented in Python. It is not a Python-independent native VM, and it does not turn arbitrary Arabic prose into working code. This update explicitly improves real Python integration.

## 1. Before installation
VS Code displays the extension README on its details page before installation. Extension code cannot run a custom notification before it is installed. The manifest provides the original logo rendered as a 256px PNG and a dark green gallery banner. The extension does not replace the editor wallpaper or change global terminal fonts.

Requirements: VS Code >=1.80 as declared; the actual tested version is recorded in reports. Python >=3.10, venv, pip and an internet connection are needed for optional scientific/PyPI packages. A Linux x64 CPython bundle is available as a fallback, not as a Python-independent runtime. Other platforms require a suitable Python until platform bundles have been built and verified. Microsoft’s Python extension is optional.

## 2. Installation and first run
Open Extensions → More Actions → Install from VSIX. Select `arab-lang-1.1.4.vsix`. Open a trusted project folder. Run `لغة عرب: إعداد بيئة Python`. The command discovers a real interpreter, creates `.arab-venv`, verifies that the interpreter is a virtualenv with pip, and selects it in project settings. Missing Python opens the official python.org page; the extension does not falsely report installation. Some Linux distributions require `python3-venv` first.

Create and save `hello.arab`. Press the editor’s Run triangle. A genuine integrated **Task Terminal** runs the interpreter with separate process arguments, with stdin, stdout and stderr attached. Type answers and press Enter. A new terminal is used per run so a second command cannot be mistaken for data expected by a running program. Completed output remains visible. Ctrl+C stops the process. Output Channel contains extension diagnostics only.

```arab
اجعل الاسم = اسأل("ما اسمك؟ ")
اطبع("مرحباً يا", الاسم)
```

## 3. Runtime selection and environment inspection
`arab.executablePath` selects an explicit executable. Otherwise a configured `arab.pythonPath` is verified using a real Python JSON probe; a broken configured path is reported, not silently ignored. Optional `python.defaultInterpreterPath`, project `.arab-venv`, `.venv`, `venv`, Windows `py -3` / `python`, or Unix `python3` are considered. Auto prefers Python then a platform bundle. Python mode requires Python. Bundled mode requires a matching platform bundle. `arab.enginePath` selects a source entry point with Python.

Use the environment command/status bar or `python arab.py بيئة` to inspect the actual executable and version. Paths are passed as process arguments, not shell command strings. Workspace trust is required. Settings never grant sandbox isolation: running ARAB/Python code can read files and use the network as your user.

## 4. Creating a project and CLI
From the source root: `python -m pip install -r requirements.txt`, then `python arab.py أنشئ my_project`. Existing directories are never overwritten. Run `python arab.py شغل my_project/الرئيسي.arab`. When a launcher is installed, `arab` replaces `python arab.py`. File suffix `.arab` is primary; `.يمن` and `.خالد` remain supported. `افحص path` performs syntax/context checks; `افحص -` reads unsaved source from stdin and reports JSON with meaningful exit codes. It is not a runtime proof. `تفاعلي` starts the line/block REPL; an empty line submits a block and `خروج` exits.

## 5. Syntax, names, numbers, data types
Blocks are indented four spaces and introduced by `:`. `#` starts a comment outside strings. Identifiers support Arabic/Latin letters and combining marks. UTF-8 source may have a BOM. Western, Arabic-Indic and Eastern Arabic-Indic digits are accepted, including the Arabic decimal separator `٫`. Comma `،` is accepted as a delimiter. Strings support basic escapes. Number, text, boolean, empty value, list, dictionary, function, class, object and module are supported; this is not a Python syntax superset.

```arab
اجعل السعر = ٢٥
اجعل الكمية = ۳
اجعل صالح = صحيح
اجعل لا_شيء = فارغ
اطبع(السعر * الكمية، نوع(صالح))
```

`اجعل` is optional for assignment. Functions have lexical closures and local assignment; there is no global declaration. Some printed booleans/containers retain Python’s representation (True/False), a documented limitation.

## 6. Operators, conditions and loops
Arithmetic: + - * / % and ** or أس. Power associates right: `2 أس 3 أس 2` is 512. Unary minus binds tighter in the current grammar: `-2 أس 2` is 4; use parentheses. Comparisons: == != < > <= >=. Logic: و / أو / ليس, with short-circuit evaluation. Do not rely on Python-style chained comparisons: write `١ < س و س < ١٠`.

```arab
اجعل الدرجة = ٨٥
إذا الدرجة >= ٥٠:
    اطبع("ناجح")
وإلا:
    اطبع("حاول ثانية")
لكل رقم في مدى(٣):
    اطبع(رقم)
كرر ٢ مرات:
    اطبع("عرب")
```

`طالما` is while, `توقف` is break, `تابع` is continue. `مدى` excludes its upper bound. Loop control outside a loop and return outside a function are rejected before execution.

## 7. Functions, lists, dictionaries and classes
```arab
دالة مربع(س):
    أرجع س * س
اجعل قيم = [١، ٢، ٣]
قيم[٠] = مربع(٤)
اجعل شخص = {"اسم": "خالد"}
شخص["اسم"] = "سارة"
اطبع(قيم[٠]، شخص["اسم"])
```

Functions check positional arity and support recursion/closures. ARAB functions do not yet support keyword/default arguments, async or decorators. Lists and dictionaries support indexing/assignment; there are no slices or comprehensions.

```arab
صنف طالب:
    دالة بناء(ذات، اسم):
        ذات.اسم = اسم
    دالة تحية(ذات):
        أرجع "أهلاً " + ذات.اسم
اجعل ط = طالب("خالد")
اطبع(ط.تحية())
```

`بناء` is the constructor. A class without a constructor rejects arguments. Inheritance/private/properties are not part of the current grammar.

## 8. Error handling and local modules
```arab
حاول:
    اطبع(١ / ٠)
التقط رسالة:
    اطبع(رسالة)
```

Runtime errors include line information and are displayed in Terminal. Unsaved syntax errors are shown in Problems. Missing stdin is an error rather than a fabricated empty answer. Missing files, bad UTF-8, division by zero and unknown names are not hidden.

`استورد حساب` loads adjacent `حساب.arab`. Public top-level names are exported implicitly; there is no export keyword. Imports are cached within an interpreter session and cycles are rejected. Standard modules and installed wrapper names take precedence over local source. Do not import untrusted code.

## 9. Standard libraries and optional wrappers
Standard modules: الرياضيات (math), النصوص (text), الملفات (UTF-8 filesystem operations), الزمن (date/time), العشوائية (random), الشبكات (HTTP/JSON), قواعد_البيانات (SQLite), الواجهات (optional Tk GUI), and بايثون (explicit Python bridge). GUI needs Tk and a display and is not included in this Linux bundle. Network calls need connectivity and have timeouts. Use SQLite parameter binding rather than string-built SQL.

Optional Arabic wrappers: مكتبة_المصفوفات → NumPy; مكتبة_البيانات → Pandas; مكتبة_الرسوم → Matplotlib/Agg PNG output; مكتبة_الصور → Pillow; مكتبة_التعلم → scikit-learn linear regression. These are real Python integrations, not native ARAB implementations of those projects. Only tested operations are claimed. مكتبة_الإحصاء is ARAB source providing sum/average with no external dependencies.

Use the library command to see descriptions **before installing**. The registry ships with the engine; it is not a hosted global package registry. Wrapper commands:

```sh
python arab.py اعرض المكتبات
python arab.py معلومات مكتبة مكتبة_المصفوفات
python arab.py ثبت مكتبة مكتبة_المصفوفات
python arab.py تحقق من المكتبات
python arab.py حدث مكتبة مكتبة_المصفوفات
python arab.py احذف مكتبة مكتبة_المصفوفات
```

The wrapper manager records versions and source SHA-256, validates imports and rolls back the wrapper on failure. Optional dependency targets are separated by Python ABI/platform. It does not provide cross-process transactional installs or a general-purpose solver. Wrapper deletion leaves shared dependencies intact. Scientific installs through the embedded executable are explicitly rejected; select source Python.

## 10. Real Python interoperability
```arab
استورد بايثون باسم ب
اجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"، "عاملي": "factorial"})
اطبع(ر.جذر(٨١)، ر.عاملي(٥))
```

The actual result is 9.0 and 120. `اربط` validates that real attributes exist; it never invents a function. `ب.استدع(module, "function", [args], {keyword_args})` supports named Python arguments through a dictionary. `ب.حمّل_ملف("trusted.py")` loads an explicit trusted file. Modules must be installed in the selected runtime. Python exceptions become ARAB runtime errors. No arbitrary prose translation or universal package compatibility is promised.

## 11. Real PyPI packages with Arabic commands
Use the selected venv interpreter (`.arab-venv/Scripts/python.exe` on Windows or `.arab-venv/bin/python` on Unix) from the source root. The placeholder `python` below means that interpreter, not a different system installation:

```sh
python arab.py بايثون خطة "colorama==0.4.6"
python arab.py بايثون ثبت "colorama==0.4.6"
python arab.py بايثون معلومات colorama
python arab.py بايثون حدث "colorama==0.4.6"
python arab.py بايثون تحقق
python arab.py بايثون احذف colorama
```

The plan uses pip --dry-run. Installation/update/removal use real pip and its resolver; pip check runs after changes. System-environment mutation, arbitrary pip flags and direct URL requirements are rejected. `arab-python-lock.json` inside the venv is a version snapshot, **not a hash-pinned reproducible lockfile**. A failed post-install check may leave a changed environment; pip operations are not advertised as atomic. Recreate the venv if needed. Updating an exact pin retains that version; request a newer pin or range to change it. Internet, PyPI availability, OS/architecture and third-party licenses still apply. This is not proof that every PyPI library works.

## 12. Terminal Unicode, fonts and platform limits
Streams use strict UTF-8; Windows console codepages are requested at runtime. Tests cover actual mixed Arabic/English and three digit sets, stdin and errors. Copy/clipboard matching proves characters, not glyph shaping. **The xterm-based integrated terminal still has an Arabic shaping/RTL acceptance issue observed in screenshots.** Choosing a font alone is not a proven fix. The extension does not reverse text or emit presentation-form substitutions. Windows Terminal/PowerShell/cmd have not been executed locally in this environment. No universal visual guarantee is made.

## 13. Windows, Linux and uninstall
See INSTALL_AR.md for user-local scripts. Linux bundle embeds CPython and is tied to the documented build platform/glibc. Windows PowerShell installer adjusts user PATH without overwriting machine PATH and provides removal, but has not been executed on Windows here. A Windows CI job builds/tests when run in the owner's repository; the presence of that workflow is not a test result. Generic source Python is the fallback on other platforms. Never use an archived old exe as the new runtime.

## 14. Publishing, updates and troubleshooting
The publisher/name stays `KhalidSalman.arab-lang`. Marketplace requires a real publisher account and authorized publishing; no archive can publish itself without permission. The version is higher than the local previous candidate, but the owner must check the actual highest Marketplace version. This build is pre-release. Existing stable users do not all automatically opt into a preview. Automatic updates depend on same identity, a published higher version, channel selection, user auto-update settings and connectivity. See PUBLISH_AR_EN.md. No live Marketplace publication has occurred here.

If no output appears, focus the new Terminal and check whether اسأل is waiting for input. If Python fails, run the environment/setup commands and inspect the exact path. If pip is refused, use a venv. If imports fail, inspect the selected interpreter and installed distributions; do not install into another Python. If letters are disconnected but copying gives correct text, do not apply an encoding conversion: investigate the renderer's shaping/bidi limitation. All blocked acceptance checks remain in RELEASE_STATUS_AR.md.

Original ownership and LICENSE are preserved exactly. CPython and third-party libraries keep their own licenses; see THIRD_PARTY_NOTICES.md. Tests/logs and versioned backups are included. No telemetry is added by ARAB's welcome page. Review any code before granting workspace trust.


## عزل اعتماديات التحديث / Updated dependency isolation
عند اختيار venv تثبت أغلفة المكتبات اعتمادياتها في venv نفسها. fallback القديم إلى --target خارج venv مفصول بحسب ABI/platform وبصمة sys.prefix، فلا تشترك بيئتان مختلفتان في ثنائيات الاعتماديات. شغّل استيراد المكتبات في عملية جديدة بعد تغيير الإصدارات.
In a selected virtualenv, scientific wrapper dependencies install into that same venv. Legacy system-source target installs are scoped by ABI, platform and an interpreter-prefix fingerprint. Restart the interpreter after upgrading already-imported dependencies.
