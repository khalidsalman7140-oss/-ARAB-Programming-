# -*- coding: utf-8 -*-
# المحلل المعجمي (Lexer) للغة عرب — يحول النص العربي إلى رموز Tokens

import unicodedata

DIGITS_MAP = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')

DECIMAL_DIGITS = frozenset("0123456789٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹")

KEYWORDS = {
    'دالة','أرجع','إذا','كان','وإلا','طالما','لكل','في','صنف','جديد',
    'استورد','من','صحيح','خطأ','فارغ','توقف','تابع','حاول','التقط',
    'و','أو','ليس','أس','احذف','ثبت','اجعل','كرر','مرات','باسم','مكتبة'
}

OPS2 = ('==', '!=', '<=', '>=', '**', '+=', '-=', '*=', '/=')
OPS1 = '+-*/%()[]{}_,:.<>=!'


class Token:
    __slots__ = ('نوع', 'قيمة', 'سطر')

    def __init__(self, نوع, قيمة, سطر):
        self.نوع = نوع
        self.قيمة = قيمة
        self.سطر = سطر

    def __repr__(self):
        return 'Token(%s, %r, سطر=%s)' % (self.نوع, self.قيمة, self.سطر)


class خطأ_معجمي(Exception):
    def __init__(self, رسالة, سطر):
        super().__init__(رسالة)
        self.رسالة = رسالة
        self.سطر = سطر


def tokenize_line(نص, رقم):
    رموز = []
    i = 0
    n = len(نص)
    while i < n:
        ch = نص[i]
        if ch.isspace():
            i += 1
            continue
        if ch == '#':
            break
        if ch == '،':
            رموز.append(Token('رمز', ',', رقم))
            i += 1
            continue
        if ch in DECIMAL_DIGITS:
            j = i
            while j < n and (نص[j] in DECIMAL_DIGITS or نص[j] in '.٫'):
                j += 1
            قيمة = نص[i:j].translate(DIGITS_MAP).replace('٫', '.')
            if قيمة.count('.') > 1:
                raise خطأ_معجمي('رقم غير صحيح: ' + قيمة, رقم)
            رموز.append(Token('عدد', قيمة, رقم))
            i = j
            continue
        if ch == '"' or ch == "'":
            اقتباس = ch
            j = i + 1
            محتوى = []
            while j < n and نص[j] != اقتباس:
                if نص[j] == '\\' and j + 1 < n:
                    ت = نص[j + 1]
                    محتوى.append({'n': '\n', 't': '\t', '\\': '\\', '"': '"', "'": "'"}.get(ت, ت))
                    j += 2
                else:
                    محتوى.append(نص[j])
                    j += 1
            if j >= n:
                raise خطأ_معجمي('نص غير مغلق: اقتباس مفقود', رقم)
            رموز.append(Token('نص', ''.join(محتوى), رقم))
            i = j + 1
            continue
        if ch.isalpha() or ch == '_':
            j = i
            while j < n and (نص[j].isalnum() or نص[j] == '_' or unicodedata.category(نص[j]).startswith('M')):
                j += 1
            كلمة = unicodedata.normalize('NFC', نص[i:j])
            if كلمة in KEYWORDS:
                رموز.append(Token(كلمة, كلمة, رقم))
            else:
                رموز.append(Token('اسم', كلمة, رقم))
            i = j
            continue
        two = نص[i:i + 2]
        if two in OPS2:
            رموز.append(Token('رمز', two, رقم))
            i += 2
            continue
        if ch in OPS1:
            رموز.append(Token('رمز', ch, رقم))
            i += 1
            continue
        raise خطأ_معجمي('رمز غير معروف: ' + ch, رقم)
    return رموز


def tokenize(مصدر):
    أسطر = مصدر.lstrip('\ufeff').replace('\r\n', '\n').replace('\r', '\n').split('\n')
    رموز = []
    مستويات = [0]
    for رقم, خام in enumerate(أسطر, 1):
        بادئة = خام[:len(خام) - len(خام.lstrip(" \t"))]
        نص = بادئة.expandtabs(4) + خام[len(بادئة):]
        if not نص.split('#', 1)[0].strip():
            continue
        مؤشر = 0
        while مؤشر < len(نص) and نص[مؤشر] == ' ':
            مؤشر += 1
        مستوى = مؤشر
        if مستوى > مستويات[-1]:
            مستويات.append(مستوى)
            رموز.append(Token('إزاحة', '', رقم))
        else:
            while مستوى < مستويات[-1]:
                مستويات.pop()
                رموز.append(Token('تراجع', '', رقم))
            if مستوى != مستويات[-1]:
                raise خطأ_معجمي('إزاحة غير متسقة (تحقق من المسافات البادئة)', رقم)
        رموز.extend(tokenize_line(نص, رقم))
        رموز.append(Token('سطر_جديد', '\n', رقم))
    while len(مستويات) > 1:
        مستويات.pop()
        رموز.append(Token('تراجع', '', len(أسطر)))
    رموز.append(Token('نهاية', None, len(أسطر)))
    return رموز
