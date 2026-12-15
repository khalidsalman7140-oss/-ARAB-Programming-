# دليل التثبيت والبناء والتشغيل

## البداية داخل VS Code
نفذ «لغة عرب: إعداد بيئة Python» من صفحة الترحيب لإنشاء .arab-venv والتحقق من pip. الدليل الكامل GUIDE_AR.md وGUIDE_EN.md؛ شرح النشر والتحديث PUBLISH_AR_EN.md.

## حالة الحزمة أولاً
هذا إصدار هندسي مرشح 1.1.4-preview. إضافة VS Code تحمل النسخة الرقمية 1.1.4 مع علامة pre-release لأن Marketplace لا يقبل لاحقة semver. لا يُنشر تلقائياً. لا يُدّعى استقلال المحرك عن CPython؛ حزمة Linux تضمّه داخلياً.

## Linux x64
بُنيت الحزمة على Ubuntu 24.04/glibc 2.39. فك ZIP مع الحفاظ على البنية وصلاحيات التنفيذ. إن فقد برنامج الفكّ الصلاحيات: `chmod +x bin/arab bin/عرب runtime/linux-x64/arab install/*.sh`.
تشغيل دون تثبيت: `./bin/arab شغل examples/برنامج_شامل.arab`.
تثبيت محلي: `bash install/install.sh`؛ ينسخ الملفات إلى ~/.local/share/arab-lang ويربط ~/.local/bin/arab و~/.local/bin/عرب. لا يستخدم sudo ولا يستبدل PATH. أضف ~/.local/bin إلى PATH بنفسك إن لم يكن فيه.
للتثبيت في وجهة أخرى: عيّن ARAB_INSTALL_DIR وARAB_BIN_DIR إلى مسارات مطلقة، واستعملهما كذلك عند الإزالة. `bash install/install.sh --with-vscode` يثبت VSIX عبر code إذا توفر.
التحديث يحتفظ بالمجلد السابق .previous ويرفض تجاوزه مرة أخرى حتى تنقله؛ لا يستبدل أمراً يملكه تطبيق آخر. الإزالة: `bash install/uninstall.sh`. بيانات المكتبات والنسخة السابقة محفوظة؛ إزالة الإضافة من VS Code منفصلة.

## Windows — ملفات مُجهزة، غير مختبرة هنا
لا يوجد محرك Windows جديد مبني في هذه الحزمة. يتطلب مسار المصدر Python 3.10+ و`python -m pip install -r requirements.txt`. شغّل install/مثبت_ويندوز.bat أو install/install.ps1. لا يُعدل PATH الآلة؛ يضيف مجلد bin إلى PATH المستخدم فقط مع تجنب التكرار. الإزالة عبر install/uninstall.ps1 أو إزالة_التثبيت.bat. لا تستخدم exe القديم في النسخة الاحتياطية كأنه إصدار جديد.
لإنشاء حزمة Windows على Windows: ثبّت requirements-build.txt ثم `python tools/build_runtime.py`. بعدها أعد تضمين المحرك في VSIX واختبره فعلياً؛ هذه الخطوات ليست دليلاً على أننا نفذناها هنا.
مساعد UTF-8 للجلسة فقط: install/terminal-utf8.ps1. لا يصلح bidi/shaping، ولا يدّعي أنه يضمن عرض العربية.

## macOS
مصدر Python متاح، وبناء الحزمة يكون على macOS نفسه. مثبت install.sh يعتمد أدوات GNU منها realpath -m، لذا لا يُعلن دعمه لـ macOS؛ استخدم المصدر أو طوّر مثبتاً خاصاً واختبره. لا توجد حزمة macOS معتمدة هنا.

## إضافة VS Code
من Extensions ثم ⋯ ثم Install from VSIX، واختر release/arab-lang-1.1.4.vsix. أو `code --install-extension release/arab-lang-1.1.4.vsix`. افتح ملف .arab في مجلد تثق به، واحفظه واضغط ▷. البرنامج يُنفذ داخل Task Terminal حقيقية، تدعم stdin وتبقى نتائجها بعد انتهاء العملية. قد تعرض VS Code رسائل المهام بالإنجليزية حسب لغة واجهته؛ لا تخفي الإضافة exit code.
أولوية الإضافة: executablePath صريح، ثم Python المتحقق منه (إعداد صريح/venv/النظام) مع المصدر المحدد أو المضمّن، ثم runtime المناسب في وضع auto إن لم يوجد Python. الأمر arab من bin يفضّل الحزمة؛ عند إدارة حزم venv استخدم مفسرها صراحة. راجع الدليل الحالي للتفاصيل. عند عدم وجود Python/حزمة مناسبة تظهر مشكلة التشغيل، ولا تُدّعى نتيجة نجاح.

## البناء القابل للإعادة
المصدر يحتاج Python 3.10+. `python3 -m pip install -r requirements-build.txt` ثم `python3 tools/build_runtime.py`. PyInstaller يبني للنظام الحالي فقط؛ لا cross compilation. يكتب runtime/<platform>-<arch> وruntime.json ويعلن CPython صراحة. tools/sync_extension.py ينسخ المصدر والحزمة الحالية والتراخيص إلى الإضافة. داخل vscode-extension نفذ `npm ci` ثم `npm run package -- --out ../release/arab-lang-1.1.4.vsix`. لا تستخدم vsce publish قبل إزالة موانع RELEASE_STATUS_AR.md.

## الاختبارات
`python3 tests/run_tests.py` يُنتج JSON وجدولاً وتسجيلات فعلية. `npm run test:integration` داخل vscode-extension يستخدم Extension Host حقيقياً؛ يحتاج شاشة أو xvfb-run في Linux. لا تحذف المهلة لتخفي فشلاً. اختبارات واجهة التصوير تحتاج playwright (مذكور باعتماديات التطوير) ومنفذ CDP محلي 9223؛ لا تشغل جلسة تصحيح كهذه على شبكة عامة. حذف profiles الاختبارية آمن بعد إغلاق المحرر.
منظومة الاختبار لا تعادل اعتماد Windows أو كل أنظمة Linux. لقطة الطرفية تكشف حد RTL الذي يمنع اعتماد النشر في هذا الإصدار.
