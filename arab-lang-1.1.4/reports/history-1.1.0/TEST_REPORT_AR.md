# تقرير الاختبارات الفعلية

التاريخ 2026-11-14. لا يعتمد هذا التقرير نجاحات تاريخية من ملفات المشروع.

## ملخص قابل للتحقق
- اختبارات unittest الفعلية: 43، فشل 0، أخطاء 0.
- VS Code 1.146.0 على linux-x64: 12 اختبار تكامل، من النسخة المثبتة فعلياً من VSIX. API/PTY/Clipboard والنقر على زر Run حقيقية، لا mock.
- chroot نظيف: 8 اختبارات حقيقية بلا Python نظام؛ libpython داخل الحزمة ما زال موجوداً.
- أمثلة وكتل الدليل المشغلة: 25؛ التفاصيل والقيم الفعلية في examples.json.
- تثبيت VSIX: سجل CLI الحقيقي في vsix-install.log، وفحص المحتويات والتطابق في vsix-inventory.json.

## ما لا تعنيه كلمة PASS
اختبار النسخ من Terminal يثبت تطابق Unicode، ولا يثبت صحة شكل العربية. **معاينة vscode-terminal.png تكشف مشكلة RTL/shaping؛ معيار العرض المطلوب فاشل/غير محقق.**
**الاستقلال التقني عن Python غير محقق** رغم نجاح حزمة chroot. **Windows وmacOS والحد الأدنى VS Code 1.80 غير مختبرة**. اختبارات failure injection في مدير المكتبات معلّمة في المصدر؛ ليست تنزيل حزمة من إنترنت في بيئة نظيفة.

## محاولات لم تُخفَ
engine-first-attempt.log يسجل اختبارين فاشلين أولاً: تعارض كلمة احذف مع أسماء سمات المكتبة، واستخدام اختبار SQLite لاسم API غير موجود. أُصلح Parser وصُحح الاختبار لواجهة المشروع الحقيقية، ثم أعيد التنفيذ.
vscode-first-attempt.log يسجل اختفاء Terminal القصيرة ومشكلة قراءة/إرسال أثناء الاختبار. عولج المسار بـ ProcessExecution Task Terminal، وأزيلت selection قبل stdin. محاولة ثانية توقفت بسبب استعادة محرر غير محفوظ ونافذة حفظ؛ عُزل profile كل تشغيل ثم نجحت المحاولة الأخيرة. الملفات القديمة محفوظة لإظهار التسلسل لا باعتبارها نتائج الإصدار النهائي.

## جدول الاختبارات
طريقة التنفيذ لكل test مفصلة في JSON أو ملف الاختبار المشار إليه. المخرجات الفعلية كاملة في الملفات، والجدول يختصر الطويل.

