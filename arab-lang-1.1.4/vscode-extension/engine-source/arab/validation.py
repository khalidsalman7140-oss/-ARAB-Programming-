# -*- coding: utf-8 -*-
"""التحقق السياقي لشجرة عرب؛ لا ينفذ برنامج المستخدم."""
from arab.parser import خطأ_نحوي

def validate(tree):
    def block(statements, function=False, loop=False):
        for node in statements:
            kind=node[0]
            if kind == 'أرجع' and not function:
                raise خطأ_نحوي('أرجع خارج دالة', node[-1])
            if kind in ('توقف','تابع') and not loop:
                raise خطأ_نحوي(kind + ' خارج حلقة', node[-1])
            if kind == 'دالة': block(node[3], True, False)
            elif kind == 'صنف':
                for method in node[2].values(): block(method[3], True, False)
            elif kind == 'إذا':
                block(node[2],function,loop)
                if node[3] is not None: block(node[3],function,loop)
            elif kind in ('طالما','كرر'): block(node[2],function,True)
            elif kind == 'لكل': block(node[3],function,True)
            elif kind == 'حاول':
                block(node[1],function,loop); block(node[3],function,loop)
    block(tree[1])
    return tree
