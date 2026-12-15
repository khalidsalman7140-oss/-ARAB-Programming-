# مكونات خارجية وتراخيصها

LICENSE الجذري وLICENSE الإضافة محفوظان من الأصل. لا يُنسب CPython أو المكتبات الخارجية إلى مؤلف عرب.

- CPython 3.12.3 داخل حزمة Linux: ترخيص PSF وملاحظات الجهات المذكورة في licenses/python3.12-copyright.txt. هذه نسخة معلومات Debian المحلية؛ يلزم إكمال تدقيق إعادة التوزيع لكل منصة قبل النشر العام.
- packaging 26.3 داخل المصدر المضمّن وruntime: BSD-2-Clause أو Apache-2.0؛ النصوص الفعلية تحت licenses/packaging.
- PyInstaller 6.22.3: bootloader مستخدم في الحزمة؛ GPL مع استثناء توزيع bootloader المبيّن في licenses/pyinstaller/COPYING.txt؛ لا يُفرض ترخيص المشروع MIT على أداة البناء.
- typing_extensions: ترخيص PSF؛ النص الفعلي في licenses/typing_extensions.
- Python stdlib يتصل بمكتبات OpenSSL وzlib وSQLite وlibffi وbzip2 وliblzma وExpat؛ أُرفقت إشعارات حزم النظام الفعلية المتاحة. libreadline مستبعد من البناء لتجنب شحن تبعية GPL غير ضرورية.
- NumPy وPandas وMatplotlib وPillow وscikit-learn غير مضمّنة كحزم في ZIP/VSIX؛ الأغلفة الأصلية فقط محفوظة. تثبيتها اختيارياً يجلب تراخيصها وشروطها المنفصلة. أُجريت اختبارات على النسخ المسجلة في reports/environment.json. لا يُدعى أن ترخيص عرب يملكها أو يستبدل تراخيصها.
- VS Code وElectron وPlaywright وvsce وnpm أدوات تطوير/اختبار لا تُضمّن node_modules أو نسخة المحرر في التوزيع. يجب مراجعة تراخيص نسخ البناء في كل إصدار.
- أي ملفات ثنائية تاريخية داخل backups/original.rar غير معتمدة وغير مُثبتة تلقائياً؛ بقيت نسخة خاصة لصاحب المشروع كما زوّدنا بها، ولا تعني الموافقة على إعادة نشرها للعالم دون تدقيق.

هذا جرد تقني وليس رأياً قانونياً أو اعتماداً نهائياً لتراخيص كل مكوّن عابر؛ مراجعة نشر مستقلة مطلوبة قبل الإطلاق العام.


## 1.1.1 Python integration
The new bridge imports user-installed Python modules; it does not copy or relicense all of PyPI. Users must review third-party licenses before distribution. The icon PNG is a rasterization of the project's existing SVG, not a new ownership claim. Build tools and GitHub Actions are not runtime guarantees.

AlFarouqAI 0.3.0a2 is downloaded separately on explicit request, Apache-2.0. Its package code is not vendored. License notices are included for reference. https://pypi.org/project/alfarouqai/0.3.0a2/
