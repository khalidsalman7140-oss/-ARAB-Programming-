# -*- coding: utf-8 -*-
# مكتبة الملفات والمجلدات — واجهات عربية موحدة
import os
import shutil


def أنشئ(مسار):
    if '.' in os.path.basename(مسار):
        مجلد = os.path.dirname(مسار)
        if مجلد:
            os.makedirs(مجلد, exist_ok=True)
        with open(مسار, 'a', encoding='utf-8'):
            pass
        return مسار
    os.makedirs(مسار, exist_ok=True)
    return مسار


def اكتب(مسار, محتوى):
    with open(مسار, 'w', encoding='utf-8') as ملف:
        ملف.write(str(محتوى))
    return True


def أضف(مسار, محتوى):
    with open(مسار, 'a', encoding='utf-8') as ملف:
        ملف.write(str(محتوى))
    return True


def اقرأ(مسار):
    with open(مسار, 'r', encoding='utf-8') as ملف:
        return ملف.read()


def الأسطر(مسار):
    with open(مسار, 'r', encoding='utf-8') as ملف:
        return ملف.read().splitlines()


def احذف(مسار):
    if os.path.isdir(مسار):
        shutil.rmtree(مسار)
    else:
        os.remove(مسار)
    return True


def قائمة(مسار='.'):
    return sorted(os.listdir(مسار))


def موجود(مسار):
    return os.path.exists(مسار)


def مجلد(مسار):
    return os.path.isdir(مسار)


def انسخ(مصدر, هدف):
    shutil.copy(مصدر, هدف)
    return هدف


def حجم(مسار):
    return os.path.getsize(مسار)
