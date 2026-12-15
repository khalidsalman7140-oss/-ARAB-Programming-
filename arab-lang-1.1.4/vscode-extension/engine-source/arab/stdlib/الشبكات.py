# -*- coding: utf-8 -*-
# مكتبة الشبكات — تحميل صفحات ويب (مدمجة، بدون اعتماديات خارجية)
import urllib.request
import json as _json


def احصل(رابط):
    طلب = urllib.request.Request(رابط, headers={'User-Agent': 'ARAB/1.1'})
    with urllib.request.urlopen(طلب, timeout=20) as استجابة:
        return استجابة.read().decode('utf-8', errors='strict')


def جيسون_من_نص(نص):
    return _json.loads(نص)


def نص_من_جيسون(قيمة):
    return _json.dumps(قيمة, ensure_ascii=False)
