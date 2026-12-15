# عرب 1.1.3-preview — تكامل Python الحقيقي

## التشغيل والعرض العربي — Terminal and Arabic display (1.1.3)

زر **Run** يُنفذ في **Integrated Terminal** ويستقبل الإدخال فيها. أمر **لغة عرب: تشغيل مع عرض عربي** يُنفّذ في الطرفية نفسها، ويعرض بالتوازي نسخة قراءة من نص البرنامج في لوحة تتولى اتصاله واتجاهه عبر عارض المتصفح، بدون عكس المحارف. الإدخال في Terminal دائماً. المعاينة اختيارية ولا تصلح عارض Terminal نفسه. سجل مؤقت محدود يُحذف عند اكتمال المهمة بصورة عادية، وليس سجلاً دائماً. لا تلتقط المعاينة كتابة العمليات الأبناء إلى واصف الملف مباشرة، ولا تحاكي ANSI. استعملها مع المحرك الحالي، أو محرك مخصص يدعم `شغل_بعرض`.

**Run** always executes in an interactive Integrated Terminal. **تشغيل مع عرض عربي** additionally mirrors Python-level stdout/stderr into a browser-rendered reading panel, without rewriting the original text. Enter input in Terminal. This does not alter or fix the built-in terminal renderer. The temporary transcript is bounded; direct subprocess/native writes and ANSI emulation are not supported by the reading view. The core interpreter remains CPython-based.

### المكتبات الجديدة / newly tested wrappers
- `مكتبة_الحساب_العلمي`: SciPy؛ `تكامل(قيم، نقاط)` و`مسافة(أ، ب)`.
- `مكتبة_طلبات_الويب`: Requests؛ `احصل` و`جيسون` و`أرسل_جيسون`. اختُبر GET وJSON عبر خادم محلي حقيقي؛ POST ليس ضمن التغطية المنفذة هنا.
- OpenCV وPyTorch وTensorFlow وFastAPI وFlask ليست أغلفة مدعومة أو مختبرة في هذا الإصدار. وجود جسر Python لا يساوي اعتماد توافقها.


هذه الإضافة لغة برمجة عربية بقواعد Lexer/Parser/AST موجودة، ومفسّرها مكتوب بـ Python. ليست ترجمة عشوائية للكلمات، وليست محركاً مستقلاً عن CPython. طلب هذا الإصدار يركز على التكامل الحقيقي مع Python؛ لم يتحقق مطلب المحرك المستقل السابق.

## تعليمات قبل التثبيت
واجهة ما قبل التثبيت هي صفحة Marketplace التي تعرض README، وليست نافذة تنفذ كود الإضافة قبل إذن التثبيت. الشعار الأصلي صار PNG مناسباً لصفحة الإضافة، وgalleryBanner يحدد خلفية رأس الصفحة؛ لا يغيّر خلفية VS Code العامة أو ملفات المستخدم.

**المتطلبات:** VS Code 1.80+ وفق المانيفست (اختبارنا الفعلي حسب التقرير)، Python 3.10+ للتكامل العلمي، venv وpip، وإنترنت لتنزيل الاعتماديات. توجد حزمة Linux x64 تضم CPython كخيار احتياطي، لكنها ليست مستقلة تقنياً. لا تتوفر حزمة Windows مبنية ومختبرة محلياً لهذا الإصدار. إضافة Microsoft Python اختيارية وليست شرط تشغيل.

