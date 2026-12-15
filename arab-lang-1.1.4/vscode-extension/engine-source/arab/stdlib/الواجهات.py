# -*- coding: utf-8 -*-
# مكتبة الواجهات الرسومية — واجهة عربية فوق tkinter (تأتي مع بايثون)


class نافذة:
    def __init__(self, عنوان='نافذة', عرض=400, ارتفاع=300):
        import tkinter as tk
        self._tk = tk
        self._جذر = tk.Tk()
        self._جذر.title(عنوان)
        self._جذر.geometry(str(عرض) + 'x' + str(ارتفاع))
        self._عناصر = []

    def عنوان(self, نص):
        self._جذر.title(نص)

    def حجم(self, عرض, ارتفاع):
        self._جذر.geometry(str(عرض) + 'x' + str(ارتفاع))

    def نص(self, محتوى):
        وسم = self._tk.Label(self._جذر, text=str(محتوى), font=('Segoe UI', 14))
        وسم.pack(pady=10)
        self._عناصر.append(وسم)
        return وسم

    def زر(self, نص_الزر, دالة_النقر):
        if not callable(دالة_النقر):
            raise TypeError("مرّر نداء_خارجي(الدالة) لربط دالة عرب بالزر")
        زر = self._tk.Button(self._جذر, text=str(نص_الزر), command=دالة_النقر)
        زر.pack(pady=5)
        self._عناصر.append(زر)
        return زر

    def حقل_إدخال(self):
        حقل = self._tk.Entry(self._جذر, font=('Segoe UI', 12))
        حقل.pack(pady=5)
        self._عناصر.append(حقل)
        return حقل

    def اقرأ_حقل(self, حقل):
        return حقل.get()

    def حدث_نص(self, عنصر, قيمة):
        عنصر.configure(text=str(قيمة))

    def بعد(self, ملي_ثانية, دالة):
        if not callable(دالة):
            raise TypeError('مرّر نداء_خارجي(الدالة) للمؤقت')
        return self._جذر.after(ملي_ثانية, دالة)

    def أغلق(self):
        self._جذر.destroy()

    def اعرض(self):
        self._جذر.mainloop()


def أنشئ_نافذة(عنوان='نافذة', عرض=400, ارتفاع=300):
    return نافذة(عنوان, عرض, ارتفاع)


def رسالة(عنوان, محتوى):
    import tkinter.messagebox as رسائل
    رسائل.showinfo(عنوان, محتوى)
