# حالة الإصدار 1.1.3-preview | Release status

## التشغيل والعرض العربي — Terminal and Arabic display (1.1.3)

زر **Run** يُنفذ في **Integrated Terminal** ويستقبل الإدخال فيها. أمر **لغة عرب: تشغيل مع عرض عربي** يُنفّذ في الطرفية نفسها، ويعرض بالتوازي نسخة قراءة من نص البرنامج في لوحة تتولى اتصاله واتجاهه عبر عارض المتصفح، بدون عكس المحارف. الإدخال في Terminal دائماً. المعاينة اختيارية ولا تصلح عارض Terminal نفسه. سجل مؤقت محدود يُحذف عند اكتمال المهمة بصورة عادية، وليس سجلاً دائماً. لا تلتقط المعاينة كتابة العمليات الأبناء إلى واصف الملف مباشرة، ولا تحاكي ANSI. استعملها مع المحرك الحالي، أو محرك مخصص يدعم `شغل_بعرض`.

**Run** always executes in an interactive Integrated Terminal. **تشغيل مع عرض عربي** additionally mirrors Python-level stdout/stderr into a browser-rendered reading panel, without rewriting the original text. Enter input in Terminal. This does not alter or fix the built-in terminal renderer. The temporary transcript is bounded; direct subprocess/native writes and ANSI emulation are not supported by the reading view. The core interpreter remains CPython-based.

### المكتبات الجديدة / newly tested wrappers
- `مكتبة_الحساب_العلمي`: SciPy؛ `تكامل(قيم، نقاط)` و`مسافة(أ، ب)`.
- `مكتبة_طلبات_الويب`: Requests؛ `احصل` و`جيسون` و`أرسل_جيسون`. اختُبر GET وJSON عبر خادم محلي حقيقي؛ POST ليس ضمن التغطية المنفذة هنا.
- OpenCV وPyTorch وTensorFlow وFastAPI وFlask ليست أغلفة مدعومة أو مختبرة في هذا الإصدار. وجود جسر Python لا يساوي اعتماد توافقها.


تاريخ المراجعة: 2026-11-18. امتداد VS Code الرقمي: 1.1.3 مع pre-release. هذا تحديث للمشروع الحالي لا مشروع بديل. في طلب المتابعة الأخير اختير تكامل Python الصريح؛ **الاستقلال عن CPython غير موجود**.

## المنفذ
اكتشاف فعلي للمفسر وvenv/pip، إعداد بيئة معزولة، لوحة حالة وأوامر بيئة ومكتبات، جسر Python يستورد وحدات وملفات ويستدعي وظائف حقيقية مع أسماء عربية ومعاملات مسماة، وCLI عربي لحزم PyPI عبر pip الحقيقي في venv. الشعار الأصلي وgalleryBanner وREADME قبل التثبيت وWebview بعده محفوظة/محسنة. دليل عربي وإنجليزي وشروح للنشر والتحديث مضافة. النتائج الفعلية في reports/TEST_REPORT_AR.md، وليست وعداً بنتائج لم تنفذ.

## ما يزال غير محقق
- عرض عربي متصل واتجاه RTL كامل داخل عارض Integrated Terminal: مشكلة قبول بصرية معروفة، وليست مجرد ترميز. لا حل عكس/تزييف للحروف.
- اختبار Windows محلي فعلي وملف exe Windows جديد مختبر: لا بيئة Windows متاحة هنا. أُعدت scripts وCI فقط.
- نشر فعلي إلى حسابك أو تحديث جميع المستخدمين: لم يحدث؛ يلزم حساب الناشر وتفويض OIDC وشروط التحديث.
- توافق كل مكتبات Python وكل منصة/جهاز/هاتف: غير مضمون؛ المكتبات تتبع Python وABI والنظام واعتمادياتها.
- ملف lock قابل لإعادة البناء بالـ hashes وعمليات pip ذرية: غير منفذ. الملف الحالي لقطة إصدارات وpip check بعد التغيير.
- الإضافة ليست sandbox ولا محول كلام حر إلى شيفرة.

**ليس إصداراً مستقراً معتمداً للنشر العالمي.** لا ينبغي تحويل هذه القيود إلى عبارات تسويقية توهم اكتمالها.