## خطوات المستخدم الجديد
1. ثبّت VSIX من Extensions → ⋯ → Install from VSIX. اسم الإضافة الدائم `KhalidSalman.arab-lang`؛ الحفاظ عليه ضروري كي يصبح الإصدار تحديثاً لنفس الإضافة.
2. افتح مجلد مشروع تثق به. Workspace Trust شرط لتشغيل أي كود أو إنشاء بيئة.
3. نفّذ «لغة عرب: إعداد بيئة Python». إذا لم يوجد مفسّر 3.10+، يوجّهك إلى https://www.python.org/downloads/؛ لا يدعي أنه ثبّته تلقائياً.
4. ينشئ الإعداد `.arab-venv` داخل المشروع، ثم يتحقق من Python وvenv وpip ويكتب المسار إلى إعدادات هذا المشروع فقط. في بعض Linux يلزم تثبيت python3-venv مسبقاً؛ فشل المهمة يظهر في Terminal ولا يُخفى.
5. أنشئ ملفاً باسم `مرحبا.arab` من زر الصفحة أو File → New، واحفظه.
6. اكتب البرنامج واضغط ▷ أعلى المحرر. تظهر Terminal فعلية، أدخل اسمك ثم Enter.

```arab
اجعل الاسم = اسأل("ما اسمك؟ ")
اطبع("مرحباً يا", الاسم)
```

## كيف يختار المحرك
مسار executable صريح له الأولوية. بعده يتحقق من Python المخصص (خطؤه لا يُخفى بالانتقال لمحرك آخر)، ثم إعداد python.defaultInterpreterPath الاختياري، و`.arab-venv` ثم `.venv` ثم `venv`، ثم Python/py في النظام. auto يفضّل Python، ثم الحزمة التنفيذية إن وجدت؛ python يرفض العمل دون Python صالح؛ bundled يختار الحزمة المناسبة فقط. إعداد enginePath يستخدم مصدر محرك صريح مع Python؛ لا تنفذ الإضافة سلسلة shell من إعداد pythonPath.
أمر «إظهار بيئة التشغيل» يعرض المسار الحقيقي والإصدار وvenv/pip. يظهر نوع البيئة في شريط الحالة. لا تعد الإضافة PATH المستخدم أو خطه أو ملفات PowerShell العامة دون إذنه.

## واجهة Python بالعربية
```arab
استورد بايثون باسم ب
اجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"، "عاملي": "factorial"})
اطبع(ر.جذر(٨١)، ر.عاملي(٥))
```
الناتج الحقيقي `9.0 120`. اربط يتحقق من وجود الأعضاء، ولا يختلق الدوال. الاستيراد يستخدم البيئة المختارة نفسها؛ مكتبة غير مثبتة أو دالة غير موجودة تعطي خطأ.

```arab
استورد بايثون باسم ب
اجعل ج = ب.استورد("json")
اطبع(ب.استدع(ج، "dumps"، [{"اسم": "عرب"}]، {"ensure_ascii": خطأ}))
```
استدع يقبل الكائن ثم اسم الدالة، ثم قائمة معاملات موضعية وقاموس معاملات مسماة. يمكن تحميل ملف موثوق بـ `ب.حمّل_ملف("دوال.py")` واستدعاء دواله. هذه ليست sandbox؛ الملف والمكتبات يملكان صلاحيات المستخدم. لا يُسمح بأن تتحول أي عبارة عربية حرة إلى API تلقائي غير موجود. لا تدّع الإضافة ترجمة لغوية شاملة لكل مكتبة.

## إدارة المكتبات قبل التثبيت وأثناءه
الأمر «إدارة المكتبات بالعربية» يعرض وصف كل غلاف، ثم يتيح معلومات/ثبت/حدث/احذف. اختر معلومات أولاً لفهم المتطلبات. العلمية تتطلب venv من المصدر، ولا يُنفذ pip عبر محرك frozen.

| المكتبة | الوظيفة الحقيقية | الاعتماد |
|---|---|---|
| مكتبة_الإحصاء | مجموع ومتوسط | مصدر عرب مضمّن بالسجل |
| مكتبة_المصفوفات | مصفوفات وجبر خطي | NumPy |
| مكتبة_البيانات | جداول وCSV | Pandas |
| مكتبة_الرسوم | حفظ رسوم PNG | Matplotlib بوضع Agg |
| مكتبة_الصور | فتح وتحويل وحفظ صور | Pillow |
| مكتبة_التعلم | نموذج انحدار خطي | scikit-learn وNumPy |

