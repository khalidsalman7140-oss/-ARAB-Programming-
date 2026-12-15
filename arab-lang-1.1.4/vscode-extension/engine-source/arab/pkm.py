# -*- coding: utf-8 -*-
# مدير مكتبات لغة عرب — تثبيت/حذف/تحديث/عرض بواجهة عربية كاملة
import importlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import shutil
import hashlib
import platform
import sysconfig
from importlib import metadata
from packaging.specifiers import SpecifierSet
from pathlib import Path

بيت_عرب = os.environ.get('ARAB_HOME') or os.path.join(os.path.expanduser('~'), '.عرب')
مجلد_المكتبات = os.path.join(بيت_عرب, 'مكتبات')
بصمة_البيئة = hashlib.sha256(os.path.realpath(sys.prefix).encode('utf-8')).hexdigest()[:12]
مجلد_الاعتماديات = os.path.join(بيت_عرب, 'dependencies', sys.implementation.cache_tag + '-' + sysconfig.get_platform() + '-' + بصمة_البيئة)
if مجلد_الاعتماديات not in sys.path:
    sys.path.insert(0, مجلد_الاعتماديات)
DISTRIBUTIONS = {
 'alfarouqai': ('alfarouqai','==0.3.0a2'),
 'numpy': ('numpy','>=1.26,<3'), 'pandas': ('pandas','>=2.1,<4'),
 'matplotlib': ('matplotlib','>=3.8,<4'), 'PIL': ('Pillow','>=10,<14'),
 'sklearn': ('scikit-learn','>=1.4,<2'), 'scipy': ('scipy','>=1.11,<2'), 'requests': ('requests','>=2.31,<3')}
NATIVE = {
 'مكتبة_الإحصاء': {
  'إصدار':'1.0.0','وصف':'إحصاء بقواعد عرب؛ لا اعتماديات خارجية',
  'اعتماديات': [], 'لغة':'arab',
  'المصدر': '''دالة مجموع(قيم):
    اجعل الناتج = ٠
    لكل قيمة في قيم:
        الناتج += قيمة
    أرجع الناتج

دالة متوسط(قيم):
    أرجع مجموع(قيم) / طول(قيم)
'''}
}




مصفوفات = """# -*- coding: utf-8 -*-
# مكتبة_المصفوفات — واجهة عربية فوق NumPy
import numpy as _np

def أنشئ(قائمة):
    return _np.array(قائمة)

def أصفار(شكل):
    return _np.zeros(شكل)

def أحادية(عدد):
    return _np.ones(عدد)

def عشوائية(*شكل):
    return _np.random.rand(*شكل)

def جمع(أ, ب):
    return أ + ب

def ضرب_مصفوفات(أ, ب):
    return _np.dot(أ, ب)

def شكل(مصفوفة):
    return مصفوفة.shape

def متوسط(مصفوفة):
    return float(_np.mean(مصفوفة))

def مجموع(مصفوفة):
    return float(_np.sum(مصفوفة))

def أكبر(مصفوفة):
    return float(_np.max(مصفوفة))

def أصغر(مصفوفة):
    return float(_np.min(مصفوفة))

def معكوس(مصفوفة):
    return _np.linalg.inv(مصفوفة)

def نقل(مصفوفة):
    return مصفوفة.T
"""

بيانات = """# -*- coding: utf-8 -*-
# مكتبة_البيانات — واجهة عربية فوق Pandas
import pandas as _pd

def أنشئ_جدول(بيانات):
    return _pd.DataFrame(بيانات)

def اقرأ_سي_اس_في(مسار):
    return _pd.read_csv(مسار)

def اكتب_سي_اس_في(جدول, مسار):
    جدول.to_csv(مسار, index=False)
    return مسار

def رؤوس(جدول):
    return list(جدول.columns)

def وصف(جدول):
    return جدول.describe()

def مجموع_عمود(جدول, عمود):
    return float(جدول[عمود].sum())

def متوسط_عمود(جدول, عمود):
    return float(جدول[عمود].mean())

def فرز(جدول, عمود):
    return جدول.sort_values(عمود)

def اختر_أعمدة(جدول, أعمدة):
    return جدول[أعمدة]

def صفوف(جدول, عدد=5):
    return جدول.head(عدد)
"""

رسوم = """# -*- coding: utf-8 -*-
# مكتبة_الرسوم — واجهة عربية فوق Matplotlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as _plt

def خط(س, ص, عنوان=''):
    _plt.figure()
    _plt.plot(س, ص)
    if عنوان:
        _plt.title(عنوان)
    _plt.tight_layout()
    return _plt.gcf()

def أعمدة(س, ص, عنوان=''):
    _plt.figure()
    _plt.bar(س, ص)
    if عنوان:
        _plt.title(عنوان)
    _plt.tight_layout()
    return _plt.gcf()

def دائرة(قيم, تسميات):
    _plt.figure()
    _plt.pie(قيم, labels=تسميات, autopct='%1.1f%%')
    _plt.tight_layout()
    return _plt.gcf()

def احفظ(شكل, مسار):
    شكل.savefig(مسار, dpi=100)
    return مسار
"""

