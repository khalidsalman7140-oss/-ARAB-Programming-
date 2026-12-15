# عرب · ARAB Programming Language


**1.1.6-preview:** Run يفتح صفحة المخرجات التفاعلية تلقائياً. راجع `docs/COMPLETE_GUIDE_116.md`؛ الفقرات المؤرخة أدناه تصف الإصدارات السابقة.
## التشغيل والعرض العربي — Terminal and Arabic display (1.1.4)

زر **Run** يُنفذ في **Integrated Terminal** ويستقبل الإدخال فيها. أمر **لغة عرب: تشغيل مع عرض عربي** يُنفّذ في الطرفية نفسها، ويعرض بالتوازي نسخة قراءة من نص البرنامج في لوحة تتولى اتصاله واتجاهه عبر عارض المتصفح، بدون عكس المحارف. الإدخال في Terminal دائماً. المعاينة اختيارية ولا تصلح عارض Terminal نفسه. سجل مؤقت محدود يُحذف عند اكتمال المهمة بصورة عادية، وليس سجلاً دائماً. لا تلتقط المعاينة كتابة العمليات الأبناء إلى واصف الملف مباشرة، ولا تحاكي ANSI. استعملها مع المحرك الحالي، أو محرك مخصص يدعم `شغل_بعرض`.

**Run** always executes in an interactive Integrated Terminal. **تشغيل مع عرض عربي** additionally mirrors Python-level stdout/stderr into a browser-rendered reading panel, without rewriting the original text. Enter input in Terminal. This does not alter or fix the built-in terminal renderer. The temporary transcript is bounded; direct subprocess/native writes and ANSI emulation are not supported by the reading view. The core interpreter remains CPython-based.

### المكتبات الجديدة / newly tested wrappers
- `مكتبة_الحساب_العلمي`: SciPy؛ `تكامل(قيم، نقاط)` و`مسافة(أ، ب)`.
- `مكتبة_طلبات_الويب`: Requests؛ `احصل` و`جيسون` و`أرسل_جيسون`. اختُبر GET وJSON عبر خادم محلي حقيقي؛ POST ليس ضمن التغطية المنفذة هنا.
- OpenCV وPyTorch وTensorFlow وFastAPI وFlask ليست أغلفة مدعومة أو مختبرة في هذا الإصدار. وجود جسر Python لا يساوي اعتماد توافقها.



**1.1.4 · PREVIEW — برمجة عربية، تشغيل تفاعلي، وتكامل Python حقيقي.**

عرب لغة بقواعد ومحلل ومفسّر AST خاص بها، مكتوب بـ Python. ليست محركاً مستقلاً عن CPython، ولا تحول الكلام الحر إلى برامج. راجع القيود قبل التثبيت.

## قبل التثبيت | Before installing

| العربية | English |
|---|---|
| VS Code 1.80+ وفق المانيفست؛ الإصدار المختبر في التقرير | VS Code 1.80+ declared; actual test version in reports |
| Python 3.10+ وvenv/pip للمكتبات العلمية | Python 3.10+ with venv/pip for scientific packages |
| حزمة Linux تضم CPython كخيار احتياطي | Linux bundle embeds CPython as fallback |
| Windows وmacOS غير معتمدين باختبار محلي شامل | Windows/macOS not locally acceptance-tested |
| مشكلة تشكيل/اتجاه العربية في Terminal لم تُحل كلياً | Integrated Terminal Arabic shaping/RTL remains a blocker |
| مساحة عمل موثوقة وإنترنت لتثبيت المكتبات | Trusted workspace; internet for package installation |

## خطوات البداية | Quick start

1. ثبّت الإضافة ثم افتح مجلد مشروع موثوق. / Install, then open a trusted project folder.
2. شغّل **لغة عرب: إعداد بيئة Python**؛ ينشئ `.arab-venv` ويتحقق من البيئة. / Create and verify an isolated environment.
3. أنشئ واحفظ `hello.arab`، ثم اضغط ▷ في شريط المحرر. / Save a file and press Run.
4. أدخل إجاباتك في **Terminal**، وليس Output. / Input/output use a real integrated Task Terminal.

```arab
اجعل الاسم = اسأل("ما اسمك؟ ")
اطبع("مرحباً يا", الاسم)
```

## تكامل فعلي | Actual interoperability

```arab
استورد بايثون باسم ب
اجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"})
اطبع(ر.جذر(٨١))
```

يعيد `9.0` من math.sqrt الحقيقي. لا يُعلن دعم API لم تُنفذ. / Calls real Python math.sqrt; no fabricated output.

## المكتبات قبل تثبيتها | Understand libraries first

أمر **إدارة المكتبات بالعربية** يعرض الوظيفة والمتطلبات ثم معلومات/تثبيت/تحديث/حذف. NumPy للمصفوفات، Pandas للجداول، Matplotlib لرسوم PNG، Pillow للصور، scikit-learn للانحدار الخطي، والإحصاء مصدر عرب بلا اعتماديات. تحتاج العلمية Python افتراضياً؛ الحزمة frozen ليست بيئة pip.

The library picker describes each wrapper before installation. General PyPI management uses the selected venv and real pip, not a simulated registry. Compatibility with every third-party package is **not** claimed.

## التعليم والتوثيق | Documentation

- [الدليل العربي الكامل](docs/GUIDE_AR.md)
- [Complete English guide](docs/GUIDE_EN.md)
- [مرجع عربي وإنجليزي في ملف واحد](docs/GUIDE_BILINGUAL.md)
- [النشر والتحديث / Publishing & updates](docs/PUBLISH_AR_EN.md)
- [حالة الإصدار والقيود / Release status](docs/RELEASE_STATUS_AR.md)

بعد التثبيت تظهر صفحة عربية بتصميم RTL، أزرار البداية والبيئة والمكتبات، وWalkthrough. لا يمكن للإضافة تنفيذ إشعار قبل تثبيتها؛ هذه الصفحة هي تعليمات ما قبل التثبيت. لا تغيّر الإضافة خلفية المحرر العامة أو خط الطرفية دون إذن.

## التحديث والأمان | Updates & safety

الهوية محفوظة `KhalidSalman.arab-lang`. لا يحدث نشر دون تفويض الناشر، ولا يُضمن وصول preview تلقائياً لجميع المستخدمين. البرامج والمكتبات تعمل بصلاحياتك؛ ليست sandbox. لا تثبيت صامت لمكتبات ولا telemetry في صفحة الترحيب.

Publisher authorization, a higher published version, channel and user auto-update settings govern updates. This candidate has **not been published** by this session. Original ownership and LICENSE remain unchanged. Third-party projects retain their licenses.


## Source build
`python -m pip install -r requirements-build.txt` → `python tools/build_runtime.py` → `python tools/sync_extension.py`. Then `npm ci` and `npm run package -- --out ../release/arab-lang-1.1.4.vsix` in vscode-extension.

## عرب × الفاروق
من الترحيب اختر **إعداد مكتبة الفاروق المحلية**، ثم افتح مثال «الفاروق». يستخدم `alfarouqai==0.3.0a2` في venv. الوظائف المعتمدة هنا محلية: تحليل نص، معالجة عربية دون تجذير، قراءة TXT، تحليل CSV، بحث لفظي، وإخفاء أنماط. لا تحميل نماذج أو تشغيل خدمات خارجية تلقائياً. [الدليل](docs/FAROUQ_AR.md).