لتثبيت حزم Python عامة استخدم مفسّر `.arab-venv`، لا Python آخر. في Windows: `.arab-venv\Scripts\python.exe arab.py ...`؛ Linux/macOS: `.arab-venv/bin/python arab.py ...`. `arab.py` في جذر المصدر؛ في الإضافة مصدره المضمّن. إدارة الحزم تُشغّل pip الحقيقي، وليست نتائج ثابتة:

```sh
python arab.py بايثون خطة "colorama==0.4.6"
python arab.py بايثون ثبت "colorama==0.4.6"
python arab.py بايثون معلومات colorama
python arab.py بايثون حدث "colorama==0.4.6"
python arab.py بايثون تحقق
python arab.py بايثون احذف colorama
```
المقصود بـ python هنا مفسّر venv المختار. يرفض المدير تغيير حزم النظام، وروابط URL وخيارات pip الممررة كأسماء حزم. pip يحل الاعتماديات ويختار إصدارات متوافقة، ويُشغّل pip check بعد أي تغيير ثم يسجل `arab-python-lock.json` داخل venv. هذا **لقطة إصدارات** لا ملف reproducible hash-lock؛ ليست عمليات pip ذرية ولا نضمن rollback للاعتماديات بعد فشل check. أعد إنشاء venv عند الحاجة. update المحدد بنفس `==` يثبت الإصدار نفسه؛ لتحديث جديد اطلب مجالاً أو اسماً بلا pin. إزالة غلاف عرب لا تحذف اعتماديات مشتركة. الأغلفة المخصصة ما زال سجلها محلياً وليست registry عالمية.

## الإخراج العربي والأنظمة
UTF-8 والإدخال والأخطاء تُختبر فعلياً. سلامة البايتات لا تعني سلامة تشكيل الحروف واتجاه RTL داخل xterm.js. هذا عائق قبول بصري ما زال قائماً؛ الخط والـ encoding لا يضمنان إصلاحه. لا نقلب النصوص أو نبدل الحروف بمحارف عرض مزيفة. Windows Terminal وPowerShell وcmd لم تُختبر محلياً هنا. ملفات Windows وworkflow اختبارات موجودة لكنها ليست نتائج تشغيل على Windows.

## التحديث والنشر
النسخة الرقمية للإضافة 1.1.3 ومعلمة preview/pre-release. تتطلب هوية الناشر وملكيته؛ لا يستطيع ملف ZIP أو VSIX رفع نفسه دون تفويض. README هو شرح ما قبل التثبيت، والـ Webview والـ Walkthrough بعد التثبيت. لا تُضمن التحديثات لكل الناس: يلزم نفس هوية الإضافة وإصدار أعلى منشور، واتصال Marketplace وإعداد auto-update، وقناة preview المناسبة. انظر PUBLISH_AR_EN.md. لم يحدث نشر إلى حسابك من هذه الجلسة.


---

# ARAB Programming Language — Complete User & Maintainer Guide

**1.1.3 preview.** ARAB retains its existing lexer, parser, AST interpreter, library wrappers, terminal execution and tests. Its interpreter is implemented in Python. It is not a Python-independent native VM, and it does not turn arbitrary Arabic prose into working code. This update explicitly improves real Python integration.

## 1. Before installation
VS Code displays the extension README on its details page before installation. Extension code cannot run a custom notification before it is installed. The manifest provides the original logo rendered as a 256px PNG and a dark green gallery banner. The extension does not replace the editor wallpaper or change global terminal fonts.

Requirements: VS Code >=1.80 as declared; the actual tested version is recorded in reports. Python >=3.10, venv, pip and an internet connection are needed for optional scientific/PyPI packages. A Linux x64 CPython bundle is available as a fallback, not as a Python-independent runtime. Other platforms require a suitable Python until platform bundles have been built and verified. Microsoft’s Python extension is optional.

