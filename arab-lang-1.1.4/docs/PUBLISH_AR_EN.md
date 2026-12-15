# النشر والتحديث | Publishing and updates

## ما جُهّز وما لم يُنفّذ
المصدر وVSIX وصفحة ما قبل التثبيت وworkflow جاهزة للتجربة وفق التقارير. **لم تُرفع الإضافة إلى Marketplace أو حساب GitHub الخاص بك، ولم تنفذ GitHub Actions من هذه الجلسة.** لا توجد صلاحية لحساب الناشر هنا. لا تضع PAT أو كلمات مرور في المحادثة أو المصدر. مشاكل Terminal وWindows الموثقة تمنع تسويق هذا الإصدار إصداراً مستقراً عالمياً.

## إعداد الناشر مرة واحدة
1. ادخل إدارة Visual Studio Marketplace بحساب مالك الناشر. تأكد أن publisher الحالي بالضبط `KhalidSalman` وأن اسم الإضافة `arab-lang` يطابق النسخة السابقة. المعرّف لا يمكن استبداله عشوائياً إذا أردت تحديث نفس التثبيت.
2. تحقق من أعلى إصدار منشور فعلياً؛ 1.1.4 أعلى من النسخة المحلية السابقة 1.1.0، لا إثبات أنه أعلى من نسخة Marketplace لم نقرأها. اختر رقماً أعلى عند اللزوم وحدّث المصدر/المانيفست/المثبتات/الاختبارات معاً.
3. ارفع المصدر إلى مستودعك المعتاد، ثم في إعدادات الناشر Trusted Publishing أنشئ سياسة تحدد repository owner والاسم الدقيق، Workflow=`release.yml`، Environment=`marketplace`.
4. في GitHub أنشئ environment باسم marketplace مع موافقة مطلوبة على النشر. أضف متغير Repository Variable باسم ARAB_PREVIEW_PUBLISH بقيمة enabled فقط عندما تقبل نشر **نسخة معاينة بحدودها المعلنة**.
5. شغّل workflow_dispatch مع publish_preview=true أو أنشئ tag للإصدار بعد تحديث الأرقام. يبني Linux وWindows ويشغّل الاختبارات ثم يسمح بوظيفة النشر إن نجح البناء والموافقة. لا مفاتيح مضمنة؛ vsce يستخدم OIDC من الوظيفة المخولة.
6. لا تضغط النشر المستقر قبل معالجة معايير القبول البصرية وWindows. ملف workflow ليس دليلاً على نجاح Windows؛ راجع سجلاته الفعلية بعد التنفيذ.

## لماذا لا تتحدث للجميع بمجرد ضغط ZIP؟
لا ينشر ZIP أو VSIX نفسه. التحديث يتطلب نسخة أعلى **منشورة** لنفس publisher/name، توافق VS Code، وصول الشبكة، وإعداد المستخدم الخاص بالتحديثات. preview ليست تحديثاً مستقراً يختاره الجميع تلقائياً؛ يحتاج المستخدم قناة pre-release المناسبة. يمكن للمستخدم تعطيل auto-update أو العمل offline، فلا يوجد ضمان وصول فوري للجميع.

## حدود ملفات ما قبل التثبيت
README في جذر الإضافة هو المحتوى الذي يراه المستخدم قبل تثبيتها؛ galleryBanner لون رأس صفحة Marketplace، وicons/arab.png الشعار. صفحة Webview والترحيب وWalkthrough لا تنفذ إلا بعد تثبيت الإضافة/تفعيلها. لا تغيير إجباري لخلفية المحرر أو ملفات النظام.

## English: ownership and automation
The existing identity is `KhalidSalman.arab-lang`. A higher version must actually be published under the same publisher to update existing installs. Check the real latest Marketplace version first; the local old package is not authoritative. No live publication, GitHub push or remote Windows job was performed here.

Configure a Marketplace Trusted Publishing policy for the exact GitHub repository, workflow `release.yml`, environment `marketplace`. Configure that environment with required approval. Set repository variable ARAB_PREVIEW_PUBLISH=enabled only if you knowingly authorize a documented preview release. Trigger the workflow with publish_preview=true (or a version tag after adjusting versioned paths). Matrix jobs build/test first; publishing uses `id-token: write` and `vsce publish --oidc`, not a committed token. Do not paste credentials into chat.

A workflow file is not proof of a successful CI run. Windows GUI/Terminal visual acceptance remains external. Stable publishing is not offered by this preview workflow. Automatic updating also depends on client settings, network availability, compatibility and channel; a preview does not force itself onto every stable user.

Official references actually consulted:
- https://code.visualstudio.com/api/references/extension-manifest
- https://code.visualstudio.com/api/working-with-extensions/publishing-extension


Windows CI smoke: tools/test_windows.ps1 -IncludeInstaller يعمل فقط على Windows، ويتحقق من executable/UTF-8 وlauncher والمثبت والإزالة. لم يُنفذ محلياً؛ لا يثبت حتى نجاحه سلامة glyphs/RTL داخل GUI، التي تحتاج معاينة إضافية.

## مسار 1.1.4
خط CI يبني VSIX بهدف linux-x64 وآخر بهدف win32-x64، ثم يجمعهما للنشر المصرح به. ملف VSIX العام المرفق هنا للتثبيت المحلي؛ الحزمة التنفيذية المضمّنة فيه Linux x64 فقط. لا تستخدم ZIP في صفحة الرفع. لم يُشغّل CI عن بُعد في هذه الجلسة ولم يُثبت سبب رفض حساب المستخدم دون نص الرسالة.