صور = """# -*- coding: utf-8 -*-
# مكتبة_الصور — واجهة عربية فوق Pillow
from PIL import Image as _Image
from PIL import ImageFilter as _F

def افتح(مسار):
    return _Image.open(مسار)

def حجم(صورة):
    return صورة.size

def احفظ(صورة, مسار):
    صورة.save(مسار)
    return مسار

def غيّر_الحجم(صورة, عرض, ارتفاع):
    return صورة.resize((عرض, ارتفاع))

def رمادي(صورة):
    return صورة.convert('L')

def أدر(صورة, زاوية):
    return صورة.rotate(زاوية)

def ضبابي(صورة):
    return صورة.filter(_F.BLUR)
"""

تعلم = """# -*- coding: utf-8 -*-
# مكتبة_التعلم — واجهة عربية فوق Scikit-learn
import numpy as _np
from sklearn.linear_model import LinearRegression as _Lin


class نموذج_انحدار:
    def __init__(ذات):
        ذات._نموذج = _Lin()

    def درّب(ذات, س, ص):
        ذات._نموذج.fit(_np.array(س).reshape(-1, 1), ص)
        return ذات

    def تنبأ(ذات, قيم):
        return ذات._نموذج.predict(_np.array(قيم).reshape(-1, 1)).tolist()


def انحدار_خطي():
    return نموذج_انحدار()
"""

علمي = """from scipy import integrate, spatial

def تكامل(قيم, نقاط):
    return float(integrate.trapezoid(قيم, x=نقاط))

def مسافة(أ, ب):
    return float(spatial.distance.euclidean(أ, ب))
"""
طلبات = """import requests
from urllib.parse import urlsplit

def _رابط(عنوان):
    parsed = urlsplit(عنوان)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname:
        raise ValueError('يلزم عنوان HTTP أو HTTPS صالح')
    return عنوان

def احصل(عنوان, مهلة=10):
    with requests.get(_رابط(عنوان), timeout=مهلة) as response:
        response.raise_for_status()
        return response.text

def جيسون(عنوان, مهلة=10):
    with requests.get(_رابط(عنوان), timeout=مهلة) as response:
        response.raise_for_status()
        return response.json()

def أرسل_جيسون(عنوان, بيانات, مهلة=10):
    with requests.post(_رابط(عنوان), json=بيانات, timeout=مهلة) as response:
        response.raise_for_status()
        return response.json()
"""

السجل = {
    'مكتبة_الفاروق': {'إصدار':'1.0.0','وصف':'تحليل محلي للنصوص وCSV وبحث وإخفاء أنماط؛ AlFarouqAI alpha', 'اعتماديات':['alfarouqai'], 'المصدر':'from arab.farouq_bridge import حلل_نص, حلل_العربية, حلل_جدولا, اقرأ_نصا, ابحث, اخف_بيانات\n'},
    'مكتبة_الحساب_العلمي': {'إصدار':'1.0.0','وصف':'التكامل العددي والمسافات عبر SciPy','اعتماديات':['scipy'],'المصدر':علمي},
    'مكتبة_طلبات_الويب': {'إصدار':'1.0.0','وصف':'طلبات HTTP وJSON عبر Requests','اعتماديات':['requests'],'المصدر':طلبات},
    'مكتبة_المصفوفات': {'إصدار': '1.0.0', 'وصف': 'الحساب العلمي والمصفوفات — مبنية على NumPy', 'اعتماديات': ['numpy'], 'المصدر': مصفوفات},
    'مكتبة_البيانات': {'إصدار': '1.0.0', 'وصف': 'تحليل البيانات والجداول — مبنية على Pandas', 'اعتماديات': ['pandas'], 'المصدر': بيانات},
    'مكتبة_الرسوم': {'إصدار': '1.0.0', 'وصف': 'الرسوم البيانية — مبنية على Matplotlib', 'اعتماديات': ['matplotlib'], 'المصدر': رسوم},
    'مكتبة_الصور': {'إصدار': '1.0.0', 'وصف': 'معالجة الصور — مبنية على Pillow', 'اعتماديات': ['PIL'], 'المصدر': صور},
    'مكتبة_التعلم': {'إصدار': '1.0.0', 'وصف': 'تعلم الآلة — مبنية على Scikit-learn', 'اعتماديات': ['sklearn', 'numpy'], 'المصدر': تعلم},
}


السجل.update(NATIVE)

