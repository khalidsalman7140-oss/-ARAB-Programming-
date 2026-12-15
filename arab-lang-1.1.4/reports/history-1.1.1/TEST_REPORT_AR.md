# تقرير الإصلاحات والاختبارات — عرب 1.1.1-preview

التاريخ: 2026-11-18. يواصل هذا الإصدار العمل الموجود ويحافظ على اختباراته، ولا ينشئ لغة بديلة. موافقة المستخدم الأخيرة ركزت على تكامل Python؛ لذلك لا يوجد ادعاء استقلال تقني.

## ما تغير فعلياً
- البحث الحقيقي عن Python 3.10+ والتحقق من sys.executable/version/venv/pip، ومسار مخصص تالف لا يتحول سراً إلى بيئة أخرى.
- إنشاء .arab-venv من داخل الإضافة، اختيارها للمشروع، إظهار البيئة، وإدارة المكتبات من أوامر عربية؛ دون تثبيت صامت أو تعديل Python النظام.
- جسر بايثون يستورد وحدات وملفات .py، ويربط API موجودة بأسماء عربية، ويستدعي دوال حقيقية بوسائط موضعية ومسماة. لا ترجمة كلام حر أو اختلاق دوال.
- CLI لحزم Python يستخدم pip الحقيقي: خطة/تثبيت/معلومات/تحديث/تحقق/حذف، داخل venv فقط للتعديلات. يسجل لقطة إصدارات لا hash-lock كاملاً؛ pip ليس ذرياً ولا يُدعى rollback للاعتماديات بعد فشل check.
- أغلفة علمية تثبت اعتمادياتها داخل venv المختارة؛ fallback خارجها مفصول بحسب ABI/platform وبصمة البيئة.
- صفحة README قبل التثبيت بالعربية والإنجليزية، الشعار الأصلي بصيغة PNG وgalleryBanner، ترحيب RTL وWalkthrough ودليلان تفصيليان ومرجع ثنائي اللغة.
- CI لبناء Linux/Windows ونشر preview عبر OIDC بعد تفويض الحساب وموافقة البيئة. وجوده لا يثبت تشغيله أو النشر الفعلي.

## النتائج المنفذة
- unit: **52 ناجحة**.
- python_resolution: **5 ناجحة**.
- real_pip_lifecycle: **12 ناجحة**.
- vscode_integration: **15 ناجحة**.
- examples_and_docs: **38 ناجحة**.
- clean_linux_rootfs: **8 ناجحة**.

الاختبار داخل VS Code 1.146.0 على Linux x64، من **VSIX المثبّت فعلياً**. شمل الأمر إنشاء بيئة venv حقيقية من الواجهة، والتحقق من pip والمسار، وتشغيل جسر math، والنقر على Run وإدخال بيانات عربية وإعادة التنفيذ بأسماء مختلفة، ومسارات عربية/مسافات/اقتباسات، والأخطاء والتشخيص غير المحفوظ والإكمال وHover وصفحة الترحيب والدليلين.

تثبيت PyPI ليس mock: أُنشئت venv جديدة، ثُبتت متطلبات المحرك وcolorama من فهرس عام فعلي، جرى الاستيراد والاستخدام من عرب ثم التحديث والتحقق والحذف وإثبات زوالها. وثُبتت NumPy وPillow من أغلفتهما داخل venv الجديدة واستُخدمتا في برنامج عرب بنتائج حساب وصورة حقيقية. الاختبارات القديمة التي تحقن فشل pip مميزة في مصدرها؛ ليست بديلاً لهذا الاختبار الشبكي.

## أمثلة فعلية مسجلة
- math.sqrt(81) عن طريق الاسم العربي جذر أعاد 9.0، وfactorial(5) أعاد 120.
- نسخة colorama المستوردة من عرب كانت 0.4.6، ثم غابت الوحدة بعد uninstall.
- NumPy جمع [1,2,3] أعاد 6.0؛ تغيير حجم صورة Pillow أعطى عرضاً 6.
- طرفية الإضافة أعادت أهلاً خالد ١۲ ثم أهلاً سلمان ٤۲ عند تغيير المدخل؛ لا ناتج تجريبي ثابت.

