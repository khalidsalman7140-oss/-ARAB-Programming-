# -*- coding: utf-8 -*-
# المفسر (Interpreter) وبيئة التشغيل (Runtime) ونظام الأنواع للغة عرب
import importlib
import os
from pathlib import Path
from types import SimpleNamespace
from arab.validation import validate


class خطأ_تشغيل(Exception):
    def __init__(self, رسالة, سطر=0, ملف=None):
        self.ملف = ملف
        super().__init__(رسالة)
        self.رسالة = رسالة
        self.سطر = سطر


class إشارة_أرجع(Exception):
    def __init__(self, قيمة):
        self.قيمة = قيمة


class إشارة_توقف(Exception):
    pass


class إشارة_تابع(Exception):
    pass


def نوع(قيمة):
    if قيمة is None or قيمة is فادح_فارغ:
        return 'فارغ'
    if isinstance(قيمة, bool):
        return 'منطقي'
    if isinstance(قيمة, (int, float)):
        return 'عدد'
    if isinstance(قيمة, str):
        return 'نص'
    if isinstance(قيمة, list):
        return 'قائمة'
    if isinstance(قيمة, dict):
        return 'قاموس'
    if isinstance(قيمة, كائن_دالة):
        return 'دالة'
    if isinstance(قيمة, كائن_صنف):
        return 'صنف'
    if isinstance(قيمة, كائن_مثال):
        return 'كائن'
    return 'مكتبة'


class _فارغ:
    def __repr__(self):
        return 'فارغ'
    def __bool__(self):
        return False


فادح_فارغ = _فارغ()


class بيئة:
    def __init__(self, أب=None):
        self.قيم = {}
        self.أب = أب

    def احصل(self, اسم, سطر=0):
        ب = self
        while ب is not None:
            if اسم in ب.قيم:
                return ب.قيم[اسم]
            ب = ب.أب
        raise خطأ_تشغيل('الاسم "' + اسم + '" غير معرّف', سطر)

    def اجعل(self, اسم, قيمة):
        self.قيم[اسم] = قيمة

    def يوجد(self, اسم):
        ب = self
        while ب is not None:
            if اسم in ب.قيم:
                return True
            ب = ب.أب
        return False


class كائن_دالة:
    def __init__(self, اسم, معاملات, جسم, بيئة_إغلاق):
        self.اسم = اسم
        self.معاملات = معاملات
        self.جسم = جسم
        self.بيئة = بيئة_إغلاق

    def اناد(self, وسائط, مفسر):
        if len(وسائط) != len(self.معاملات):
            raise خطأ_تشغيل('الدالة "' + self.اسم + '" تتوقع ' + str(len(self.معاملات)) +
                            ' معاملًا وتم تمرير ' + str(len(وسائط)))
        بيئة_محلية = بيئة(self.بيئة)
        for اسم, قيمة in zip(self.معاملات, وسائط):
            بيئة_محلية.اجعل(اسم, قيمة)
        try:
            مفسر.نفذ_جمل(self.جسم, بيئة_محلية)
        except إشارة_أرجع as إشارة:
            return إشارة.قيمة
        return فادح_فارغ


class كائن_صنف:
    def __init__(self, اسم, طرق):
        self.اسم = اسم
        self.طرق = طرق


class كائن_مثال:
    def __init__(self, صنف):
        self.صنف = صنف
        self.سمات = {}


