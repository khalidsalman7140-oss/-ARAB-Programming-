# -*- coding: utf-8 -*-
# مشغل لغة عرب — أوامر عربية بالكامل
import json
import os
import sys
import unicodedata

from arab.interpreter import مفسر, خطأ_تشغيل, إشارة_أرجع

النسخة = '1.1.7-preview'

مساعدة = (
    'عرب — لغة برمجة عربية — محرك CPython (الإصدار ' + النسخة + ')\n'
    '\n'
    '== أوامر البرامج ==\n'
    '  عرب شغل <ملف.arab>              تشغيل برنامج عربي\n'
    '  عرب افحص <ملف.arab>             فحص الأخطاء نحوياً (JSON — لإضافة VS Code)\n'
    '  عرب مشروع <أنشئ|شغل|اختبر|ابن> <مجلد> [وسيط]\n'
    '  عرب مشروع نسق <خطة|نفذ> <مجلد> <مهمة...>\n'
    '  عرب ترجم <ملف.arab> <ناتج.arbc> — معاينة\n'
    '  عرب تفاعلي                      بيئة عرب التفاعلية\n'
    '  عرب أنشئ <اسم_المشروع>          إنشاء مشروع عربي جديد\n'
    '\n'
    '== أوامر المكتبات ==\n'
    '  عرب ابحث مكتبة <عبارة>          بحث في سجل المكتبات المحلي\n'
    '  عرب ثبت مكتبة <الاسم>           تثبيت مكتبة (مثل: مكتبة_المصفوفات)\n'
    '  عرب احذف مكتبة <الاسم>          حذف مكتبة\n'
    '  عرب حدث مكتبة <الاسم>           تحديث مكتبة\n'
    '  عرب اعرض المكتبات               عرض المكتبات المثبتة والمتاحة\n'
    '  عرب معلومات المكتبة <الاسم>     تفاصيل مكتبة\n'
    '  عرب تحقق من المكتبات            فحص سلامة المكتبات المثبتة\n'
    '\n'
    '== تكامل Python ==\n'
    '  عرب بايثون خطة <حزمة>           معاينة خطة pip دون تثبيت\n'
    '  عرب بايثون ثبت <حزمة==إصدار>    تثبيت حزمة حقيقية داخل venv\n'
    '  عرب بايثون حدث <حزمة>           تحديث حزمة داخل venv\n'
    '  عرب بايثون احذف <حزمة>          إزالة حزمة داخل venv\n'
    '  عرب بايثون تحقق                 تشغيل pip check\n'
    '  عرب بيئة                        تقرير بيئة التشغيل\n'
    '== عام ==\n'
    '  عرب اعرض الإصدار                رقم إصدار اللغة\n'
    '  عرب ساعدني                      هذه الرسالة\n'
    '\n'
    'للقائمة الفعلية: عرب اعرض المكتبات\n'
)


def _طابق_مسار(مسار):
    if os.path.exists(مسار):
        return مسار
    مطلوب = unicodedata.normalize('NFC', مسار)
    مجلد = os.path.dirname(مسار) or '.'
    base = os.path.basename(مطلوب)
    if os.path.isdir(مجلد):
        for اسم in os.listdir(مجلد):
            if unicodedata.normalize('NFC', اسم) == base:
                return os.path.join(مجلد, اسم)
    return مسار


def _تشغيل_ملف(مسار, module_roots=()):
    مسار = _طابق_مسار(مسار)
    if not os.path.exists(مسار):
        print('خطأ: الملف "' + مسار + '" غير موجود', file=sys.stderr)
        return 1
    م = مفسر(module_roots=module_roots)
    try:
        with open(مسار, 'r', encoding='utf-8-sig') as ملف:
            مصدر = ملف.read()
        م.نفذ_مصدر(مصدر, مسار)
    except (OSError, UnicodeError) as error:
        print('خطأ في قراءة الملف UTF-8: ' + str(error), file=sys.stderr)
        return 1
    except خطأ_تشغيل as خطأ:
        print('خطأ في السطر ' + str(خطأ.سطر) + ': ' + خطأ.رسالة + '\nالملف: ' + str(خطأ.ملف or os.path.abspath(مسار)), file=sys.stderr)
        return 1
    except إشارة_أرجع:
        print('خطأ: "أرجع" خارج دالة', file=sys.stderr)
        return 1
    return 0


def _فحص(مسار):
    مسار = _طابق_مسار(مسار)
    نتيجة = {'أخطاء': []}
    try:
        if مسار == '-':
            مصدر = sys.stdin.read()
        else:
            with open(مسار, 'r', encoding='utf-8-sig') as ملف:
                مصدر = ملف.read()
    except (OSError, UnicodeError) as خطأ:
        نتيجة['أخطاء'].append({'سطر': 1, 'رسالة': 'تعذر قراءة الملف: ' + str(خطأ)})
        print(json.dumps(نتيجة, ensure_ascii=False))
        return 1
    from arab.lexer import tokenize, خطأ_معجمي
    from arab.parser import parse, خطأ_نحوي
    try:
        from arab.validation import validate
        validate(parse(tokenize(مصدر)))
    except (خطأ_معجمي, خطأ_نحوي) as خطأ:
        نتيجة['أخطاء'].append({'سطر': خطأ.سطر, 'رسالة': خطأ.رسالة})
        print(json.dumps(نتيجة, ensure_ascii=False))
        return 1
    print(json.dumps(نتيجة, ensure_ascii=False))
    return 0


