# -*- coding: utf-8 -*-
import random as _random

def عشوائي():
    return _random.random()

def بين(أدنى, أعلى):
    return _random.randint(أدنى, أعلى)

def اختر(قائمة):
    return _random.choice(قائمة)

def خلط(قائمة):
    نسخة = list(قائمة)
    _random.shuffle(نسخة)
    return نسخة

def عينة(قائمة, عدد):
    return _random.sample(list(قائمة), عدد)