## 2. Installation and first run
Open Extensions → More Actions → Install from VSIX. Select `arab-lang-1.1.3.vsix`. Open a trusted project folder. Run `لغة عرب: إعداد بيئة Python`. The command discovers a real interpreter, creates `.arab-venv`, verifies that the interpreter is a virtualenv with pip, and selects it in project settings. Missing Python opens the official python.org page; the extension does not falsely report installation. Some Linux distributions require `python3-venv` first.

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

---

# دليل لغة البرمجة العربية «عرب» ARAB

الإصدار 1.1.3-preview — مرشح هندسي، غير معتمد للنشر العام.

## 1. ما هي عرب وكيف تعمل؟
عرب لغة ذات كلمات عربية ومحلل معجمي Lexer ومحلل نحوي Parser ينتج AST ينفذها Interpreter الخاص بالمشروع. ليست أداة استبدال كلمات ثم تشغيل Python eval، لكن المفسر الحالي نفسه مكتوب بـ Python ويستخدم CPython ومكتباته. لذلك الاستقلال عن Python غير محقق. لا يصح تسويق هذا الإصدار محركاً مستقلاً، حتى عندما يعمل الملف التنفيذي المجمّع دون Python مثبت في النظام.

## 2. المتطلبات والتثبيت
من المصدر: Python 3.10 أو أحدث، و`python3 -m pip install -r requirements.txt`. في Windows استبدل python3 بـ python أو py -3. الحزمة التنفيذية Linux x64 تضم CPython ولا تحتاج تثبيته منفصلاً، لكنها بُنيت على Ubuntu 24.04/glibc 2.39 وليست ضماناً للتوافق مع توزيعات أقدم. انظر INSTALL_AR.md وRELEASE_STATUS_AR.md.
تثبيت VSIX: Extensions ثم قائمة ⋯ ثم Install from VSIX. أو `code --install-extension arab-lang-1.1.3-preview.vsix`. قد يتطلب الأمر إزالة إصدار مسبق يحمل هوية مختلفة؛ لا تحذف إعداداتك قبل أخذ نسخة.
في الأنظمة التي لا تضم الحزمة محركاً مناسباً تستخدم الإضافة Python من المصدر المضمّن؛ إن لم يوجد Python يجب أن يعرض النظام فشل إنشاء العملية، ولا يوجد محرك مستقل بديل ضمن هذا المرشح.

## 3. إنشاء مشروع وملف
بعد تثبيت CLI:
```sh
arab أنشئ مشروع_جديد
arab شغل مشروع_جديد/الرئيسي.arab
```
من المصدر استخدم `python3 arab.py` بدل `arab`. يرفض الأمر الكتابة فوق مجلد موجود. في VS Code نفّذ «لغة عرب: إنشاء أول ملف عرب» واختر اسماً ينتهي بـ .arab. الامتدادان .يمن و.خالد باقيان للتوافق مع العمل السابق.

## 4. أول برنامج وتشغيله
```arab
اجعل الاسم = اسأل("ما اسمك؟ ")
اطبع("مرحباً يا", الاسم)
```
احفظ الملف واضغط ▷ أعلى المحرر. تفتح Terminal؛ اكتب البيانات واضغط Enter. كل ضغطة تشغيل تنشئ طرفية منفصلة بعملية حقيقية، ولا تُرسل أوامر جديدة إلى برنامج ينتظر إدخالاً. أغلق الطرفيات المنتهية عندما لا تحتاجها. Ctrl+C يوقف التنفيذ. Output مخصص لتشخيص الإضافة فقط.
يكون مجلد العمل هو مجلد الملف. لا يوجد مهلة 120 ثانية أو حد تجميع stdout لمسار Run. أما الفحص النحوي فعملية منفصلة غير تفاعلية محدودة 15 ثانية.