class مفسر:
    def __init__(self, module_cache=None, module_stack=None, module_roots=()):
        self.module_roots = tuple(module_roots)
        self.source_file = None
        self.module_dir = Path.cwd()
        self.module_cache = module_cache if module_cache is not None else {}
        self.module_stack = module_stack if module_stack is not None else set()
        self.عالم = بيئة()
        self._ثبت_المدمجات()

    def _ثبت_المدمجات(self):
        def اطبع(*وسائط):
            print(*وسائط, flush=True)

        def اسأل(رسالة=''):
            try:
                if رسالة != '':
                    print(رسالة, end='', flush=True)
                return input()
            except EOFError:
                raise خطأ_تشغيل('انتهى الإدخال قبل استلام البيانات')

        def طول(قيمة):
            try:
                return len(قيمة)
            except TypeError:
                raise خطأ_تشغيل('لا يمكن حساب طول ' + نوع(قيمة))

        def عدد(قيمة):
            try:
                if isinstance(قيمة, int): return int(قيمة)
                if isinstance(قيمة, str):
                    from arab.lexer import DIGITS_MAP
                    قيمة = قيمة.strip().translate(DIGITS_MAP).replace("٫", ".")
                    # Avoid loss of integer precision through a float roundtrip.
                    if قيمة.lstrip("+-").isdecimal(): return int(قيمة)
                ن = float(قيمة)
                return int(ن) if ن == int(ن) else ن
            except (TypeError, ValueError, OverflowError):
                raise خطأ_تشغيل('لا يمكن تحويل ' + نوع(قيمة) + ' إلى عدد')

        مدمجات = {
            'اطبع': اطبع, 'اسأل': اسأل, 'طول': طول, 'نوع': نوع,
            'مدى': lambda أ, ب=None, ج=1: list(range(أ)) if ب is None else list(range(أ, ب, ج)),
            'قائمة': lambda ش=None: list(ش) if ش is not None else [],
            'نص': str, 'عدد': عدد, 'صحيح': lambda ش: bool(ش),
            'فرز': lambda ق: sorted(ق),
            'نداء_خارجي': self._external_callback,
        }
        for اسم, قيمة in مدمجات.items():
            self.عالم.اجعل(اسم, قيمة)

    def _external_callback(self, function):
        """Explicitly adapt an ARAB closure to a host callable (e.g. Tk)."""
        if not isinstance(function, كائن_دالة):
            raise خطأ_تشغيل('نداء_خارجي يتطلب دالة معرّفة بلغة عرب')
        def callback(*args):
            result = function.اناد(args, self)
            return None if result is فادح_فارغ else result
        return callback

    def نفذ_مصدر(self, مصدر, اسم_ملف='<برنامج>'):
        from arab.lexer import tokenize, خطأ_معجمي
        from arab.parser import parse, خطأ_نحوي
        try:
            self.source_file = اسم_ملف
            شجرة = validate(parse(tokenize(مصدر)))
            if اسم_ملف != '<برنامج>' and not اسم_ملف.startswith('<'):
                self.module_dir = Path(اسم_ملف).resolve().parent
        except خطأ_معجمي as خطأ:
            raise خطأ_تشغيل(خطأ.رسالة, خطأ.سطر, اسم_ملف)
        except خطأ_نحوي as خطأ:
            raise خطأ_تشغيل(خطأ.رسالة, خطأ.سطر, اسم_ملف)
        return self.نفذ(شجرة, self.عالم)

    def نفذ_جمل(self, جمل, بيئة_محلية):
        for جملة in جمل:
            self.نفذ(جملة, بيئة_محلية)

    def نفذ(self, عقدة, بيئة_محلية):
        نوع_عقدة = عقدة[0]
        طريقة = getattr(self, '_نفذ_' + نوع_عقدة, None)
        if طريقة is None:
            raise خطأ_تشغيل('عقدة غير مدعومة: ' + نوع_عقدة)
        try:
            return طريقة(عقدة, بيئة_محلية)
        except خطأ_تشغيل as error:
            if not error.ملف: error.ملف = self.source_file
            if not error.سطر and isinstance(عقدة[-1], int):
                error.سطر = عقدة[-1]
            raise
        except (إشارة_أرجع, إشارة_توقف, إشارة_تابع):
            raise
        except Exception as error:
            line = عقدة[-1] if isinstance(عقدة[-1], int) else 0
            raise خطأ_تشغيل('تعذر تنفيذ العملية: ' + str(error), line, self.source_file) from error

    def _نفذ_برنامج(self, عقدة, بيئة_محلية):
        return self.نفذ_جمل(عقدة[1], بيئة_محلية)

    def _نفذ_تعبير(self, عقدة, بيئة_محلية):
        return self.نفذ(عقدة[1], بيئة_محلية)

    def _نفذ_إسناد(self, عقدة, بيئة_محلية):
        _, اسم, عامل, قيمة_عقدة, سطر = عقدة
        قيمة = self.نفذ(قيمة_عقدة, بيئة_محلية)
        if عامل != '=':
            حالي = بيئة_محلية.احصل(اسم, سطر)
            قيمة = self._عملية(عامل[0], حالي, قيمة, سطر)
        بيئة_محلية.اجعل(اسم, قيمة)
        return فادح_فارغ

    def _نفذ_كرر(self, عقدة, بيئة_محلية):
        _, عدد_عقدة, جسم, سطر = عقدة
        عدد = self.نفذ(عدد_عقدة, بيئة_محلية)
        if not isinstance(عدد, int) or isinstance(عدد, bool) or عدد < 0:
            raise خطأ_تشغيل('عدد مرات الكرر يجب أن يكون عددًا صحيحًا موجبًا', سطر)
        for _ in range(عدد):
            try:
                self.نفذ_جمل(جسم, بيئة_محلية)
            except إشارة_توقف:
                break
            except إشارة_تابع:
                continue

    def _نفذ_إسناد_سمة(self, عقدة, بيئة_محلية):
        _, كائن_عقدة, اسم, قيمة_عقدة, سطر = عقدة
        كائن = self.نفذ(كائن_عقدة, بيئة_محلية)
        قيمة = self.نفذ(قيمة_عقدة, بيئة_محلية)
        if isinstance(كائن, كائن_مثال):
            كائن.سمات[اسم] = قيمة
        elif isinstance(كائن, dict):
            كائن[اسم] = قيمة
        else:
            raise خطأ_تشغيل('لا يمكن الإسناد إلى سمة لـ ' + نوع(كائن), سطر)
        return فادح_فارغ

    def _نفذ_إسناد_فهرس(self, عقدة, بيئة_محلية):
        _, target, index, value, line = عقدة
        obj = self.نفذ(target, بيئة_محلية)
        key = self.نفذ(index, بيئة_محلية)
        if not isinstance(obj, (list, dict)):
            raise خطأ_تشغيل('الإسناد بالفهرس يتطلب قائمة أو قاموساً', line)
        try:
            obj[key] = self.نفذ(value, بيئة_محلية)
        except (IndexError, TypeError):
            raise خطأ_تشغيل('فهرس غير صالح', line)
        return فادح_فارغ

    def _نفذ_إذا(self, عقدة, بيئة_محلية):
        _, شرط, جسم, وإلا, سطر = عقدة
        if self.نفذ(شرط, بيئة_محلية):
            return self.نفذ_جمل(جسم, بيئة_محلية)
        if وإلا is not None:
            return self.نفذ_جمل(وإلا, بيئة_محلية)

    def _نفذ_طالما(self, عقدة, بيئة_محلية):
        _, شرط, جسم, سطر = عقدة
        while self.نفذ(شرط, بيئة_محلية):
            try:
                self.نفذ_جمل(جسم, بيئة_محلية)
            except إشارة_توقف:
                break
            except إشارة_تابع:
                continue

    def _نفذ_لكل(self, عقدة, بيئة_محلية):
        _, اسم, مكرر_عقدة, جسم, سطر = عقدة
        مكرر = self.نفذ(مكرر_عقدة, بيئة_محلية)
        try:
            عناصر = iter(مكرر)
        except TypeError:
            raise خطأ_تشغيل('لا يمكن التكرار على ' + نوع(مكرر), سطر)
        for عنصر in عناصر:
            بيئة_محلية.اجعل(اسم, عنصر)
            try:
                self.نفذ_جمل(جسم, بيئة_محلية)
            except إشارة_توقف:
                break
            except إشارة_تابع:
                continue

    def _نفذ_دالة(self, عقدة, بيئة_محلية):
        _, اسم, معاملات, جسم, سطر = عقدة
        بيئة_محلية.اجعل(اسم, كائن_دالة(اسم, معاملات, جسم, بيئة_محلية))

    def _نفذ_صنف(self, عقدة, بيئة_محلية):
        _, اسم, طرق_عقد, سطر = عقدة
        طرق = {}
        for اسم_طريقة, عقدة_طريقة in طرق_عقد.items():
            طرق[اسم_طريقة] = كائن_دالة(اسم_طريقة, عقدة_طريقة[2], عقدة_طريقة[3], بيئة_محلية)
        بيئة_محلية.اجعل(اسم, كائن_صنف(اسم, طرق))

    def _نفذ_أرجع(self, عقدة, بيئة_محلية):
        قيمة = self.نفذ(عقدة[1], بيئة_محلية) if عقدة[1] is not None else فادح_فارغ
        raise إشارة_أرجع(قيمة)

    def _نفذ_توقف(self, عقدة, بيئة_محلية):
        raise إشارة_توقف()

    def _نفذ_تابع(self, عقدة, بيئة_محلية):
        raise إشارة_تابع()

    def _نفذ_حاول(self, عقدة, بيئة_محلية):
        _, جسم, اسم_خطأ, معالج, سطر = عقدة
        try:
            self.نفذ_جمل(جسم, بيئة_محلية)
        except إشارة_أرجع as إشارة:
            raise إشارة
        except إشارة_توقف as إشارة:
            raise إشارة
        except إشارة_تابع as إشارة:
            raise إشارة
        except خطأ_تشغيل as خطأ:
            بيئة_محلية.اجعل(اسم_خطأ, 'خطأ في السطر ' + str(خطأ.سطر) + ': ' + خطأ.رسالة)
            self.نفذ_جمل(معالج, بيئة_محلية)
        except Exception as خطأ:
            بيئة_محلية.اجعل(اسم_خطأ, str(خطأ))
            self.نفذ_جمل(معالج, بيئة_محلية)

    def _نفذ_استورد(self, عقدة, بيئة_محلية):
        _, مكتبة, عنصر, سطر = عقدة[0], عقدة[1], عقدة[2], عقدة[3]
        اسم_بديل = عقدة[4] if len(عقدة) > 4 else None
        وحدة = None
        module_name = مكتبة
        local = next((r / (module_name + '.arab') for r in (self.module_dir, *self.module_roots) if (r / (module_name + '.arab')).is_file()), self.module_dir / (module_name + '.arab'))
        standard = {'الرياضيات','الزمن','الملفات','النصوص','العشوائية','الشبكات','الواجهات','قواعد_البيانات','بايثون'}
        from arab import pkm
        مكتبة = pkm.canonical(مكتبة)
        if مكتبة not in standard and (module_name != مكتبة or not pkm.مثبتة(مكتبة)) and local.is_file():
            resolved = str(local.resolve())
            if resolved in self.module_stack:
                raise خطأ_تشغيل('استيراد دائري: ' + مكتبة, سطر)
            if resolved not in self.module_cache:
                self.module_stack.add(resolved)
                try:
                    child = مفسر(self.module_cache, self.module_stack, self.module_roots)
                    builtins = set(child.عالم.قيم)
                    child.نفذ_مصدر(local.read_text(encoding='utf-8-sig'), resolved)
                    self.module_cache[resolved] = SimpleNamespace(**{
                        k:v for k,v in child.عالم.قيم.items() if k not in builtins and not k.startswith('_')})
                finally:
                    self.module_stack.discard(resolved)
            وحدة = self.module_cache[resolved]
        try:
            if وحدة is None:
                وحدة = importlib.import_module('arab.stdlib.' + مكتبة)
        except ImportError:
            from arab import pkm
            if pkm.مثبتة(مكتبة):
                وحدة = pkm.حمّل(مكتبة)
            else:
                raise خطأ_تشغيل('المكتبة "' + مكتبة + '" غير مثبتة — ثبّتها بأمر: عرب ثبت مكتبة ' + مكتبة, سطر)
        if عنصر is None:
            بيئة_محلية.اجعل(اسم_بديل or module_name, وحدة)
        else:
            if not hasattr(وحدة, عنصر):
                raise خطأ_تشغيل('"' + عنصر + '" غير موجود في مكتبة ' + مكتبة, سطر)
            بيئة_محلية.اجعل(اسم_بديل or عنصر, getattr(وحدة, عنصر))

    def _نفذ_عدد(self, عقدة, بيئة_محلية):
        return عقدة[1]

    def _نفذ_نص(self, عقدة, بيئة_محلية):
        return عقدة[1]

    def _نفذ_منطقي(self, عقدة, بيئة_محلية):
        return عقدة[1]

    def _نفذ_فارغ(self, عقدة, بيئة_محلية):
        return فادح_فارغ

    def _نفذ_قائمة(self, عقدة, بيئة_محلية):
        return [self.نفذ(عنصر, بيئة_محلية) for عنصر in عقدة[1]]

    def _نفذ_قاموس(self, عقدة, بيئة_محلية):
        نتيجة = {}
        for مفتاح_عقدة, قيمة_عقدة in عقدة[1]:
            مفتاح = self.نفذ(مفتاح_عقدة, بيئة_محلية)
            قيمة = self.نفذ(قيمة_عقدة, بيئة_محلية)
            نتيجة[مفتاح] = قيمة
        return نتيجة

    def _نفذ_اسم(self, عقدة, بيئة_محلية):
        return بيئة_محلية.احصل(عقدة[1], عقدة[2])

    def _نفذ_أحادي(self, عقدة, بيئة_محلية):
        عامل = عقدة[1]
        قيمة = self.نفذ(عقدة[2], بيئة_محلية)
        if عامل == '-':
            if not isinstance(قيمة, (int, float)) or isinstance(قيمة, bool):
                raise خطأ_تشغيل('لا يمكن عكس إشارة ' + نوع(قيمة), عقدة[3])
            return -قيمة
        if عامل == 'ليس':
            return not قيمة

    def _عملية(self, عامل, يسار, يمين, سطر):
        try:
            if عامل == '+':
                return يسار + يمين
            if عامل == '-':
                return يسار - يمين
            if عامل == '*':
                return يسار * يمين
            if عامل == '/':
                if يمين == 0:
                    raise خطأ_تشغيل('قسمة على صفر', سطر)
                return يسار / يمين
            if عامل == '%':
                return يسار % يمين
            if عامل == 'أس':
                return يسار ** يمين
            if عامل == '==':
                return يسار == يمين
            if عامل == '!=':
                return يسار != يمين
            if عامل == '<':
                return يسار < يمين
            if عامل == '>':
                return يسار > يمين
            if عامل == '<=':
                return يسار <= يمين
            if عامل == '>=':
                return يسار >= يمين
            if عامل == 'و':
                return يسار and يمين
            if عامل == 'أو':
                return يسار or يمين
        except خطأ_تشغيل:
            raise
        except TypeError:
            raise خطأ_تشغيل('عملية "' + عامل + '" غير صالحة بين ' + نوع(يسار) + ' و ' + نوع(يمين), سطر)
        except ZeroDivisionError:
            raise خطأ_تشغيل('قسمة على صفر', سطر)
        raise خطأ_تشغيل('عامل غير معروف: ' + عامل, سطر)

    def _نفذ_عامل(self, عقدة, بيئة_محلية):
        _, عامل, يسار_عقدة, يمين_عقدة, سطر = عقدة
        if عامل == 'و':
            يسار = self.نفذ(يسار_عقدة, بيئة_محلية)
            return self.نفذ(يمين_عقدة, بيئة_محلية) if يسار else يسار
        if عامل == 'أو':
            يسار = self.نفذ(يسار_عقدة, بيئة_محلية)
            return يسار if يسار else self.نفذ(يمين_عقدة, بيئة_محلية)
        يسار = self.نفذ(يسار_عقدة, بيئة_محلية)
        يمين = self.نفذ(يمين_عقدة, بيئة_محلية)
        return self._عملية(عامل, يسار, يمين, سطر)

    def _نفذ_سمة(self, عقدة, بيئة_محلية):
        كائن = self.نفذ(عقدة[1], بيئة_محلية)
        اسم = عقدة[2]
        سطر = عقدة[3]
        if isinstance(كائن, كائن_مثال):
            if اسم in كائن.سمات:
                return كائن.سمات[اسم]
            raise خطأ_تشغيل('الكائن ليس فيه سمة "' + اسم + '"', سطر)
        if isinstance(كائن, dict):
            if اسم in كائن:
                return كائن[اسم]
            raise خطأ_تشغيل('القاموس ليس فيه مفتاح "' + اسم + '"', سطر)
        if hasattr(كائن, اسم):
            return getattr(كائن, اسم)
        raise خطأ_تشغيل(نوع(كائن) + ' ليس فيه سمة "' + اسم + '"', سطر)

    def _نفذ_نداء_سمة(self, عقدة, بيئة_محلية):
        كائن = self.نفذ(عقدة[1], بيئة_محلية)
        اسم = عقدة[2]
        وسائط = [self.نفذ(ع, بيئة_محلية) for ع in عقدة[3]]
        سطر = عقدة[4]
        if isinstance(كائن, كائن_مثال):
            if اسم in كائن.سمات and callable(كائن.سمات[اسم]):
                return كائن.سمات[اسم](*وسائط)
            طريقة = كائن.صنف.طرق.get(اسم)
            if طريقة is None:
                raise خطأ_تشغيل('الصنف "' + كائن.صنف.اسم + '" ليس فيه دالة "' + اسم + '"', سطر)
            return طريقة.اناد([كائن] + وسائط, self)
        if hasattr(كائن, اسم):
            دالة = getattr(كائن, اسم)
            try:
                if isinstance(دالة, كائن_دالة):
                    return دالة.اناد(وسائط, self)
                return دالة(*وسائط)
            except خطأ_تشغيل:
                raise
            except TypeError as خطأ:
                raise خطأ_تشغيل('خطأ في نداء "' + اسم + '": ' + str(خطأ), سطر)
        if isinstance(كائن, dict) and اسم in كائن and callable(كائن[اسم]):
            return كائن[اسم](*وسائط)
        raise خطأ_تشغيل(نوع(كائن) + ' ليس فيه دالة "' + اسم + '"', سطر)

    def _نفذ_نداء(self, عقدة, بيئة_محلية):
        المندوع = self.نفذ(عقدة[1], بيئة_محلية)
        وسائط = [self.نفذ(ع, بيئة_محلية) for ع in عقدة[2]]
        سطر = عقدة[3]
        if isinstance(المندوع, كائن_دالة):
            return المندوع.اناد(وسائط, self)
        if isinstance(المندوع, كائن_صنف):
            مثال = كائن_مثال(المندوع)
            بانية = المندوع.طرق.get('بناء')
            if بانية is not None:
                بانية.اناد([مثال] + وسائط, self)
            elif وسائط:
                raise خطأ_تشغيل('الصنف دون بناء لا يقبل معاملات', سطر)
            return مثال
        if callable(المندوع):
            try:
                return المندوع(*وسائط)
            except خطأ_تشغيل:
                raise
            except إشارة_أرجع as إشارة:
                return إشارة.قيمة
            except Exception as خطأ:
                raise خطأ_تشغيل('خطأ أثناء تنفيذ الدالة: ' + str(خطأ), سطر)
        raise خطأ_تشغيل('لا يمكن نداء ' + نوع(المندوع), سطر)

    def _نفذ_فهرس(self, عقدة, بيئة_محلية):
        كائن = self.نفذ(عقدة[1], بيئة_محلية)
        فهرس = self.نفذ(عقدة[2], بيئة_محلية)
        try:
            return كائن[فهرس]
        except (KeyError, IndexError, TypeError):
            raise خطأ_تشغيل('فهرس غير صالح', عقدة[3])


def شغل(مصدر):
    م = مفسر()
    return م.نفذ_مصدر(مصدر)