ALIASES = dict.fromkeys(('نمباي','numpy'),'مكتبة_المصفوفات') | dict.fromkeys(('بانداز','pandas'),'مكتبة_البيانات') | dict.fromkeys(('ماتبلوتليب','matplotlib'),'مكتبة_الرسوم') | dict.fromkeys(('سكيت_ليرن','sklearn','scikit_learn'),'مكتبة_التعلم')

def canonical(name):
    import unicodedata
    normalized = unicodedata.normalize('NFC', name)
    return ALIASES.get(normalized.casefold(), normalized)


def _تأكد_مجلد():
    os.makedirs(مجلد_المكتبات, exist_ok=True)


def _مسار(اسم):
    if اسم not in السجل:
        raise ValueError('اسم مكتبة غير مسموح: ' + اسم)
    return os.path.join(مجلد_المكتبات, اسم + ('.arab' if اسم in NATIVE else '.py'))


def _مسار_بطاقة(اسم):
    if اسم not in السجل:
        raise ValueError('اسم مكتبة غير مسموح: ' + اسم)
    return os.path.join(مجلد_المكتبات, اسم + '.json')


def مثبتة(اسم):
    return اسم in السجل and os.path.isfile(_مسار(اسم)) and os.path.isfile(_مسار_بطاقة(اسم))


def source_path(name):
    return Path(_مسار(name)) if name in NATIVE and مثبتة(name) else None


def حمّل(اسم):
    if اسم in NATIVE:
        from arab.interpreter import مفسر
        from types import SimpleNamespace
        engine=مفسر()
        old=set(engine.عالم.قيم)
        engine.نفذ_مصدر(Path(_مسار(اسم)).read_text(encoding='utf-8'), _مسار(اسم))
        return SimpleNamespace(**{k:v for k,v in engine.عالم.قيم.items() if k not in old})
    importlib.invalidate_caches()
    spec = importlib.util.spec_from_file_location('arab_pkg_' + اسم, _مسار(اسم))
    وحدة = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(وحدة)
    return وحدة


def _الاعتماديات_جاهزة(اعتماديات):
    ناقصة=[]
    for module in اعتماديات:
        dist,version_range=DISTRIBUTIONS[module]
        try:
            if not metadata.version(dist) in SpecifierSet(version_range): ناقصة.append(module)
            elif importlib.util.find_spec(module) is None: ناقصة.append(module)
        except (metadata.PackageNotFoundError, ImportError, ValueError): ناقصة.append(module)
    return ناقصة


def ثبت(اسم):
    if اسم not in السجل:
        print('خطأ: المكتبة غير موجودة في السجل: ' + اسم)
        return 1
    _تأكد_مجلد()
    بيانات_م=السجل[اسم]
    ناقصة=_الاعتماديات_جاهزة(بيانات_م['اعتماديات'])
    if ناقصة:
        if getattr(sys, 'frozen', False):
            print('هذه مكتبة Python اختيارية لا يمكن تثبيتها في الحزمة التنفيذية الحالية. استخدم بيئة تطوير Python، أو مكتبة_الإحصاء المكتوبة بعرب.')
            return 1
        specs=[DISTRIBUTIONS[x][0] + DISTRIBUTIONS[x][1] for x in ناقصة]
        print('تثبيت اعتماديات اختيارية معزولة: ' + '، '.join(specs))
        pip_args = [sys.executable,'-m','pip','install','--disable-pip-version-check','--no-input','--upgrade']
        # venv installs must land in the selected environment, not a shared target
        # shadowing another environment's scientific packages.
        if sys.prefix == sys.base_prefix:
            pip_args.extend(['--target', مجلد_الاعتماديات])
        result=subprocess.run([*pip_args,*specs])
        if result.returncode:
            print('فشل تثبيت الاعتماديات؛ لم تتغير المكتبة.')
            return 1
        importlib.invalidate_caches()
        if _الاعتماديات_جاهزة(بيانات_م['اعتماديات']):
            print('الاعتماديات غير متوافقة؛ أعد تشغيل المحرك وتحقق من الإصدارات.')
            return 1
    target=Path(_مسار(اسم)); card=Path(_مسار_بطاقة(اسم))
    previous=target.read_bytes() if target.exists() else None
    oldcard=card.read_bytes() if card.exists() else None
    data=بيانات_م['المصدر'].encode('utf-8')
    try:
        with tempfile.NamedTemporaryFile(dir=مجلد_المكتبات,delete=False) as f:
            temp=Path(f.name);f.write(data)
        os.replace(temp,target)
        حمّل(اسم)  # execute import before accepting a library, never fixed results
        versions={DISTRIBUTIONS[m][0]:metadata.version(DISTRIBUTIONS[m][0]) for m in بيانات_م['اعتماديات']}
        details={'اسم':اسم,'إصدار':بيانات_م['إصدار'],'وصف':بيانات_م['وصف'],
            'اعتماديات':versions,'sha256':hashlib.sha256(data).hexdigest()}
        with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=مجلد_المكتبات,delete=False) as f:
            temp=Path(f.name);json.dump(details,f,ensure_ascii=False,indent=2)
        os.replace(temp,card)
    except Exception as error:
        if previous is None: target.unlink(missing_ok=True)
        else: target.write_bytes(previous)
        if oldcard is None: card.unlink(missing_ok=True)
        else: card.write_bytes(oldcard)
        if 'temp' in locals(): temp.unlink(missing_ok=True)
        print('فشل التحقق وتراجع التثبيت: ' + str(error))
        return 1
    print('تم تثبيت مكتبة "' + اسم + '" الإصدار ' + بيانات_م['إصدار'])
    return 0


