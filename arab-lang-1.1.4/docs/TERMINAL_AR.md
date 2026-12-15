# الطرفية والعربية: ترميز، خط، تشكيل، واتجاه

## التشغيل والعرض العربي — Terminal and Arabic display (1.1.4)

زر **Run** يُنفذ في **Integrated Terminal** ويستقبل الإدخال فيها. أمر **لغة عرب: تشغيل مع عرض عربي** يُنفّذ في الطرفية نفسها، ويعرض بالتوازي نسخة قراءة من نص البرنامج في لوحة تتولى اتصاله واتجاهه عبر عارض المتصفح، بدون عكس المحارف. الإدخال في Terminal دائماً. المعاينة اختيارية ولا تصلح عارض Terminal نفسه. سجل مؤقت محدود يُحذف عند اكتمال المهمة بصورة عادية، وليس سجلاً دائماً. لا تلتقط المعاينة كتابة العمليات الأبناء إلى واصف الملف مباشرة، ولا تحاكي ANSI. استعملها مع المحرك الحالي، أو محرك مخصص يدعم `شغل_بعرض`.

**Run** always executes in an interactive Integrated Terminal. **تشغيل مع عرض عربي** additionally mirrors Python-level stdout/stderr into a browser-rendered reading panel, without rewriting the original text. Enter input in Terminal. This does not alter or fix the built-in terminal renderer. The temporary transcript is bounded; direct subprocess/native writes and ANSI emulation are not supported by the reading view. The core interpreter remains CPython-based.

### المكتبات الجديدة / newly tested wrappers
- `مكتبة_الحساب_العلمي`: SciPy؛ `تكامل(قيم، نقاط)` و`مسافة(أ، ب)`.
- `مكتبة_طلبات_الويب`: Requests؛ `احصل` و`جيسون` و`أرسل_جيسون`. اختُبر GET وJSON عبر خادم محلي حقيقي؛ POST ليس ضمن التغطية المنفذة هنا.
- OpenCV وPyTorch وTensorFlow وFastAPI وFlask ليست أغلفة مدعومة أو مختبرة في هذا الإصدار. وجود جسر Python لا يساوي اعتماد توافقها.


## ما تغيّر فعلاً
زر Run ينشئ Task Terminal رسمية عبر ProcessExecution، بملف تنفيذي ووسائط مستقلة دون shell؛ لا تنفيذ لسلسلة shell ولا تجميع stdout. stdin/stdout/stderr موصولة بـ PTY الحقيقية. ملفات المصدر UTF-8 مع BOM اختياري. CLI يضبط streams إلى UTF-8 strict ويطلب SetConsoleCP/SetConsoleOutputCP(65001) في Windows؛ هذا الكود لم يُختبر على Windows هنا.
لم تُضف خوارزمية تعكس النص أو تحول العربية إلى Presentation Forms: ذلك يفسد النسخ والبحث والإدخال المختلط.

## التشخيص الصحيح
1. قارن ناتج التحويل إلى ملف UTF-8 مع النص المتوقع. U+FFFD أو ؟ بدلاً من أحرف أصلية قد يعني تلفاً/تحويلاً خاطئاً، ولا يصلحه خط.
2. إذا كانت البيانات صحيحة عند النسخ ولكن الرسم مفككاً، فالمشكلة في shaping/bidi/font. صحة البايتات لا تثبت سلامة الرسم.
3. شغّل examples/اختبار_الترميز.arab داخل Terminal، وأدخل عربية وأرقاماً مختلطة. راجع أيضاً reports/vscode-terminal.png وterminal-unicode.txt إن نجحت اختبارات هذه البيئة.

## الخطوط
DejaVu Sans Mono خيار monospace يدعم محارف عربية، وليس ضماناً للتشكيل/RTL. الصفحة الرسمية https://dejavu-fonts.github.io/ وتحميلها https://dejavu-fonts.github.io/Download.html . لا تتضمن الحزمة خطاً منسوخاً دون ترخيص. Linux Debian/Ubuntu: `sudo apt-get install fonts-dejavu-core`. Windows: نزّل ملفات الخط من المصدر الرسمي، ثم Install for current user؛ لا تثبّت ملفات من مصدر مجهول. اختَر الإعداد terminal.integrated.fontFamily بالقيمة `DejaVu Sans Mono` بعد تثبيته، وأعد فتح الطرفية. يمكن استخدام Noto Sans Arabic كخط احتياطي، لكنه ليس monospace مضموناً للطرفية.
الإضافة لا تستبدل خط المستخدم العام تلقائياً؛ تعيين خط غير مثبت قد يزيد المشكلة. لا يحتاج تمرير UTF-8 في مسار Run إلى تعديل PowerShell profile أو cmd registry.

## PowerShell وcmd
عند التشغيل اليدوي من PowerShell 5.1 قد يكون ترميز الأنابيب مختلفاً. يمكن ضبط جلسة فقط بواسطة install/terminal-utf8.ps1 (يحدد InputEncoding وOutputEncoding و$OutputEncoding دون تغيير profile). في cmd يمكن بدء الجلسة بـ chcp 65001. استخدام Terminal المباشر من الإضافة يتجاوز shell كوسيط للعملية، لكنه لا يتجاوز قيود renderer. لا تُفرض هذه الإعدادات على جهاز لم نختبره.

## حدود مثبتة وغير مثبتة
بيئة الاختبار Linux x64، لا Windows. لا يمكن اعتماد سلامة PowerShell/Command Prompt أو RTL عالمي دون اختبار فعلي على الأجهزة المستهدفة. قيود Terminal الشكلية المتبقية مانع نشر بحسب معيار الطلب، لا يُخفى باقتراح خط.
مرجع API: https://code.visualstudio.com/api/references/vscode-api#TerminalOptions
مرجع إعدادات الخط والرسم: https://code.visualstudio.com/docs/terminal/appearance
