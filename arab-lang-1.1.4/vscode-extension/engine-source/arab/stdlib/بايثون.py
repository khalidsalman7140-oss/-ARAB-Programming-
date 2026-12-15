# -*- coding: utf-8 -*-
"""Explicit, real Python interoperability. This is not a sandbox or a translator."""
import importlib
import importlib.util
import sys
from pathlib import Path


def استورد(اسم):
    """Import an installed Python module using the current runtime/environment."""
    if not isinstance(اسم, str) or not اسم or any(not part.isidentifier() for part in اسم.split('.')):
        raise ValueError('اسم وحدة Python غير صالح')
    return importlib.import_module(اسم)


def حمّل_ملف(مسار):
    """Explicitly load a trusted local .py file; never rewrite its content."""
    path = Path(مسار).resolve(strict=True)
    if path.suffix != '.py':
        raise ValueError('يلزم ملف Python بامتداد .py')
    name = 'arab_user_' + str(abs(hash(str(path))))
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError('تعذر تحميل ملف Python')
    module = importlib.util.module_from_spec(spec)
    previous = sys.modules.get(name)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        if previous is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = previous
        raise
    return module


def _عضو(كائن, اسم):
    if not isinstance(اسم, str) or not اسم.isidentifier() or اسم.startswith('_'):
        raise ValueError('اسم العضو غير صالح أو خاص')
    return getattr(كائن, اسم)


def استدع(كائن, اسم, وسائط=None, مسماة=None):
    """Invoke a real Python callable with positional/keyword arguments."""
    function = _عضو(كائن, اسم)
    if not callable(function):
        raise TypeError('العضو المطلوب ليس دالة')
    if وسائط is None:
        وسائط = []
    if مسماة is None:
        مسماة = {}
    if not isinstance(وسائط, (list, tuple)) or not isinstance(مسماة, dict):
        raise TypeError('الوسائط قائمة، والمعاملات المسماة قاموس')
    if not all(isinstance(key, str) for key in مسماة):
        raise TypeError('مفاتيح المعاملات المسماة نصوص')
    return function(*وسائط, **مسماة)


class واجهة:
    def __init__(self, كائن, أسماء):
        if not isinstance(أسماء, dict):
            raise TypeError('جدول الأسماء العربية يجب أن يكون قاموساً')
        for alias, original in أسماء.items():
            if not isinstance(alias, str) or not alias.isidentifier() or alias.startswith('_'):
                raise ValueError('اسم عربي بديل غير صالح')
            _عضو(كائن, original)  # validate real member before exposing an alias
        self._object = كائن
        self._aliases = dict(أسماء)

    def __getattr__(self, name):
        if name not in self._aliases:
            raise AttributeError('اسم غير مسجل في الواجهة العربية: ' + name)
        return _عضو(self._object, self._aliases[name])


def اربط(كائن, أسماء):
    """Expose explicitly named real members, e.g. {'جذر': 'sqrt'}."""
    return واجهة(كائن, أسماء)


def بيئة():
    return {'المفسر': sys.executable, 'الإصدار': sys.version.split()[0],
            'افتراضية': sys.prefix != sys.base_prefix,
            'مضمّنة': bool(getattr(sys, 'frozen', False))}
