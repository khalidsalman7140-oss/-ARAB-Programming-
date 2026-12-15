# تقرير الإصدار / Release evidence — 1.1.4-preview

تحديث للمشروع القائم مع حفظ النسخة السابقة. الترخيص وهوية الناشر لم يتغيرا. المحرك شجري يعتمد على CPython، ولا يتطلب قالباً من Python لكتابة كود عرب.

| المجموعة / Suite | النتيجة / Result | الدليل / Evidence |
|---|---:|---|
| المحرك والحزم والتوزيع / Engine, packaging and distribution | 58 passed | unit-tests.json |
| VS Code 1.146.0 Linux x64، من VSIX مثبّت / installed VSIX | 18 passed | vscode-integration.json; vscode-114.log |
| Tk 8.6 + SQLite: رفض الصفر، حفظ 25، وإعادة فتح البيانات / desktop behavior | 3 checks passed | desktop-114.json |
| الفاروق / AlFarouqAI fresh venv | 8 passed | farouq-113.json (اسم الملف تاريخي؛ أعيد توليده) |
| pip lifecycle | 12 passed | pip-114.log |
| بيئة Linux معزولة / isolated Linux | 8 passed | clean-114.log |
| اكتشاف البيئة / resolver | 5 passed | resolver-114.log |
| أمثلة وكتل تعليمية / examples and docs | 38 executed | examples-1.1.2.json (اسم موروث؛ أعيد التنفيذ) |

أصلحت ثلاثة عيوب مباشرة: فقدان دقة الأعداد الصحيحة عند المرور عبر float، تغيير علامات الجدولة داخل النص الحرفي، وضعف تشخيص بعض المدخلات الرقمية. يوفر `نداء_خارجي` جسراً صريحاً لدوال عرب في أحداث Tk. تطبيق دفتر المصروفات يشغّل Tk فعلياً على شاشة Linux افتراضية؛ الأزرار تُستدعى عبر Tk في حلقة الأحداث وليس بمحاكاة SQLite أو الحساب. التثبيت النظيف والتحديث والإزالة على Linux ضمن مجموعة التوزيع. التقرير الهندسي متاح من زر الترحيب وقد اختُبر بالنقر. المحاولة الأولى لاختبار التقرير تعرّضت لإطار Webview أغلقه المحرر؛ سجّلنا المحاولة ثم عدّلنا انتظار إطار الاختبار وأعدنا تشغيل المجموعة.

The GUI test ran a real Tk loop on Xvfb and reopened the SQLite database to confirm persistence. It does not certify GUI glyph rendering or Windows. Local VSIX packaging, installation and feature tests do not imply Marketplace acceptance. Scoped checks for common secret patterns are not an exhaustive security audit. The bundled Linux runtime embeds CPython and excludes Tk; use source Python with Tk for the desktop app. No Windows/macOS acceptance, native runtime, new web framework, or live Marketplace publication was performed. OpenCV, PyTorch and TensorFlow are not advertised as tested integrations. The Arabic side panel is an optional reader, not a fix for the terminal renderer.