| الاختبار | المتوقع | الفعلي | الحالة |
|---|---|---|---|
| test_distribution.DistributionTests.test_all_json_files | مطابقات assert الفعلية في test_distribution.DistributionTests.test_all_json_files | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_distribution.DistributionTests.test_frozen_without_python_path | 6 ثم 5.0 دون Python في PATH | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_distribution.DistributionTests.test_installer_does_not_replace_other_command | مطابقات assert الفعلية في test_distribution.DistributionTests.test_installer_does_not_replace_other_command | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_distribution.DistributionTests.test_installer_inside_source_rejected | مطابقات assert الفعلية في test_distribution.DistributionTests.test_installer_inside_source_rejected | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_distribution.DistributionTests.test_linux_install_run_upgrade_uninstall | تثبيت وتشغيل وتحديث وإزالة مع حفظ البيانات | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_arithmetic_digits | 14 و4.0 و512 | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_bom | مطابقات assert الفعلية في test_engine.EngineTests.test_bom | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_class | مطابقات assert الفعلية في test_engine.EngineTests.test_class | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_cli_arabic_path_input | مطابقات assert الفعلية في test_engine.EngineTests.test_cli_arabic_path_input | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_cli_check_stdin_error | مطابقات assert الفعلية في test_engine.EngineTests.test_cli_check_stdin_error | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_cli_invalid_utf8 | مطابقات assert الفعلية في test_engine.EngineTests.test_cli_invalid_utf8 | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_cli_missing_arg | مطابقات assert الفعلية في test_engine.EngineTests.test_cli_missing_arg | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_combining_marks | مطابقات assert الفعلية في test_engine.EngineTests.test_combining_marks | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_condition | مطابقات assert الفعلية في test_engine.EngineTests.test_condition | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_context_validation | مطابقات assert الفعلية في test_engine.EngineTests.test_context_validation | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_cyclic_import | مطابقات assert الفعلية في test_engine.EngineTests.test_cyclic_import | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_eof_is_error | مطابقات assert الفعلية في test_engine.EngineTests.test_eof_is_error | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_errors | مطابقات assert الفعلية في test_engine.EngineTests.test_errors | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_files | مطابقات assert الفعلية في test_engine.EngineTests.test_files | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_functions_closure | مطابقات assert الفعلية في test_engine.EngineTests.test_functions_closure | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_input | مطابقة بيانات stdin الفعلية | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_lists_dicts | مطابقات assert الفعلية في test_engine.EngineTests.test_lists_dicts | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_loops | مطابقات assert الفعلية في test_engine.EngineTests.test_loops | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_module_import | 6 8 من دوال وحدة محلية | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_network_json | مطابقات assert الفعلية في test_engine.EngineTests.test_network_json | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_random_time | مطابقات assert الفعلية في test_engine.EngineTests.test_random_time | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_recursive | مطابقات assert الفعلية في test_engine.EngineTests.test_recursive | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_short_circuit | مطابقات assert الفعلية في test_engine.EngineTests.test_short_circuit | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_sqlite | عرب مقروءة من SQLite | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_statement_separator | مطابقات assert الفعلية في test_engine.EngineTests.test_statement_separator | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_stdlib_math_text | مطابقات assert الفعلية في test_engine.EngineTests.test_stdlib_math_text | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_try | مطابقات assert الفعلية في test_engine.EngineTests.test_try | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_unicode_exact | نص عربي/إنجليزي/أرقام مطابق حرفياً | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_engine.EngineTests.test_variables_types | مطابقات assert الفعلية في test_engine.EngineTests.test_variables_types | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_corruption_detected | مطابقات assert الفعلية في test_packages.PackageTests.test_corruption_detected | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_distribution_names_versions | مطابقات assert الفعلية في test_packages.PackageTests.test_distribution_names_versions | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_failed_import_rolls_back | مطابقات assert الفعلية في test_packages.PackageTests.test_failed_import_rolls_back | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_frozen_scientific_install_rejected | مطابقات assert الفعلية في test_packages.PackageTests.test_frozen_scientific_install_rejected | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_native_lifecycle | مطابقات assert الفعلية في test_packages.PackageTests.test_native_lifecycle | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_pip_failure_is_reported | مطابقات assert الفعلية في test_packages.PackageTests.test_pip_failure_is_reported | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_scientific_bridges_real_results | NumPy=6، Pandas=6، تنبؤ=8، حجم صورة=6، PNG حقيقي | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_unknown_rejected | مطابقات assert الفعلية في test_packages.PackageTests.test_unknown_rejected | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| test_packages.PackageTests.test_update_missing | مطابقات assert الفعلية في test_packages.PackageTests.test_update_missing | اكتمل التنفيذ والمطابقات؛ راجع JSON والمصدر | PASS |
| التعرف على .arab | languageId=arab | arab | PASS |
| Run يفتح Integrated Terminal ويقبل stdin | ظهور الاسم ثم إدخال عربي ومخرجات مطابقة | الاسم: خالد ١۲<br>أهلاً خالد ١۲<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br><br><br><br><br><br><br><br><br><br> | PASS |
| إعادة التشغيل ليست نتيجة ثابتة | إدخال آخر يغير المخرجات في عملية جديدة | الاسم: سلمان ٤۲<br>أهلاً سلمان ٤۲<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br><br><br><br><br><br><br><br><br><br><br> | PASS |
| تشغيل المسار ذي الرموز والمسافات دون shell injection | طباعة ملف فعلي اسمه يحتوي العربية والاقتباس | مسار آمن ۷<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br><br> | PASS |
| cwd هو مجلد البرنامج | قراءة ملف نسبي عربي فعلي | محتوى محلي<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br><br> | PASS |
| أخطاء التنفيذ داخل Terminal | خطأ قسمة على صفر لا traceback | خطأ في السطر 1: قسمة على صفر<br><br> *  The terminal process "/home/user/arab-audit/installed-extensions/khalidsalman.arab-lang-1.1.0/runtime/linux-x64/arab 'شغل', '/tmp/عرب مسار عربي cMvRm2/خطأ.arab'" failed to launch (exit code: 1). <br> *  Press any key to close the terminal. <br><br><br><br><br><br><br> | PASS |
| تشخيص النص غير المحفوظ وexit=1 | تشخيص خطأ مصدره النص الحالي لا القرص | ['تعبير غير متوقع: :'] | PASS |
| الإكمال التلقائي | اقتراح اطبع ومكتبة الإحصاء | 51 اقتراحاً | PASS |
| Hover | شرح اطبع من الإضافة | [{"contents":[{}],"range":[{"line":0,"character":0},{"line":0,"character":4}]}] | PASS |
| زر Run الفعلي أعلى المحرر | نقرة على editor/title تنشئ Terminal وتنفذ البرنامج | النقرة نفذت الكود ١٢۳<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br> | PASS |
| صفحة الترحيب RTL وأزرار التعليم | Webview فعلية مع CSP وdir=rtl | Webview حقيقية RTL؛ الأزرار والمكتبات ظاهرة | PASS |
| أوامر الترحيب والتوثيق والأمثلة مسجلة | الأوامر المطلوبة متاحة | 8 أوامر مسجلة والدليل فُتح | PASS |
| الإصدار دون Python مثبت | {'code': 0, 'contains': '1.1.0-rc.1'} | {'code': 0, 'stdout': 'عرب 1.1.0-rc.1\n', 'stderr': ''} | PASS |
| برنامج شامل داخل rootfs نظيف | {'code': 0, 'contains': 'المجموع: 15'} | {'code': 0, 'stdout': 'اسمك: أدخل حداً صحيحاً موجباً: أهلاً خالد المجموع: 15\n1 عرب\n', 'stderr': ''} | PASS |
| UTF-8 مع locale=C | {'code': 0, 'contains': 'وصل: عرب English ١۲'} | {'code': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، ! 😀\n9\nأدخل نصاً عربياً: وصل: عرب English ١۲\n', 'stderr': ''} | PASS |
| تثبيت مكتبة عرب في rootfs | {'code': 0, 'contains': 'تم تثبيت'} | {'code': 0, 'stdout': 'تم تثبيت مكتبة "مكتبة_الإحصاء" الإصدار 1.0.0\n', 'stderr': ''} | PASS |
| استيراد مكتبة عرب في rootfs | {'code': 0, 'contains': '6\n5.0'} | {'code': 0, 'stdout': '6\n5.0\n', 'stderr': ''} | PASS |
| فحص المكتبات في rootfs | {'code': 0, 'contains': 'سليمة'} | {'code': 0, 'stdout': '[سليمة] مكتبة_الإحصاء — 1.0.0\nكل المكتبات المثبتة سليمة.\n', 'stderr': ''} | PASS |
| SQLite في rootfs | {'code': 0, 'contains': 'سارة'} | {'code': 0, 'stdout': 'الطالب: خالد - العمر: 20\nالطالب: سارة - العمر: 19\n', 'stderr': ''} | PASS |
| علمية غير مضمّنة تفشل بوضوح | {'code': 1, 'contains': 'لا يمكن تثبيتها'} | {'code': 1, 'stdout': 'هذه مكتبة Python اختيارية لا يمكن تثبيتها في الحزمة التنفيذية الحالية. استخدم بيئة تطوير Python، أو مكتبة_الإحصاء المكتوبة بعرب.\n', 'stderr': ''} | PASS |
| examples/أخطاء.arab | exit=0 | {'exit_code': 0, 'stdout': 'تم التقاط الخطأ: خطأ في السطر 3: قسمة على صفر\nخطأ متوقع: خطأ في السطر 9: الاسم "متغير_غير_موجود" غير معرّف\n', 'stderr': ''} | PASS |
| examples/أصناف.arab | exit=0 | {'exit_code': 0, 'stdout': 'الطالب: خالد عمره: 20\n', 'stderr': ''} | PASS |
| examples/اختبار.يمن | exit=0 | {'exit_code': 0, 'stdout': 'السلام عليكم\nأهلاً بك يا أحمد\n', 'stderr': ''} | PASS |
| examples/اختبار_الترميز.arab | exit=0 | {'exit_code': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، ! 😀\n9\nأدخل نصاً عربياً: وصل: نص عربي English ١۲\n', 'stderr': ''} | PASS |
| examples/القواعد_الجديدة.arab | exit=0 | {'exit_code': 0, 'stdout': 'العمر مناسب\nلغة عرب\nلغة عرب\nلغة عرب\nالنتيجة: 30\n', 'stderr': ''} | PASS |
| examples/برنامج_شامل.arab | exit=0 | {'exit_code': 0, 'stdout': 'اسمك: أدخل حداً صحيحاً موجباً: أهلاً خالد المجموع: 15\n1 عرب\n', 'stderr': ''} | PASS |
| examples/تعلم_آلي.arab | exit=0 | {'exit_code': 0, 'stdout': 'النموذج المتعلم: ص = 1.9945454545454546 * س + 1.0345454545454544\nتنبؤ عند س=20: 40.92545454545454\n', 'stderr': ''} | PASS |
| examples/حاسبة.arab | exit=0 | {'exit_code': 0, 'stdout': '10 + 20 = 30\nمضروب 5 = 120\nعدّ: 0\nعدّ: 1\nعدّ: 2\nرقم: 1\nرقم: 3\nجذر 25 = 5.0\n2 أس 10 = 1024\n', 'stderr': ''} | PASS |
| examples/قاعدة_بيانات.arab | exit=0 | {'exit_code': 0, 'stdout': 'الطالب: خالد - العمر: 20\nالطالب: سارة - العمر: 19\n', 'stderr': ''} | PASS |
| examples/مرحبا.arab | exit=0 | {'exit_code': 0, 'stdout': 'السلام عليكم\nأهلاً بك يا أحمد\n', 'stderr': ''} | PASS |
| examples/مكتبات_عالمية.arab | exit=0 | {'exit_code': 0, 'stdout': 'المتوسط: 2.5\nالمجموع: 10.0\nالأكبر: 4.0\nمجموع الأعمار: 39.0\n', 'stderr': ''} | PASS |
| examples/مكتبة_الإحصاء.arab | exit=0 | {'exit_code': 0, 'stdout': '6\n5.0\n', 'stderr': ''} | PASS |
| examples/ملفات.arab | exit=0 | {'exit_code': 0, 'stdout': 'محتوى الملف:\nمرحبا من لغة عرب\nسطر ثانٍ\nالملف موجود: True\n', 'stderr': ''} | PASS |
| examples/وحدات/الرئيسي.arab | exit=0 | {'exit_code': 0, 'stdout': '18\n', 'stderr': ''} | PASS |
| examples/وحدات/حساب.arab | exit=0 | {'exit_code': 0, 'stdout': '', 'stderr': ''} | PASS |
| GUIDE_AR.md block 1 | exit=0 | {'exit_code': 0, 'stdout': 'ما اسمك؟ مرحباً يا ٥\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 2 | exit=0 | {'exit_code': 0, 'stdout': 'عرب 22 عدد منطقي\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 3 | exit=0 | {'exit_code': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، !\nأدخل رقماً: 6\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 4 | exit=0 | {'exit_code': 0, 'stdout': 'ناجح\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 5 | exit=0 | {'exit_code': 0, 'stdout': '1\n2\n3\n1\n3\nعرب\nعرب\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 6 | exit=0 | {'exit_code': 0, 'stdout': '30\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 7 | exit=0 | {'exit_code': 0, 'stdout': '9 خالد 3\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 8 | exit=0 | {'exit_code': 0, 'stdout': 'مرحباً خالد\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 9 | exit=0 | {'exit_code': 0, 'stdout': 'خطأ في السطر 2: قسمة على صفر\n', 'stderr': ''} | PASS |
| GUIDE_AR.md block 10 | exit=0 | {'exit_code': 0, 'stdout': '9.0 لغة عرب\n', 'stderr': ''} | PASS |

## اختبارات قبول لم تنجح أو لم تنفذ
| المعيار | النتيجة |
|---|---|
| تشكيل واتجاه عربي كامل داخل الطرفية | غير محقق بصرياً رغم تطابق النص المنسوخ |
| محرك لا يستخدم CPython | غير محقق |
| تثبيت وتشغيل فعلي على Windows وPowerShell وcmd | لم ينفذ |
| محرك macOS وتوقيعه | لم ينفذ |
| GUI/Tkinter من الحزمة التنفيذية | غير متاح؛ Tk غير مضمّن |
| تشغيل كل أوامر الترحيب عبر حوارات الحفظ والاختيار يدوياً | الأوامر مسجلة، الصفحة والدليل فتحا؛ جميع الحوارات ليست مختبرة |
| تدقيق اختراق/قانوني شامل | لم ينفذ؛ فحص الأنماط والجرد فقط |

القرار: **غير جاهز للنشر العام؛ لا يعتبر الطلب منجزاً بالكامل**. راجع docs/RELEASE_STATUS_AR.md.
