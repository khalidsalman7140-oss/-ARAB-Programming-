"""Project manifests, isolated test processes and source distributions."""
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

MANIFEST = 'إعدادات_المشروع.json'
TEMPLATE = {
    'رئيسي.arab': 'استورد المرضى باسم سجل\nاطبع("المواعيد المقررة:", سجل.الإجمالي(٣))\n',
    'المصدر/المرضى.arab': 'من المواعيد استورد احسب\nدالة الإجمالي(عدد_الأيام):\n    أرجع احسب(عدد_الأيام)\n',
    'المصدر/المواعيد.arab': 'دالة احسب(أيام):\n    أرجع أيام * ٢\n',
    'الاختبارات/اختبار_المواعيد.arab': 'من المرضى استورد الإجمالي\nإذا الإجمالي(٣) != ٦:\n    اطبع(1 / 0)\nاطبع("نجح اختبار المواعيد")\n',
    'الموارد/وصف.txt': 'مثال حساب المواعيد، لا يُخزن بيانات مرضى حقيقية.\n',
    'التوثيق/البدء.md': 'شغّل عرب مشروع شغل . ثم عرب مشروع اختبر .\n',
}

def inside(root, name):
    if not isinstance(name,str) or not name or Path(name).is_absolute():
        raise ValueError('مسار نسبي مطلوب في المشروع')
    p = (root / name).resolve()
    if not p.is_relative_to(root): raise ValueError('مسار خارج المشروع: '+name)
    return p

def load(root):
    with (root/MANIFEST).open(encoding='utf-8-sig') as f: manifest=json.load(f)
    if not isinstance(manifest,dict) or manifest.get('صيغة') != 1: raise ValueError('صيغة مشروع غير مدعومة')
    entry=inside(root,manifest['مدخل']); src=tuple(inside(root,n) for n in manifest['مصدر']); tests=inside(root,manifest['اختبارات']); resources=inside(root,manifest['موارد']); docs=inside(root,manifest['توثيق'])
    if not entry.is_file() or entry.suffix!='.arab' or not all(p.is_dir() for p in (*src,tests,resources,docs)):
        raise ValueError('مدخل أو مجلد مشروع مفقود')
    return entry,src,tests,resources,docs

def create(root):
    root.mkdir()
    manifest={'صيغة':1,'مدخل':'رئيسي.arab','مصدر':['المصدر'],'اختبارات':'الاختبارات','موارد':'الموارد','توثيق':'التوثيق'}
    (root/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for name,content in TEMPLATE.items():
        dest=root/name;dest.parent.mkdir(exist_ok=True);dest.write_text(content,encoding='utf-8')
    print('أُنشئ المشروع: '+str(root));return 0

def main(args):
    from arab.cli import _تشغيل_ملف
    if args and args[0] == "نسق":
        from arab.pipeline import main as pipeline_main
        return pipeline_main(args[1:])
    commands={'أنشئ':{2},'شغل':{2,3},'اختبر':{2},'ابن':{3}}
    if not args or len(args) not in commands.get(args[0],()):
        print('عرب مشروع أنشئ|شغل|اختبر <مجلد>؛ عرب مشروع ابن <مجلد> <ناتج.zip>',file=sys.stderr);return 2
    root=Path(args[1]).resolve(); command=args[0]
    try:
        if command=='أنشئ': return create(root)
        entry,src,tests,resources,docs=load(root)
        if command=='شغل':
            file=inside(root,args[2]) if len(args)==3 else entry
            if file.suffix!='.arab': raise ValueError('امتداد الملف يجب أن يكون .arab')
            old=Path.cwd();os.chdir(root)
            try: return _تشغيل_ملف(str(file),src)
            finally: os.chdir(old)
        if command=='اختبر':
            cases=sorted(tests.rglob('اختبار_*.arab'))
            if not cases: raise ValueError('لا توجد اختبارات باسم اختبار_*.arab')
            engine=[sys.executable] if getattr(sys,'frozen',False) else [sys.executable,str(Path(__file__).resolve().parents[1]/'arab.py')]
            failed=0
            for case in cases:
                inside(root,str(case.relative_to(root)))
                try: result=subprocess.run([*engine,'مشروع','شغل',str(root),str(case.relative_to(root))],cwd=root,stdin=subprocess.DEVNULL,timeout=30).returncode
                except subprocess.TimeoutExpired: result=124
                print(f'{case.name}: رمز الخروج {result}',flush=True);failed+=result!=0
            return int(bool(failed))
        out=Path(args[2]).resolve()
        if out.suffix!='.zip': raise ValueError('ملف البناء يجب أن ينتهي بـ .zip')
        paths={root/MANIFEST,entry}
        for directory in (*src,tests,resources,docs):
            for p in directory.rglob('*'):
                if p.is_symlink(): raise ValueError('لا تُوزَّع روابط رمزية: '+str(p))
                if p.is_file() and not any(part.startswith('.') or part=='__pycache__' for part in p.relative_to(root).parts): paths.add(p)
        if out in paths: raise ValueError('ضع الناتج خارج مجلدات المصدر والموارد والاختبارات')
        with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for p in sorted(paths): z.write(p,p.relative_to(root).as_posix())
        print('بُنيت حزمة مصدر: '+str(out));return 0
    except (ValueError,KeyError,TypeError,OSError) as e:
        print('خطأ المشروع: '+str(e),file=sys.stderr);return 1