## جدول الحالات
| الاختبار | الطريقة | المتوقع | الفعلي | النتيجة |
|---|---|---|---|---|
| test_distribution.DistributionTests.test_all_json_files | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_distribution.DistributionTests.test_frozen_without_python_path | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_distribution.DistributionTests.test_installer_does_not_replace_other_command | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_distribution.DistributionTests.test_installer_inside_source_rejected | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_distribution.DistributionTests.test_linux_install_run_upgrade_uninstall | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_arithmetic_digits | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_bom | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_class | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_cli_arabic_path_input | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_cli_check_stdin_error | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_cli_invalid_utf8 | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_cli_missing_arg | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_combining_marks | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_condition | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_context_validation | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_cyclic_import | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_eof_is_error | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_errors | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_files | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_functions_closure | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_input | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_lists_dicts | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_loops | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_module_import | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_network_json | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_random_time | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_recursive | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_short_circuit | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_sqlite | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_statement_separator | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_stdlib_math_text | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_try | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_unicode_exact | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_engine.EngineTests.test_variables_types | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_corruption_detected | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_distribution_names_versions | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_failed_import_rolls_back | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_frozen_scientific_install_rejected | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_native_lifecycle | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_pip_failure_is_reported | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_scientific_bridges_real_results | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_unknown_rejected | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_packages.PackageTests.test_update_missing | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_arabic_aliases | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_environment_json | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_invalid_alias_rejected | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_invalid_requirement | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_keywords | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_no_global_pip_mutation | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_python_exceptions_not_hidden | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_python_file | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| test_python_bridge.PythonBridgeTests.test_real_python_module | unittest الفعلي في ملفه | مطابقة assertions بالقيم المعينة في المصدر | نجحت المطابقات؛ stdout الفعلي في unit-tests.json | PASS |
| اكتشاف Python الحقيقي تلقائياً | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | مسار فعلي وإصدار 3.10+، لا تخمين | {'executable': '/usr/bin/python3', 'args': ['-X', 'utf8', '-u', '/home/user/arab-next/installed-extensions/khalidsalman.arab-lang-1.1.1/engine-source/arab.py'], 'cwd': '/home/user/arab-next/installed-extensions/khalidsalman.arab-lang-1.1.1/engine-source', 'kind': 'python', 'info': {'executable': '/usr/bin/python3', 'version': [3, 12, 3], 'venv': False, 'pip': True}, 'env': {}} | PASS |
| إنشاء venv من أمر الإضافة والتحقق من pip | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | بيئة .arab-venv حقيقية مختارة للمشروع | {'setup': {'python': '/tmp/arab-workspace-Wxgom2/.arab-venv/bin/python', 'venv': True, 'pip': True}, 'engine': {'executable': '/tmp/arab-workspace-Wxgom2/.arab-venv/bin/python', 'args': ['-X', 'utf8', '-u', '/home/user/arab-next/installed-extensions/khalidsalman.arab-lang-1.1.1/engine-source/arab.py'], 'cwd': '/home/user/arab-next/installed-extensions/khalidsalman.arab-lang-1.1.1/engine-source', 'kind': 'python', 'info': {'executable': '/tmp/arab-workspace-Wxgom2/.arab-venv/bin/python', 'version': [3, 12, 3], 'venv': True, 'pip': True}, 'env': {}}} | PASS |
| تكامل Python داخل Terminal من venv المحددة | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | math.sqrt حقيقي بأسماء عربية يرجع 9.0 و120 | 9.0 120<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br><br> | PASS |
| التعرف على .arab | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | languageId=arab | arab | PASS |
| Run يفتح Integrated Terminal ويقبل stdin | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | ظهور الاسم ثم إدخال عربي ومخرجات مطابقة | الاسم: خالد ١۲<br>أهلاً خالد ١۲<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br><br><br><br><br><br><br><br><br><br><br> | PASS |
| إعادة التشغيل ليست نتيجة ثابتة | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | إدخال آخر يغير المخرجات في عملية جديدة | الاسم: سلمان ٤۲<br>أهلاً سلمان ٤۲<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br><br><br><br><br><br><br><br><br><br><br> | PASS |
| تشغيل المسار ذي الرموز والمسافات دون shell injection | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | طباعة ملف فعلي اسمه يحتوي العربية والاقتباس | مسار آمن ۷<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br><br> | PASS |
| cwd هو مجلد البرنامج | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | قراءة ملف نسبي عربي فعلي | محتوى محلي<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br><br> | PASS |
| أخطاء التنفيذ داخل Terminal | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | خطأ قسمة على صفر لا traceback | خطأ في السطر 1: قسمة على صفر<br><br> *  The terminal process "/tmp/arab-workspace-Wxgom2/.arab-venv/bin/python '-X', 'utf8', '-u', '/home/user/arab-next/installed-extensions/khalidsalman.arab-lang-1.1.1/engine-source/arab.py', 'شغل', '/tmp/عرب مسار عربي sMBBZh/خطأ.arab'" failed to launch (exit code: 1). <br> *  Press any key to close the terminal. <br><br><br><br><br><br> | PASS |
| تشخيص النص غير المحفوظ وexit=1 | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | تشخيص خطأ مصدره النص الحالي لا القرص | ['تعبير غير متوقع: :'] | PASS |
| الإكمال التلقائي | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | اقتراح اطبع ومكتبة الإحصاء | 52 اقتراحاً | PASS |
| Hover | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | شرح اطبع من الإضافة | [{"contents":[{}],"range":[{"line":0,"character":0},{"line":0,"character":4}]}] | PASS |
| زر Run الفعلي أعلى المحرر | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | نقرة على editor/title تنشئ Terminal وتنفذ البرنامج | النقرة نفذت الكود ١٢۳<br>العربية English 123 ١٢٣ ۱۲۳ ؟ ، !<br> *  Press any key to close the terminal. <br><br><br><br><br><br><br><br><br><br><br> | PASS |
| صفحة الترحيب RTL وأزرار التعليم | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | Webview فعلية مع CSP وdir=rtl | Webview حقيقية RTL؛ الأزرار والمكتبات ظاهرة | PASS |
| أوامر الترحيب والتوثيق والأمثلة مسجلة | VS Code Extension Host الحقيقي؛ API/PTY/clipboard، دون mock | الأوامر المطلوبة متاحة | 13 أمراً مسجلاً والدليلان العربي والإنجليزي فُتحا | PASS |
| تثبيت متطلبات المحرك من الفهرس الحقيقي | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': None} | {'exit': 0, 'stdout': 'Collecting packaging<27,>=23.2\n  Using cached packaging-26.3-py3-none-any.whl.metadata (3.5 kB)\nUsing cached packaging-26.3-py3-none-any.whl (129 kB)\nInstalling collected packages: packaging\nSuccessfully installed packaging-26.3\n', 'stderr': ''} | PASS |
| معاينة اعتماديات قبل التثبيت | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'colorama'} | {'exit': 0, 'stdout': 'Collecting colorama==0.4.6\n  Using cached colorama-0.4.6-py2.py3-none-any.whl.metadata (17 kB)\nUsing cached colorama-0.4.6-py2.py3-none-any.whl (25 kB)\nWould install colorama-0.4.6\n', 'stderr': ''} | PASS |
| تثبيت حزمة PyPI فعلية | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'colorama'} | {'exit': 0, 'stdout': 'Collecting colorama==0.4.6\n  Using cached colorama-0.4.6-py2.py3-none-any.whl.metadata (17 kB)\nUsing cached colorama-0.4.6-py2.py3-none-any.whl (25 kB)\nInstalling collected packages: colorama\nSuccessfully installed colorama-0.4.6\nNo broken requirements found.\n', 'stderr': ''} | PASS |
| استيراد الحزمة الحقيقية من برنامج عرب | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': '0.4.6'} | {'exit': 0, 'stdout': '0.4.6\n', 'stderr': ''} | PASS |
| معلومات حزمة فعلية | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': '0.4.6'} | {'exit': 0, 'stdout': 'Name: colorama\nVersion: 0.4.6\nSummary: Cross-platform colored terminal text.\nHome-page: \nAuthor: \nAuthor-email: Jonathan Hartley <tartley@tartley.com>\nLicense: \nLocation: /tmp/arab-real-pip-acgvkv47/venv/lib/python3.12/site-packages\nRequires: \nRequired-by: \n', 'stderr': ''} | PASS |
| تحديث حزمة مثبتة | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'colorama'} | {'exit': 0, 'stdout': 'Requirement already satisfied: colorama==0.4.6 in /tmp/arab-real-pip-acgvkv47/venv/lib/python3.12/site-packages (0.4.6)\nNo broken requirements found.\n', 'stderr': ''} | PASS |
| تحقق الاعتماديات الفعلية | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'No broken requirements'} | {'exit': 0, 'stdout': 'No broken requirements found.\n', 'stderr': ''} | PASS |
| تثبيت NumPy حقيقياً من غلاف عربي داخل venv | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'تم تثبيت'} | {'exit': 0, 'stdout': 'Collecting numpy<3,>=1.26\n  Downloading numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (6.6 kB)\nDownloading numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (15.7 MB)\n   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 15.7/15.7 MB 190.5 MB/s eta 0:00:00\nInstalling collected packages: numpy\nSuccessfully installed numpy-2.5.5\nتثبيت اعتماديات اختيارية معزولة: numpy>=1.26,<3\nتم تثبيت مكتبة "مكتبة_المصفوفات" الإصدار 1.0.0\n', 'stderr': ''} | PASS |
| تثبيت Pillow حقيقياً من غلاف عربي داخل venv | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'تم تثبيت'} | {'exit': 0, 'stdout': 'Collecting Pillow<14,>=10\n  Downloading pillow-13.0.0-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (9.1 kB)\nDownloading pillow-13.0.0-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (7.1 MB)\n   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 7.1/7.1 MB 99.1 MB/s eta 0:00:00\nInstalling collected packages: Pillow\nSuccessfully installed Pillow-13.0.0\nتثبيت اعتماديات اختيارية معزولة: Pillow>=10,<14\nتم تثبيت مكتبة "مكتبة_الصور" الإصدار 1.0.0\n', 'stderr': ''} | PASS |
| استخدام NumPy وPillow المثبتتين من برنامج عرب | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': '6.0\n6'} | {'exit': 0, 'stdout': '6.0\n6\n', 'stderr': ''} | PASS |
| حذف حزمة فعلية | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': 'Successfully uninstalled'} | {'exit': 0, 'stdout': 'Found existing installation: colorama 0.4.6\nUninstalling colorama-0.4.6:\n  Successfully uninstalled colorama-0.4.6\nNo broken requirements found.\n', 'stderr': ''} | PASS |
| إثبات زوال الحزمة | actual subprocess in new venv; real pip resolver/download/install/import/uninstall | {'exit': 0, 'contains': None} | {'exit': 0, 'stdout': '', 'stderr': ''} | PASS |
| examples/أخطاء.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'تم التقاط الخطأ: خطأ في السطر 3: قسمة على صفر\nخطأ متوقع: خطأ في السطر 9: الاسم "متغير_غير_موجود" غير معرّف\n', 'stderr': ''} | PASS |
| examples/أصناف.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'الطالب: خالد عمره: 20\n', 'stderr': ''} | PASS |
| examples/اختبار.يمن | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'السلام عليكم\nأهلاً بك يا أحمد\n', 'stderr': ''} | PASS |
| examples/اختبار_الترميز.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، ! 😀\n9\nأدخل نصاً عربياً: وصل: نص عربي English ١۲\n', 'stderr': ''} | PASS |
| examples/القواعد_الجديدة.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'العمر مناسب\nلغة عرب\nلغة عرب\nلغة عرب\nالنتيجة: 30\n', 'stderr': ''} | PASS |
| examples/برنامج_شامل.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'اسمك: أدخل حداً صحيحاً موجباً: أهلاً خالد المجموع: 15\n1 عرب\n', 'stderr': ''} | PASS |
| examples/تعلم_آلي.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'النموذج المتعلم: ص = 2.0 * س + 1.0\nتنبؤ عند س=20: 41.0\n', 'stderr': ''} | PASS |
| examples/تكامل_بايثون.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9.0 120\n3.12.3\n', 'stderr': ''} | PASS |
| examples/حاسبة.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '10 + 20 = 30\nمضروب 5 = 120\nعدّ: 0\nعدّ: 1\nعدّ: 2\nرقم: 1\nرقم: 3\nجذر 25 = 5.0\n2 أس 10 = 1024\n', 'stderr': ''} | PASS |
| examples/قاعدة_بيانات.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'الطالب: خالد - العمر: 20\nالطالب: سارة - العمر: 19\n', 'stderr': ''} | PASS |
| examples/مرحبا.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'السلام عليكم\nأهلاً بك يا أحمد\n', 'stderr': ''} | PASS |
| examples/مكتبات_عالمية.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'المتوسط: 2.5\nالمجموع: 10.0\nالأكبر: 4.0\nمجموع الأعمار: 39.0\n', 'stderr': ''} | PASS |
| examples/مكتبة_الإحصاء.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '6\n5.0\n', 'stderr': ''} | PASS |
| examples/ملفات.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'محتوى الملف:\nمرحبا من لغة عرب\nسطر ثانٍ\nالملف موجود: True\n', 'stderr': ''} | PASS |
| examples/وحدات/الرئيسي.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '18\n', 'stderr': ''} | PASS |
| examples/وحدات/حساب.arab | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 1 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ما اسمك؟ مرحباً يا ٥\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 2 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9.0 120\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 3 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '{"اسم": "عرب"}\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 4 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ما اسمك؟ مرحباً يا ٥\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 5 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'عرب 22 عدد منطقي\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 6 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، !\nأدخل رقماً: 6\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 7 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ناجح\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 8 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '1\n2\n3\n1\n3\nعرب\nعرب\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 9 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '30\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 10 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9 خالد 3\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 11 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'مرحباً خالد\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 12 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'خطأ في السطر 2: قسمة على صفر\n', 'stderr': ''} | PASS |
| docs/GUIDE_AR.md block 13 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9.0 لغة عرب\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 1 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ما اسمك؟ مرحباً يا ٥\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 2 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '75 منطقي\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 3 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ناجح\n0\n1\n2\nعرب\nعرب\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 4 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '16 سارة\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 5 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'أهلاً خالد\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 6 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'خطأ في السطر 2: قسمة على صفر\n', 'stderr': ''} | PASS |
| docs/GUIDE_EN.md block 7 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9.0 120\n', 'stderr': ''} | PASS |
| vscode-extension/README.md block 1 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': 'ما اسمك؟ مرحباً يا ٥\n', 'stderr': ''} | PASS |
| vscode-extension/README.md block 2 | actual CLI subprocess | {'exit': 0} | {'exit': 0, 'stdout': '9.0\n', 'stderr': ''} | PASS |
| الإصدار دون Python مثبت | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': '1.1.1-preview'} | {'code': 0, 'stdout': 'عرب 1.1.1-preview\n', 'stderr': ''} | PASS |
| برنامج شامل داخل rootfs نظيف | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': 'المجموع: 15'} | {'code': 0, 'stdout': 'اسمك: أدخل حداً صحيحاً موجباً: أهلاً خالد المجموع: 15\n1 عرب\n', 'stderr': ''} | PASS |
| UTF-8 مع locale=C | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': 'وصل: عرب English ١۲'} | {'code': 0, 'stdout': 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، ! 😀\n9\nأدخل نصاً عربياً: وصل: عرب English ١۲\n', 'stderr': ''} | PASS |
| تثبيت مكتبة عرب في rootfs | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': 'تم تثبيت'} | {'code': 0, 'stdout': 'تم تثبيت مكتبة "مكتبة_الإحصاء" الإصدار 1.0.0\n', 'stderr': ''} | PASS |
| استيراد مكتبة عرب في rootfs | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': '6\n5.0'} | {'code': 0, 'stdout': '6\n5.0\n', 'stderr': ''} | PASS |
| فحص المكتبات في rootfs | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': 'سليمة'} | {'code': 0, 'stdout': '[سليمة] مكتبة_الإحصاء — 1.0.0\nكل المكتبات المثبتة سليمة.\n', 'stderr': ''} | PASS |
| SQLite في rootfs | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 0, 'contains': 'سارة'} | {'code': 0, 'stdout': 'الطالب: خالد - العمر: 20\nالطالب: سارة - العمر: 19\n', 'stderr': ''} | PASS |
| علمية غير مضمّنة تفشل بوضوح | sudo chroot: minimal rootfs; no system Python executable/site-packages; bundled libpython retained | {'code': 1, 'contains': 'لا يمكن تثبيتها'} | {'code': 1, 'stdout': 'هذه مكتبة Python اختيارية لا يمكن تثبيتها في الحزمة التنفيذية الحالية. استخدم بيئة تطوير Python، أو مكتبة_الإحصاء المكتوبة بعرب.\n', 'stderr': ''} | PASS |

