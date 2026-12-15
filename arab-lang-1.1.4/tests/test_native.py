import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

from arab.bytecode import compile_source
from arab.parser import خطأ_نحوي

ROOT = Path(__file__).resolve().parents[1]
VM = Path(os.environ.get('ARAB_VM', ROOT/'release/native-linux-x64/arab-vm')).resolve()


@unittest.skipUnless(VM.is_file(), 'ابنِ arab-vm أولاً أو اضبط ARAB_VM')
class NativeTests(unittest.TestCase):
    def run_vm(self, source=None, data=None, stdin=''):
        with tempfile.TemporaryDirectory(prefix='مسار عربي ') as tmp:
            file = Path(tmp)/'البرنامج أولاً.arbc'
            file.write_bytes(compile_source(source) if data is None else data)
            return subprocess.run([VM, file], text=True, encoding='utf-8', input=stdin,
                                  capture_output=True, timeout=8, env={'PATH':'','LC_ALL':'C'})

    def check_output(self, src, expected, stdin=''):
        result = self.run_vm(src, stdin=stdin)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected)
        return result

    def test_unicode_and_interactive(self):
        self.check_output('اجعل الاسم = اسأل("اسمك؟ ")\nاطبع("أهلاً", الاسم, "English ١٢٣ ۱۲۳ ، !")\n',
                          'اسمك؟ أهلاً خالد ٤۲ English ١٢٣ ۱۲۳ ، !\n', 'خالد ٤۲\n')

    def test_functions_closure_recursion(self):
        self.check_output('دالة اصنع(م):\n    دالة تالية(ن):\n        أرجع ن + م\n    أرجع تالية\n'
                          'دالة حاصل(ن):\n    إذا ن <= 1:\n        أرجع 1\n    أرجع ن * حاصل(ن-1)\n'
                          'د = اصنع(٨)\nاطبع(د(۲), حاصل(٥))\n', '10 120\n')

    def test_branches_loops_and_iteration(self):
        self.check_output('س = 0\nكرر ۴ مرات:\n    س += 1\n    إذا س == 2:\n        تابع\n    اطبع(س)\n    إذا س == 3:\n        توقف\n'
                          'لكل ح في "عرب":\n    اطبع(ح)\nطالما س < 5:\n    س += 1\nإذا س != 5:\n    اطبع(0)\nوإلا:\n    اطبع(س)\n', '1\n3\nع\nر\nب\n5\n')

    def test_short_circuit_and_index(self):
        self.check_output('اطبع(0 و (1/0), "نعم" أو (1/0), [1,2][-1], طول("عرب"), "عرب"[-1])\n', '0 نعم 2 3 ب\n')

    def test_exact_integer_comparison_modulus(self):
        self.check_output('اطبع(9007199254740993 > 9007199254740992, -7 % 3, 7 % -3, 2 أس 8)\n', 'True 2 -2 256\n')

    def test_differential_source_and_bytecode(self):
        src = 'ق = [٢, ۳, 4]\nس = 0\nلكل م في ق:\n    س += م\nاطبع(س, ق[0], "عرب"[-١], 3/2)\n'
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'توافق.arab'; p.write_text(src, encoding='utf-8')
            legacy = subprocess.run([sys.executable, ROOT/'arab.py', 'شغل', p], capture_output=True, text=True, encoding='utf-8', timeout=8)
        self.assertEqual(legacy.returncode, 0, legacy.stderr)
        self.check_output(src, legacy.stdout)

    def test_line_and_division_error(self):
        r = self.run_vm('س = 3\nاطبع(س/0)\n')
        self.assertEqual(r.returncode, 1)
        self.assertIn('السطر 2: قسمة على صفر', r.stderr)

    def test_type_range_and_recursion_limits(self):
        for src, diagnostic in [('اطبع(9223372036854775807+1)\n','int64'),
                                ('كرر "نص" مرات:\n    اطبع(1)\n','يلزم عدد صحيح'),
                                ('دالة كر(ن):\n    أرجع كر(ن)\nكر(0)\n','حد النداءات')]:
            with self.subTest(src=src):
                r = self.run_vm(src)
                self.assertEqual(r.returncode, 1)
                self.assertIn(diagnostic, r.stderr)

    def test_invalid_bytecode(self):
        sample = compile_source('اطبع(٣)\n')
        bad_jump = b'ARBC\x01\0\0\0'+struct.pack('<IIII',0,1,0,1)+struct.pack('<BIq',25,1,99)
        for b in (b'ARBC\x02\0\0\0', sample[:-1], sample+b'?', bad_jump):
            with self.subTest(bytecode=b):
                r = self.run_vm(data=b)
                self.assertEqual(r.returncode, 1)
                self.assertIn('خطأ', r.stderr)

    def test_explicit_rejections(self):
        for src in ('استورد الرياضيات\n', 'قام = {"ا": 1}\n', 'أرجع 1\n'):
            with self.subTest(src=src), self.assertRaises(خطأ_نحوي): compile_source(src)

    def test_deterministic_bytes_and_cli_non_overwrite(self):
        src = 'اطبع(٣)\n'
        self.assertEqual(compile_source(src), compile_source(src))
        with tempfile.TemporaryDirectory() as tmp:
            path, out = (Path(tmp)/n for n in ('مدخل.arab','مخرج.arbc'))
            path.write_bytes(b'\xef\xbb\xbf'+src.encode()); args = [sys.executable, ROOT/'arab.py', 'ترجم', path, out]
            self.assertEqual(subprocess.run(args, timeout=8).returncode, 0)
            before = out.read_bytes()
            self.assertEqual(subprocess.run(args, timeout=8, capture_output=True).returncode, 1)
            self.assertEqual(out.read_bytes(), before)
            self.assertEqual(before, compile_source(src))