## 5. المتغيرات والأنواع
```arab
اجعل الاسم = "عرب"
اجعل العمر = ٢١
اجعل نسبة = ١٫٥
اجعل ناجح = صحيح
اجعل نتيجة = فارغ
العمر += ١
اطبع(الاسم, العمر, نوع(نسبة), نوع(ناجح))
```
اجعل اختيارية. الأنواع: عدد (int/float حالياً)، نص Unicode، منطقي، فارغ، قائمة، قاموس، دالة، صنف، كائن، ومكتبة. للدوال نطاق محلي وإغلاق lexical closure؛ الإسناد داخل دالة محلي وليس تصريح global. `نوع` يرجع اسماً عربياً؛ تمثيل الطباعة لبعض القيم المركبة/المنطقية ما زال تمثيل CPython (مثل True) وهو حد معروف.

## 6. الطباعة والإدخال
```arab
اطبع("العربية English 123 ١٢٣ ۱۲۳ ؟ ، !")
اجعل مدخل = اسأل("أدخل رقماً: ")
اطبع(عدد(مدخل) + ١)
```
تقبل عدد الأرقام العربية/الهندية في النص؛ لا تقبل مفصول آلاف تلقائياً. نهاية stdin قبل القراءة خطأ واضح، وليست نصاً فارغاً وهمياً. الطباعة فورية مع flush. اقرأ TERMINAL_AR.md للفصل بين سلامة بايتات UTF-8 وسلامة الرسم RTL.

## 7. العمليات
الجمع + والطرح - والضرب * والقسمة / وباقي القسمة % والأس `أس` أو **. الأس يجمع من اليمين: ٢ أس ٣ أس ٢ = ٥١٢. أولوية السالب الأحادي في القواعد الحالية أعلى من الأس: `-٢ أس ٢` تساوي ٤؛ ضع الأقواس صراحة إن أردت سلوكاً آخر. المقارنات == != < > <= >=، والمنطق و أو ليس مع تقييم مختصر. المقارنات المتسلسلة ليست مقارنات رياضية متسلسلة كـ Python؛ اكتب `١ < س و س < ١٠`.

## 8. الشروط
```arab
اجعل الدرجة = ٨٥
إذا كان الدرجة >= ٥٠:
    اطبع("ناجح")
وإلا:
    اطبع("حاول مرة أخرى")
```
تحدد المسافات البادئة الكتل. استعمل أربع مسافات، وليس خلط tabs والمسافات.

## 9. الحلقات
```arab
لكل ن في مدى(١, ٤):
    اطبع(ن)
اجعل س = ٠
طالما س < ٣:
    س += ١
    إذا س == ٢:
        تابع
    اطبع(س)
كرر ٢ مرات:
    اطبع("عرب")
```
مدى يستثني الحد الأعلى. `توقف` ينهي الحلقة، و`تابع` ينتقل للتكرار التالي. استعمالهما خارج حلقة خطأ يفحص قبل التنفيذ.

## 10. الدوال
```arab
دالة اجمع(أ, ب):
    أرجع أ + ب
اطبع(اجمع(١٠, ٢٠))
```
عدد المعاملات مضبوط؛ لا توجد معاملات مسماة أو افتراضية لدوال عرب في هذا الإصدار. يوجد إغلاق واستدعاء ذاتي. لا توجد دوال async/await، ولا معالجة تزامن خاصة باللغة.

## 11. القوائم والقواميس
```arab
اجعل قيم = [١, ٢, ٣]
قيم[٠] = ٩
اجعل شخص = {"اسم": "خالد", "عمر": ٢١}
شخص["عمر"] = ٢٢
اطبع(قيم[٠], شخص["اسم"], طول(قيم))
```
فهرسة تبدأ من الصفر؛ الفهرس السالب يعمل وفق المفسر الحالي. لا slices ولا list comprehensions ولا tuple syntax. يمكن استخدام بعض طرق Python على القيم الموجودة، لكنها ليست API مستقلة موثقة لعرب.

## 12. الأصناف
```arab
صنف طالب:
    دالة بناء(ذات, الاسم):
        ذات.الاسم = الاسم
    دالة تحية(ذات):
        أرجع "مرحباً " + ذات.الاسم
اجعل ط = طالب("خالد")
اطبع(ط.تحية())
```
بناء هي البانية. لا وراثة أو private أو properties في قواعد هذا الإصدار. الصنف دون بانية لا يقبل معاملات.

