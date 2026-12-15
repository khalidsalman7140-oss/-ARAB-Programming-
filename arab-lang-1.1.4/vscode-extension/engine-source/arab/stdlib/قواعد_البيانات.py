# -*- coding: utf-8 -*-
# مكتبة قواعد البيانات — واجهة عربية فوق SQLite (مدمجة، بدون اعتماديات)
import sqlite3


class قاعدة:
    def __init__(self, مسار):
        self._اتصال = sqlite3.connect(مسار)
        self._اتصال.row_factory = sqlite3.Row

    def نفذ(self, استعلام, معاملات=None):
        مؤشر = self._اتصال.cursor()
        مؤشر.execute(استعلام, معاملات or ())
        self._اتصال.commit()
        return مؤشر.lastrowid

    def استعلم(self, استعلام, معاملات=None):
        مؤشر = self._اتصال.cursor()
        مؤشر.execute(استعلام, معاملات or ())
        return [dict(سطر) for سطر in مؤشر.fetchall()]

    def جدول(self, اسم, أعمدة):
        self.نفذ('CREATE TABLE IF NOT EXISTS ' + اسم + ' (' + أعمدة + ')')
        return True

    def احفظ(self):
        self._اتصال.commit()

    def أغلق(self):
        self._اتصال.close()


def اتصل(مسار):
    return قاعدة(مسار)