def احذف(اسم):
    if not مثبتة(اسم):
        print('المكتبة "' + اسم + '" غير مثبتة أصلاً.')
        return 1
    os.remove(_مسار(اسم))
    if os.path.exists(_مسار_بطاقة(اسم)):
        os.remove(_مسار_بطاقة(اسم))
    توقيع = 'arab_pkg_' + اسم
    if توقيع in sys.modules:
        del sys.modules[توقيع]
    print('تم حذف مكتبة "' + اسم + '".')
    return 0


def حدث(اسم):
    if not مثبتة(اسم):
        print('المكتبة "' + اسم + '" غير مثبتة — استخدم: عرب ثبت مكتبة ' + اسم)
        return 1
    return ثبت(اسم)


def اعرض():
    _تأكد_مجلد()
    print('== المكتبات المثبتة ==')
    وجدت = False
    for اسم in sorted(السجل):
        if مثبتة(اسم):
            with open(_مسار_بطاقة(اسم), encoding='utf-8') as ملف:
                بطاقة = json.load(ملف)
            print('  [مثبتة] ' + اسم + ' — ' + بطاقة['إصدار'] + ' — ' + بطاقة['وصف'])
            وجدت = True
    if not وجدت:
        print('  (لا شيء)')
    print('== المتاح للتثبيت ==')
    for اسم in sorted(السجل):
        حالة = 'مثبتة' if مثبتة(اسم) else 'غير مثبتة'
        print('  [' + حالة + '] ' + اسم + ' — ' + السجل[اسم]['وصف'])
    return 0


def معلومات(اسم):
    if اسم not in السجل:
        print('خطأ: المكتبة "' + اسم + '" غير موجودة.')
        return 1
    ب = السجل[اسم]
    print('الاسم: ' + اسم)
    print('الإصدار: ' + ب['إصدار'])
    print('الوصف: ' + ب['وصف'])
    print('الحالة: ' + ('مثبتة' if مثبتة(اسم) else 'غير مثبتة'))
    print('الاعتماديات: ' + '، '.join(ب['اعتماديات']))
    return 0


def تحقق():
    _تأكد_مجلد()
    نجاح = True
    for اسم in sorted(السجل):
        if not مثبتة(اسم):
            continue
        ناقصة = _الاعتماديات_جاهزة(السجل[اسم]['اعتماديات'])
        if ناقصة:
            print('[فاشلة] ' + اسم + ' — ناقص: ' + '، '.join(ناقصة))
            نجاح = False
            continue
        try:
            card=json.loads(Path(_مسار_بطاقة(اسم)).read_text(encoding='utf-8'))
            actual=hashlib.sha256(Path(_مسار(اسم)).read_bytes()).hexdigest()
            if card.get('sha256') != actual: raise ValueError('بصمة المكتبة غير مطابقة؛ أعد التثبيت')
            حمّل(اسم)
            print('[سليمة] ' + اسم + ' — ' + السجل[اسم]['إصدار'])
        except Exception as خطأ:
            print('[فاشلة] ' + اسم + ' — ' + str(خطأ))
            نجاح = False
    if نجاح:
        print('كل المكتبات المثبتة سليمة.')
        return 0
    return 1


def ابحث(عبارة):
    import unicodedata
    def key(value):
        value = unicodedata.normalize('NFKD', value).casefold().replace('_', ' ')
        return ''.join(c for c in value if not unicodedata.combining(c)).split()
    terms = key(عبارة)
    if not terms:
        print('أدخل عبارة بحث غير فارغة.'); return 2
    matches = []
    for name, item in sorted(السجل.items()):
        content = ' '.join(key(name + ' ' + item['وصف'] + ' ' + ' '.join(DISTRIBUTIONS[x][0] for x in item['اعتماديات'])))
        if all(term in content for term in terms):
            matches.append(name)
            print(f'{name} • {item["إصدار"]} • {"مثبتة" if مثبتة(name) else "غير مثبتة"} • {item["وصف"]}')
    if not matches:
        print('لا نتائج في السجل المحلي.'); return 1
    return 0
