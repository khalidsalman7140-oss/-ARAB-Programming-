# تقرير الإصلاحات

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


## قائمة الملفات المعدلة من الأصل

- README.md
- README_EN.md
- arab/__init__.py
- arab/cli.py
- arab/interpreter.py
- arab/lexer.py
- arab/parser.py
- arab/pkm.py
- arab/stdlib/الشبكات.py
- arab/stdlib/الواجهات.py
- arab.py
- bin/arab
- bin/arab.bat
- bin/عرب
- bin/عرب.bat
- build_engine.bat
- docs/تقرير_الاختبارات.md
- docs/دليل_اللغة_عرب.md
- install/إزالة_التثبيت.bat
- install/مثبت_لينكس.sh
- install/مثبت_ويندوز.bat
- vscode-extension/extension.js
- vscode-extension/language-configuration.json
- vscode-extension/package.json
- vscode-extension/snippets/arab.json
- vscode-extension/syntaxes/arab.tmLanguage.json

جميع التغييرات النصية المقارنة في changes.patch. الأصل الكامل في backups/original-arab-lang.rar. لا استقلال عن CPython ولا حل كامل لرسم RTL؛ راجع RELEASE_STATUS_AR.md.
