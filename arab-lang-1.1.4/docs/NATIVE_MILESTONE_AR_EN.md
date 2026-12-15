# عرب — مرحلة المترجم وBytecode فوق 1.1.4-preview

> وثيقة تاريخية لمسار Bytecode؛ تفاصيل VSIX والإصدار الحالي في الدليل 1.1.6.

المالك والمؤسس: المهندس خالد سلمان. الحقوق لعام 2027. الترخيص في LICENSE.

## ما تغيّر فعلياً

بقي المسار `arab شغل` والإضافة وواجهات الحزم كما هي. أُضيف `arab ترجم` في CLI، ومترجم AST في `arab/bytecode.py`، وآلة مكدس C++17 في `native/vm.cpp`، وبناء CMake، واختبارات تنفيذ حقيقية. النسخة الأصلية من 1.1.4-preview حُفظت وقورنت بصماتها قبل تعديل نسخة العمل. لا تغيير لمعرّف الإضافة أو حزمة VSIX المرجعية؛ ليست حزمة نشر جديدة.

## الخريطة والفجوات

| المكوّن | الموجود | التقييم |
|---|---|---|
| `arab/lexer.py`, `parser.py` | توكنات عربية وإزاحة وAST | واجهة أمامية مشتركة؛ لم تُنقل إلى C++ |
| `arab/validation.py` | تحقق سياقي للعودة والتحكم بالحلقات | ليس فحص أنواع ساكناً |
| `arab/bytecode.py`, `native/` | ترجمة AST إلى تعليمات؛ تحميل وتشغيل أصلي | شريحة تشغيل فقط؛ لا LLVM أو WASM أو ربط تنفيذي لكل برنامج |
| `arab/interpreter.py`, `arab/stdlib/` | مسار التوافق: وحدات وأصناف واستثناءات وملفات وSQLite وتكامل خارجي | لا مساواة وظيفية بين المسارين |
| `arab/pkm.py`, `python_packages.py`, `farouq_bridge.py` | سجل وحزم وجسر Python، وفحص SHA-256 لملفات يديرها مدير الحزم | لا يساوي توقيع ناشر أو مستودعاً بعيداً موثوقاً أو lockfile متعدد المشاريع |
| `vscode-extension/` | Run بواسطة Task Terminal، تشخيص وتلوين وإكمال وترحيب؛ `run-view.js` عرض اختياري | عرض Webview ليس إصلاحاً لعارض Terminal؛ لا DAP أو تصحيح خطوات |
| `runtime/`, `install/`, `release/`, `.github/` | مثبتات مرجعية وحزمة CPython وحزمة VSIX وأتمتة إصدار | وجود ملفات Windows ليس إثبات اختبارها؛ لا نشر في هذه المرحلة |
| `tests/`, `tools/`, `reports/`, `licenses/` | اختبارات وأدلة وتراخيص محفوظة | نتائج قديمة ذات أسماء الإصدارات تخص تلك الإصدارات فقط؛ لا شهادة أمان أو مراجعة تراخيص شاملة |

## مرجع شريحة Bytecode

تتبع أولوية التعبيرات والإزاحة نفس Parser: `أو` ثم `و`، فالمقارنات والجمع والضرب والأس والأحادي والنداءات والفهرسة. يدعم المسار الأعداد `int64` بفحص تجاوز النطاق و`double` محدوداً، والمنطقيات، والنصوص، و`فارغ`، والقوائم غير القابلة للتعديل، والإغلاق المعجمي. يدعم الإسناد والشروط و`طالما` و`كرر` و`لكل` على قائمة أو نص و`تابع` و`توقف` والدوال و`أرجع`. النداءات المدمجة المباشرة: `اطبع` و`اسأل` و`طول`. طول النص وفهرسته بوحدات نقاط Unicode للنص الصحيح، وليس العناقيد الكتابية. تُرفض القواميس والأصناف والاستيراد والاستثناءات المصدرية في هذا المسار، ولا يُعاد توجيهها بصمت إلى المفسر. لا تعد هذه مواصفة اللغة النهائية.

التنسيق: `ARBC` ثم إصدار 1 في أربعة بايت little-endian، جدول نصوص UTF-8 مسبوق بأطوال u32، ثم وحدات بعدد u32. كل وحدة: معاملات (فهارس نصوص)، ثم تعليمات `(opcode:u8, line:u32, operand:i64)` little-endian، والوحدة صفر هي المدخل. مرجع أرقام التعليمات `OPS` و`Op`. السطر 0 للتعليمات المولدة والتشخيص قبل التنفيذ. يفحص القارئ الترويسة والمراجع والأطوال والتقطيع، وتفحص VM نقص المكدس وقت التنفيذ؛ هذا ليس تحقق تدفق Bytecode كاملاً ولا عزل أمني.

## بناء وتشغيل

```sh
mkdir -p release/native-linux-x64
c++ -std=c++17 -O2 -Wall -Wextra -Werror -pedantic native/vm.cpp -o release/native-linux-x64/arab-vm
python3 arab.py ترجم native/تجربة.arab تجربة.arbc
./release/native-linux-x64/arab-vm تجربة.arbc
python3 tests/run_tests.py
```

لا يستبدل أمر الترجمة ملفاً موجوداً. تُستخدم Python وقت قراءة وترجمة المصدر، وليس عند تشغيل ARBC. دالة `اسأل` تقرأ stdin الحقيقي، والمخرجات ترسل بترتيب Unicode المنطقي دون قلب. صحة البايتات لا تثبت تشكيل الطرفية أو اتجاهها. حزمة Linux صالحة في بيئة الاختبار (Ubuntu 24.04 x86-64) مع مكتبات النظام الموضحة في `reports/native-clean-rootfs.log`؛ ليست ثنائية ثابتة لجميع التوزيعات.

## قرارات وحدود

C++17 أتاح بناء المرحلة باستخدام GCC المتاح مع عزل VM عن CPython، وأعاد استعمال واجهة المصدر بدلاً من تكرار القواعد. تحرر C++ مدخلات ومكدس وبيانات عند انتهاء العملية؛ بيئات الإغلاق تبقى حتى نهاية التشغيل مع حدود تخصيص وعمق وخطوات، ولا يوجد GC دقيق أو قياس تسرب شامل أو حماية من كل استهلاك للموارد. لا تستخدم هذه المرحلة لتشغيل ملفات غير موثوقة. يتطلب التطوير التالي تحققاً ساكناً للمكدس، وتتبع جذور الإغلاقات وتحريرها، وتمريرات أنواع وIR واضحة، وتوافق أوسع قبل اختيار LLVM أو Cranelift. مسار التوافق يستطيع تنفيذ جسور النظام وPython بصلاحيات المستخدم؛ مراجعة منشأ الحزم مهمة قبل التثبيت. لم تُقَس مقارنة أداء بين اللغات.

## English summary

This milestone extends the existing 1.1.4-preview source with a deterministic AST-to-ARBC compiler and a C++17 stack VM. Python is required at compile time, but not to execute the supported compiled programs. The existing interpreter, package tooling, runtime, and VSIX are retained. Native execution is a tested subset, not a replacement for the existing language or an all-platform release. Arabic shaping and bidi in the Terminal renderer, native imports and exceptions, general GC, a static type checker, reproducible multi-file builds, DAP debugging, LLVM/Cranelift and WebAssembly remain incomplete. Windows and macOS acceptance and Marketplace publication were not performed.