## 13. معالجة الأخطاء
```arab
حاول:
    اطبع(١ / ٠)
التقط رسالة:
    اطبع(رسالة)
```
الأخطاء النحوية تظهر في Problems، وأخطاء التنفيذ في Terminal مع رقم السطر. `افحص` فحص نحو وسياق فقط، وليس تحليلاً يضمن عدم وجود أسماء مجهولة أو أخطاء تشغيل. في نسخة CLI يرجع JSON للنجاح والفشل مع exit code مناسب. استخدم `arab افحص ملف.arab` أو `arab افحص -` للقراءة من stdin.

## 14. الاستيراد والتصدير
```arab
استورد الرياضيات باسم ر
من النصوص استورد وصل
اطبع(ر.جذر(٨١), وصل(["لغة", "عرب"], " "))
```
يمكن استيراد `حساب.arab` المجاور للبرنامج بكتابة `استورد حساب`. تُصدّر تلقائياً الأسماء العليا التي لا تبدأ بـ _ عدا المدمجات. لا توجد كلمة `صدّر` أو نظام حزم npm-style. يمنع الاستيراد الدائري. المكتبات القياسية والمكتبات المثبتة لها الأولوية على الوحدات المحلية. ملفات .arab المحلية تنفذ مرة عند الاستيراد ضمن جلسة المحرك؛ لا تستورد ملفات لا تثق بها.

## 15. المكتبات القياسية
الرياضيات: جذر، جذر_تربيعي، أس، لو، جا، جتا، ظا، مطلق، تقريب، أرضية، سقف، أصغر، أكبر، جمع، باي، هـ. النصوص: فصل، وصل، استبدل، يبدأ_ب، ينتهي_ب، كبير، صغير، قص، طول، يحتوي، عكس، تكرار.
الملفات: اكتب/أضف/اقرأ/الأسطر/موجود/مجلد/قائمة/انسخ/حجم/احذف. `أنشئ` يحتفظ بسلوكه القديم: يقرر ملفاً إن احتوى الاسم نقطة، وإلا مجلداً؛ هذا تقريب لا يناسب كل الأسماء. استعمل اكتب للملفات الصريحة.
الزمن: الآن، نم، تاريخ، وقت، سنة. العشوائية: عشوائي، بين، اختر، خلط، عينة.
الشبكات: احصل (HTTP/HTTPS)، جيسون_من_نص، نص_من_جيسون. الطلب يستخدم timeout=20؛ يلزم اتصال إنترنت للوجهات الخارجية.
قواعد_البيانات: اتصل(مسار) ثم الكائن.نفذ/استعلم/جدول/احفظ/أغلق. استخدم معاملات SQL بدلاً من تركيب بيانات المستخدم داخل الاستعلام.
الواجهات: أنشئ_نافذة/رسالة عبر Tkinter؛ تحتاج Tcl/Tk وشاشة، وليست مضمونة في كل بيئة. انظر تقرير الاختبارات، ولا تعتبر وجود الملف ضماناً لدعم رسومي عالمي.

