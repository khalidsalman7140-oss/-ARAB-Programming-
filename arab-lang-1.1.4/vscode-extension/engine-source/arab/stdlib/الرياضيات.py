# -*- coding: utf-8 -*-
# مكتبة الرياضيات — واجهات عربية موحدة فوق مكتبة math القياسية
import math
import random as _random

باي = math.pi
هـ = math.e

def جذر(س):
    return math.sqrt(س)

def جذر_تربيعي(س):
    return math.sqrt(س)

def أس(أساس, قوة):
    return أساس ** قوة

def لو(س, أساس=math.e):
    return math.log(س, أساس)

def جا(س):
    return math.sin(س)

def جتا(س):
    return math.cos(س)

def ظا(س):
    return math.tan(س)

def مطلق(س):
    return abs(س)

def تقريب(س, منازل=0):
    return round(س, منازل)

def أرضية(س):
    return math.floor(س)

def سقف(س):
    return math.ceil(س)

def أصغر(*عناصر):
    return min(عناصر)

def أكبر(*عناصر):
    return max(عناصر)

def جمع(*عناصر):
    return sum(عناصر)

def عشوائي():
    return _random.random()

def عشوائي_بين(أدنى, أعلى):
    return _random.randint(أدنى, أعلى)