## قيود قبول لم تُخفَ
1. **RTL/shaping داخل Terminal:** النص المنسوخ يطابق Unicode، لكن لقطات الشاشة تُظهر قصوراً في تشكيل واتجاه العربية في عارض الطرفية؛ نجاح UTF-8 لا يثبت سلامة الرسم. لا حل عكس/Presentation Forms مزيف. هذا القبول البصري غير محقق.
2. **Windows:** لم نشغّل Windows أو PowerShell/cmd/Windows Terminal محلياً. scripts وtools/test_windows.ps1 وCI هي إعدادات اختبار خارجي وليست نتائج نجاح. لا exe جديد لـWindows ضمن هذه الحزمة.
3. **النشر:** لا رفع فعلي لـMarketplace/GitHub ولا تشغيل workflow خارجي. نشر preview يحتاج مالك الحساب وسياسة OIDC؛ التحديث التلقائي لا يشمل كل شخص أو قناة/إعداد دون شروط.
4. **Python:** اعتماد فعلي ومعلن. نجاح حزمة chroot بلا Python نظام يثبت تضمين بيئة تشغيل فقط، وليس محركاً مستقلاً عن Python.
5. **التوافق:** لا ضمان لكل حزم PyPI/ABI/أنظمة التشغيل، ولا sandbox ولا اعتماد أمني/قانوني شامل.
6. **الاختبارات الشكلية:** فحص YAML وmanifest وروابط أوامر Walkthrough تم بنيوياً، وليس تنفيذاً لخط GitHub أو جميع حوارات اختيار المكتبات يدوياً.

القرار: **تحديث حقيقي قابل للتجربة ومختبر في النطاق المدوّن، لكنه ليس إصداراً مستقراً معتمداً عالمياً**. راجع docs/RELEASE_STATUS_AR.md وPUBLISH_AR_EN.md.

## ملفات الأدلة
unit-tests.json/log؛ resolution-tests.log؛ python-pip-integration.json/log؛ vscode-integration.json وvscode-1.1.1-final.log؛ vsix-install-1.1.1.log؛ examples-1.1.1.json؛ clean-rootfs.json/log؛ vsix-inventory-1.1.1.json؛ changes-1.1.1.patch. التقارير القديمة موجودة تحت history-1.1.0 ومعلّمة بأنها تاريخية.