def _تفاعلي():
    print('عرب ' + النسخة + ' — اكتب سطرًا فارغًا للتنفيذ، و"خروج" للخروج.')
    م = مفسر()
    أسطر = []
    while True:
        try:
            prompt = 'عرب> ' if not أسطر else '...  '
            سطر = input(prompt)
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if سطر.strip() == 'خروج' and not أسطر:
            break
        if سطر.strip() == '' and أسطر:
            مصدر = '\n'.join(أسطر)
            أسطر = []
            try:
                م.نفذ_مصدر(مصدر, '<تفاعلي>')
            except خطأ_تشغيل as خطأ:
                print('خطأ في السطر ' + str(خطأ.سطر) + ': ' + خطأ.رسالة)
            continue
        أسطر.append(سطر)
    return 0


def _أنشئ(اسم):
    مجلد = os.path.abspath(اسم)
    if os.path.exists(مجلد):
        print('خطأ: المجلد موجود؛ لن تُستبدل ملفاتك', file=sys.stderr)
        return 1
    os.makedirs(مجلد)
    برنامج = os.path.join(مجلد, 'الرئيسي.arab')
    with open(برنامج, 'w', encoding='utf-8') as ملف:
        ملف.write('# مشروع ' + اسم + ' — بلغة عرب\nاجعل الاسم = اسأل("ما اسمك؟ ")\nاطبع("أهلاً بك يا", الاسم)\n\nكرر 3 مرات:\n    اطبع("لغة عرب")\n')
    with open(os.path.join(مجلد, 'مشروع.json'), 'w', encoding='utf-8') as ملف:
        json.dump({'اسم': اسم, 'لغة': 'عرب', 'إصدار': النسخة}, ملف, ensure_ascii=False, indent=2)
    print('تم إنشاء المشروع في: ' + مجلد)
    print('لتشغيله: عرب شغل "' + برنامج + '"')
    return 0


def _configure_unicode():
    # Console handles and redirected pipes both use real Unicode, never legacy guessing.
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='strict')
    if os.name == 'nt':
        import ctypes
        ctypes.windll.kernel32.SetConsoleCP(65001)
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)


def main(وسائط=None):
    _configure_unicode()
    وسائط = list(وسائط) if وسائط is not None else sys.argv[1:]
    if not وسائط or وسائط[0] in ('ساعدني', 'مساعدة', '--help', '-h'):
        print(مساعدة)
        return 0
    أمر = وسائط[0]
    if أمر == 'ترجم':
        from arab.bytecode import main as compile_main
        return compile_main(وسائط[1:])
    if أمر == 'مشروع':
        from arab.project import main as project_main
        return project_main(وسائط[1:])
    if أمر == 'بايثون':
        from arab.python_packages import main as python_main
        return python_main(وسائط[1:])
    if أمر == 'بيئة':
        from arab.stdlib.بايثون import بيئة
        info = بيئة()
        info['المجلد'] = os.getcwd()
        info['مدير_الحزم'] = 'python -m pip داخل venv، أو أغلفة عرب عبر ثبت مكتبة'
        print(json.dumps(info, ensure_ascii=False, indent=2))
        return 0

    if أمر == 'نسخة' or (أمر == 'اعرض' and len(وسائط) >= 2 and وسائط[1] == 'الإصدار'):
        print('عرب ' + النسخة)
        return 0

    if أمر == 'شغل_بعرض':
        if len(وسائط) != 3:
            print('الاستخدام: عرب شغل_بعرض <ملف> <سجل جديد>', file=sys.stderr)
            return 2
        from arab.transcript import transcript
        with transcript(وسائط[2]):
            return _تشغيل_ملف(وسائط[1])

    if أمر == 'شغل' or أمر == 'تشغيل':
        if len(وسائط) < 2:
            print('الاستخدام: عرب شغل <ملف.arab>', file=sys.stderr)
            return 1
        return _تشغيل_ملف(وسائط[1])

    if أمر == 'افحص':
        if len(وسائط) != 2:
            print('الاستخدام: عرب افحص <ملف.arab أو ->', file=sys.stderr)
            return 2
        return _فحص(وسائط[1])

    if أمر == 'تفاعلي':
        return _تفاعلي()

    if أمر == 'أنشئ' or أمر == 'جديد':
        if len(وسائط) < 2:
            print('الاستخدام: عرب أنشئ <اسم_المشروع>', file=sys.stderr)
            return 1
        return _أنشئ(وسائط[1])

    if أمر == 'ابحث' and len(وسائط) >= 3 and وسائط[1] == 'مكتبة':
        from arab import pkm
        return pkm.ابحث(' '.join(وسائط[2:]))

    if أمر in ('ثبت', 'احذف', 'حدث', 'معلومات') and len(وسائط) >= 3 and وسائط[1] == 'مكتبة':
        from arab import pkm
        اسم_مكتبة = pkm.canonical(وسائط[2])
        return {'ثبت': pkm.ثبت, 'احذف': pkm.احذف, 'حدث': pkm.حدث, 'معلومات': pkm.معلومات}[أمر](اسم_مكتبة)

    if أمر == 'اعرض' and len(وسائط) >= 2 and وسائط[1] == 'المكتبات':
        from arab import pkm
        return pkm.اعرض()

    if أمر == 'تحقق' and len(وسائط) >= 3 and وسائط[1] == 'من' and وسائط[2] == 'المكتبات':
        from arab import pkm
        return pkm.تحقق()

    if أمر.endswith('.arab') and os.path.exists(أمر):
        return _تشغيل_ملف(أمر)

    print('أمر غير معروف: ' + ' '.join(وسائط), file=sys.stderr)
    print(مساعدة, file=sys.stderr)
    return 1
