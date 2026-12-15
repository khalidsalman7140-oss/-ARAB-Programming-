
# -*- coding: utf-8 -*-
# مكتبة معالجة النصوص

def فصل(نص, فاصل=' '):
    return str(نص).split(فاصل)


def وصل(عناصر, فاصل=' '):
    return فاصل.join(str(ع) for ع in عناصر)


def استبدل(نص, قديم, جديد):
    return str(نص).replace(قديم, جديد)


def يبدأ_ب(نص, بادئة):
    return str(نص).startswith(بادئة)


def ينتهي_ب(نص, لاحقة):
    return str(نص).endswith(لاحقة)


def كبير(نص):
    return str(نص).upper()


def صغير(نص):
    return str(نص).lower()


def قص(نص):
    return str(نص).strip()


def طول(نص):
    return len(str(نص))


def يحتوي(نص, جزء):
    return جزء in str(نص)


def عكس(نص):
    return str(نص)[::-1]


def تكرار(نص, عدد):
    return str(نص) * عدد
