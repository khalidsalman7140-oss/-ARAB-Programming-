# معمارية عرب / ARAB architecture

Lexer → Parser → AST → validation → Interpreter → CLI. `stdlib` ينفذ واجهات النظام والمكتبات، و`pkm.py` يحتفظ بالسجل، و`python_packages.py` يتخاطب مع pip. تكتشف الإضافة البيئة وتنفذ CLI عبر ProcessExecution، والفحص له قناة منفصلة تعتمد JSON. قارئ العرض منفصل ولا يملك تنفيذ الأوامر؛ يعرض نص السجل كـ textContent.

## مسار الاستقلال التقني (غير منفذ)
البديل المقترح محرك Rust ينفذ شجرة مستقلة أو bytecode بعد تثبيت دلالات AST، مع إبقاء محرك CPython مرجع توافق. البديل الأسرع Go يبسّط توزيع الملفات التنفيذية لكنه لا يحل وحده مطابقة الأعداد الصحيحة غير محدودة الحجم والربط مع امتدادات Python. الخطوات المطلوبة: توثيق قواعد وقيم وتقييم النطاقات والأخطاء؛ مجموعة عينات تفاضلية؛ Lexer/Parser ومشغّل بلا Python؛ فصل جسر CPython كاعتماد اختياري عبر بروتوكول محدد؛ اختبار النظامين خارج البيئة الحالية. لا يوجد محرك Rust/Go قابل للتنفيذ في هذا الإصدار ولا ندعي تنفيذه.

The current lexer/parser and interpreter are language-specific, not a textual Python translator. CPython remains the execution host. A native runtime is future work: establish semantic fixtures, port front end and runtime, then make Python interoperability an optional out-of-process service with a versioned protocol. Do not advertise independence until core programs run without any Python process or library.
