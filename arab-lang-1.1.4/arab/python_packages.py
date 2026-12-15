# -*- coding: utf-8 -*-
"""Arabic CLI for real pip operations in an explicitly selected virtualenv."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from packaging.requirements import Requirement, InvalidRequirement


def _environment():
    if getattr(sys, 'frozen', False):
        print('هذا محرك مضمّن. اختر بيئة Python افتراضية من أمر عرب: إعداد Python أولاً.', file=sys.stderr)
        return False
    if sys.prefix == sys.base_prefix:
        print('حماية لبيئة النظام: أنشئ بيئة venv واختر مفسرها قبل تعديل حزم Python.', file=sys.stderr)
        return False
    return True


def _requirement(value):
    try:
        req = Requirement(value)
    except InvalidRequirement as error:
        raise ValueError('وصف حزمة غير صالح: ' + str(error)) from error
    if req.url or req.marker:
        raise ValueError('يسمح بأسماء وإصدارات PyPI فقط؛ لا روابط أو شروط منصة داخل الوسيط')
    return str(req)


def _run(arguments):
    # Inherit genuine terminal streams; no shell and no hard-coded success.
    return subprocess.run([sys.executable, '-m', 'pip', '--disable-pip-version-check',
                           *arguments], check=False).returncode


def _lock():
    p = subprocess.run([sys.executable, '-m', 'pip', 'list', '--format=json'],
                       capture_output=True, text=True, encoding='utf-8')
    if p.returncode:
        return p.returncode
    packages = json.loads(p.stdout)
    path = Path(sys.prefix) / 'arab-python-lock.json'
    document = {'python': sys.executable, 'python_version': sys.version.split()[0],
                'packages': sorted(packages, key=lambda p: p['name'].lower())}
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        json.dump(document, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
    return 0


def main(args):
    if getattr(sys, 'frozen', False):
        print('pip غير متاح داخل الحزمة المضمّنة؛ اختر بيئة Python افتراضية.', file=sys.stderr)
        return 2
    usage = 'الاستخدام: عرب بايثون <اعرض|تحقق|معلومات|خطة|ثبت|حدث|احذف> [اسم أو اسم==إصدار]'
    if not args:
        print(usage, file=sys.stderr)
        return 2
    action = args[0]
    if action == 'اعرض' and len(args) == 1:
        return _run(['list'])
    if action == 'تحقق' and len(args) == 1:
        return _run(['check'])
    if action not in ('معلومات', 'خطة', 'ثبت', 'حدث', 'احذف') or len(args) != 2:
        print(usage, file=sys.stderr)
        return 2
    try:
        requirement = _requirement(args[1])
        name = Requirement(requirement).name
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 2
    if action == 'معلومات':
        return _run(['show', name])
    if action != 'خطة' and not _environment():
        return 2
    if action == 'خطة':
        return _run(['install', '--dry-run', '--no-input', requirement])
    commands = {
        'ثبت': ['install', '--no-input', requirement],
        'حدث': ['install', '--upgrade', '--no-input', requirement],
        'احذف': ['uninstall', '--yes', name]
    }
    code = _run(commands[action])
    if code:
        return code
    check = _run(['check'])
    if check:
        print('تغيرت البيئة، لكن pip check اكتشف تعارضاً؛ ليست عملية ذرية. راجع الخطأ أو أعد بناء venv.', file=sys.stderr)
        return check
    return _lock()
