# -*- coding: utf-8 -*-
import time as _time
import datetime as _dt

def الآن():
    return _time.time()

def نم(ثواني):
    _time.sleep(ثواني)

def تاريخ():
    return _dt.date.today().isoformat()

def وقت():
    return _dt.datetime.now().strftime('%H:%M:%S')

def سنة():
    return _dt.date.today().year