## 16. تثبيت المكتبات وحذفها وتحديثها
```sh
arab اعرض المكتبات
arab ثبت مكتبة مكتبة_الإحصاء
arab معلومات مكتبة مكتبة_الإحصاء
arab تحقق من المكتبات
arab حدث مكتبة مكتبة_الإحصاء
arab احذف مكتبة مكتبة_الإحصاء
```
تُخزن الملفات تحت ARAB_HOME أو ~/.عرب. يحفظ المدير الإصدار وبصمة SHA-256 وإصدارات الاعتماديات؛ التحقق يكشف تعديل المكتبة. التحديث يعيد أحدث نسخة من السجل المضمّن في إصدار المحرك الحالي، ولا يتصل بسجل عالمي لم يُنشأ بعد. لا يدعم مدير حزم عاماً أو solver للحزم الاعتباطية. إزالة الغلاف لا تزيل الاعتماديات المشتركة؛ لا تحذفها عشوائياً.
الأغلفة العلمية المحفوظة: مكتبة_المصفوفات (NumPy)، مكتبة_البيانات (Pandas)، مكتبة_الرسوم (Matplotlib)، مكتبة_الصور (Pillow)، مكتبة_التعلم (scikit-learn). اختُبرت عمليات فعلية في بيئة تطوير Python، وليست مكتبات مستقلة لعرب. التثبيت من المصدر يستخدم أسماء توزيعات صحيحة وحدود إصدارات ويضع الاعتماديات في ARAB_HOME/dependencies. تثبيت مكتبة يمنح كودها صلاحية التنفيذ؛ لا توجد sandbox. التثبيت المتزامن لنفس المكتبة من عمليتين غير مدعوم حالياً؛ لا تشغله بالتوازي.
في الحزمة التنفيذية لا يُشغّل pip عبر الملف التنفيذي؛ تثبيت هذه الأغلفة عند غياب اعتمادياتها يُرفض برسالة صريحة. مكتبة الإحصاء مكتوبة بعرب وتعمل في المصدر والحزمة التنفيذية.

## 17. أمثلة كاملة
افتح examples/برنامج_شامل.arab لإدخال اسم وعدد وحساب مجموع الأعداد بالشروط والحلقات والدوال. examples/وحدات يوضح استيراد وحدة محلية، وexamples/اختبار_الترميز.arab للتحقق من النصوص. الأمثلة القديمة باقية؛ أمثلة التعلم والصور تحتاج مكتبات اختيارية، وحاسبة تحتاج إدخالاً، وأخطاء.arab تتعمد خطأً. يحدد reports/examples.json ما شُغل ونتيجته.

## 18. حل المشكلات والمساهمة
- لا مخرجات: تحقق من أن التركيز على Terminal الجديدة، واحفظ الملف. قد ينتظر البرنامج اسأل؛ أدخل البيانات.
- Python غير موجود: ثبّت Python لتشغيل المصدر أو استعمل حزمة تنفيذية مناسبة. لا يُدعى الاستقلال عن Python.
- حروف مشوهة: افحص bytes/الترميز وفق TERMINAL_AR.md؛ لا تحوّل تلقائياً من Windows-1256.
- حروف منفصلة/اتجاه مختلط: عيب رسم طرفية محتمل؛ ليس دليلاً على تلف UTF-8.
- محرك قديم: arab.executablePath المخصص له الأولوية، ثم arab.enginePath، ثم الحزمة المناسبة، ثم المصدر المضمّن. لا تختَر ملفات exe السابقة واعتبرها جديدة.
- العمليات لا تُعزل عن ملفاتك أو شبكتك؛ لا تشغّل كوداً مجهولاً، ولا تمنح workspace trust لمصدر غير موثوق.
المصدر الأصلي المسجل في المشروع: https://github.com/khalidsalman7140-oss/arab-lang . المساعدة: https://github.com/khalidsalman7140-oss/arab-lang/issues . هذه روابط المشروع الأصلية وليست إعلان نشر هذا المرشح أو ضمان توفر المستودع.


## عزل اعتماديات التحديث / Updated dependency isolation
عند اختيار venv تثبت أغلفة المكتبات اعتمادياتها في venv نفسها. fallback القديم إلى --target خارج venv مفصول بحسب ABI/platform وبصمة sys.prefix، فلا تشترك بيئتان مختلفتان في ثنائيات الاعتماديات. شغّل استيراد المكتبات في عملية جديدة بعد تغيير الإصدارات.
In a selected virtualenv, scientific wrapper dependencies install into that same venv. Legacy system-source target installs are scoped by ABI, platform and an interpreter-prefix fingerprint. Restart the interpreter after upgrading already-imported dependencies.
