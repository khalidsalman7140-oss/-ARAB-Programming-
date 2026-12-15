# إصلاحات 1.1.1

# Changelog | سجل التغييرات

## 1.1.1-preview / VSIX 1.1.1 — 2026-11-18
- الحفاظ على المحرك والإضافة والاختبارات السابقة، ونسخة احتياطية للشيفرة قبل التغيير.
- اكتشاف Python 3.10+ والتحقق الحقيقي من الإصدار والمسار وvenv/pip، مع منع fallback صامت للمسار المخصص التالف.
- أمر إعداد .arab-venv وإدارة المكتبات وفحص البيئة وشريط حالة.
- جسر بايثون: استورد، حمّل_ملف، اربط أسماء عربية، استدع بمعاملات موضعية ومسماة، وبيئة.
- مدير PyPI فعلي عبر pip في venv: خطة، ثبت، حدث، احذف، معلومات، اعرض، تحقق؛ يحمي بيئة النظام ويسجل لقطة إصدارات.
- فصل اعتماديات الأغلفة العلمية حسب ABI/platform؛ لا دعم وهمي لكل مكتبة.
- شعار PNG من SVG الأصلي، galleryBanner، README ثنائي اللغة قبل التثبيت، تحسينات الترحيب وWalkthrough، وتوثيق عربي/إنجليزي شامل.
- workflow بناء واختبار Linux/Windows ونشر preview عبر OIDC بعد تفويض مالك الحساب؛ لم ينفذ على حساب المستخدم هنا.
- اختبارات إضافية لاستيراد Python الفعلي وalias وkwargs وملفات .py واكتشاف venv وتثبيت PyPI/حذفه.
- قيود معلنة باقية: RTL/shaping الطرفية، Windows المحلي، النشر الحقيقي، وعدم الاستقلال عن Python.


---

# سجل التغييرات

## 1.1.0-rc.1 — 2026-11-14 (VSIX 1.1.0 prerelease)
إصلاح الإصدار القائم، لا إعادة إنشاء المشروع. الملكية والترخيص الأصليان محفوظان.

### تشغيل المحرر
استبدال مسار execFile/Output للبرامج بـ ProcessExecution وTask Terminal رسمية بمدخلات حقيقية، وسائط مستقلة، مجلد العمل الصحيح، ومخرجات باقية بعد الخروج. اختيار المحرك المخصص أولاً، وعدم تفعيل التنفيذي القديم تلقائياً. تصحيح الامتدادات ورسائل .arab، وفحص نص المستند الحالي عبر stdin، وقبول JSON الأخطاء عند exit=1، واشتراط الثقة.
### المحرك
UTF-8 strict وBOM اختياري، رموز تشكيل في المعرّفات، أرقام عربية وهندية وفاصل عشري عربي، إسناد قائمة/قاموس بالفهرس، أس يميني التجميع، اشتراط نهاية الجملة، فحص سياق التحكم، استيراد وحدات عرب محلية مع منع الدورات، تغليف الأخطاء بدل traceback، EOF واضح، منع استبدال مشروع موجود، إصلاح GUI variable وHTTP User-Agent.
### المكتبات
أسماء توزيعات Pillow/scikit-learn صحيحة، حدود إصدارات، عزل dependencies، تراجع عن فشل استيراد الغلاف، metadata وبصمات، مكتبة إحصاء بعرب. إيقاف pip الوهمي عبر executable frozen وإعلان القيد.
### التعلم والتوزيع
صفحة ترحيب RTL مع CSP ودون موارد ويب خارجية، إرشاد وأوامر وأمثلة وHover، إصلاح JSON قواعد التلوين وإعدادات اللغة الأصلية، حزمة Linux وVSIX ومثبتات جديدة وتقارير فعلية وبصمات ونسخة احتياطية.
### قيود مانعة للنشر
لا استقلال عن CPython، لا Windows مختبر، لا ضمان/حل كامل لتشكيل واتجاه العربية في Terminal. لا يُعلن الإصدار مستقراً أو جاهزاً للنشر العام.


## ملفات معدلة مقارنة بالنسخة السابقة
- .gitignore
- CHANGELOG.md
- README.md
- README_EN.md
- THIRD_PARTY_NOTICES.md
- arab/__init__.py
- arab/cli.py
- arab/interpreter.py
- arab/pkm.py
- docs/GUIDE_AR.md
- docs/INSTALL_AR.md
- docs/RELEASE_STATUS_AR.md
- install/install.ps1
- install/install.sh
- tests/test_distribution.py
- tools/build_runtime.py
- tools/test_clean_rootfs.py
- vscode-extension/README.md
- vscode-extension/THIRD_PARTY_NOTICES.md
- vscode-extension/docs/GUIDE_AR.md
- vscode-extension/docs/INSTALL_AR.md
- vscode-extension/docs/RELEASE_STATUS_AR.md
- vscode-extension/extension.js
- vscode-extension/media/welcome.html
- vscode-extension/package-lock.json
- vscode-extension/package.json
- vscode-extension/tests/integration.js
- vscode-extension/tests/run-vscode.js
- vscode-extension/welcome.js