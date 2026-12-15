"""ARAB AST to portable, versioned bytecode. Build-time Python; no execution here."""
import math
import struct

from arab.lexer import tokenize
from arab.parser import parse, خطأ_نحوي
from arab.validation import validate

OPS = ('Nil True False Int Float Text Load Store Pop Dup Swap Neg Not Add Sub Mul Div Mod Pow Eq Ne Lt Le Gt Ge Jump Jf Jt Call Closure Ret List Index Length Print Input RepeatCount').split()
OP = {name: i for i, name in enumerate(OPS)}
BINARY = dict(zip(('+','-','*','/','%','أس','==','!=','<','<=','>','>='), OPS[13:25]))
BUILTIN = {'طول':'Length', 'اطبع':'Print', 'اسأل':'Input'}


class Compiler:
    def __init__(self):
        self.strings = {}
        self.units = [([], [])]
        self.code = self.units[0][1]
        self.loops = []
        self.hidden = 0
        self.count = 0

    def intern(self, s, line):
        if s not in self.strings:
            if len(self.strings) >= 65535 or len(s.encode('utf-8')) > 1024*1024:
                raise خطأ_نحوي('تجاوز حد النصوص في Bytecode', line)
            self.strings[s] = len(self.strings)
        return self.strings[s]

    def emit(self, op, line, a=0):
        self.count += 1
        if self.count > 400000:
            raise خطأ_نحوي('تجاوز حد تعليمات المترجم', line)
        self.code.append((OP[op], line, a))
        return len(self.code) - 1

    def patch(self, i):
        op, line, _ = self.code[i]
        self.code[i] = (op, line, len(self.code))

    def name(self, op, name, line):
        if name in BUILTIN:
            raise خطأ_نحوي('الدالة المدمجة محجوزة للنداء المباشر في المسار الأصلي: ' + name, line)
        self.emit(op, line, self.intern(name, line))

    def temp(self):
        self.hidden += 1
        return '\x00' + str(self.hidden)

    def expr(self, n):
        kind, *a, line = n
        def emit(op, arg=0): return self.emit(op, line, arg)
        if kind == 'عدد':
            v = a[0]
            if isinstance(v, int):
                if not -(1 << 63) <= v < 1 << 63:
                    raise خطأ_نحوي('العدد خارج نطاق int64 في المسار الأصلي', line)
                emit('Int', v)
            else:
                if not math.isfinite(v):
                    raise خطأ_نحوي('عدد عشري غير محدود', line)
                emit('Float', struct.unpack('<q', struct.pack('<d', v))[0])
        elif kind == 'نص': emit('Text', self.intern(a[0], line))
        elif kind == 'اسم': self.name('Load', a[0], line)
        elif kind == 'منطقي': emit('True' if a[0] else 'False')
        elif kind == 'فارغ': emit('Nil')
        elif kind == 'أحادي':
            if a[0] == '-' and a[1][0:2] == ('عدد', 1 << 63) and type(a[1][1]) is int:
                emit('Int', -(1 << 63))
            else:
                self.expr(a[1]); emit('Neg' if a[0] == '-' else 'Not')
        elif kind == 'عامل':
            op, left, right = a
            self.expr(left)
            if op in {'و', 'أو'}:
                emit('Dup'); done = emit('Jf' if op == 'و' else 'Jt'); emit('Pop')
                self.expr(right); self.patch(done)
            else:
                self.expr(right); emit(BINARY[op])
        elif kind == 'قائمة':
            if len(a[0]) > 4096: raise خطأ_نحوي('قائمة أكبر من الحد', line)
            for v in a[0]: self.expr(v)
            emit('List', len(a[0]))
        elif kind == 'فهرس':
            self.expr(a[0]); self.expr(a[1]); emit('Index')
        elif kind == 'نداء':
            target, args = a
            built = BUILTIN.get(target[1]) if target[0] == 'اسم' else None
            if len(args) > 512: raise خطأ_نحوي('عدد وسائط أكبر من الحد', line)
            if not built: self.expr(target)
            for v in args: self.expr(v)
            emit(built or 'Call', len(args))
        else: raise خطأ_نحوي('تعبير غير مدعوم في المسار الأصلي: ' + kind, line)

    def block(self, nodes):
        for n in nodes: self.stmt(n)

    def stmt(self, n):
        kind, *a, line = n
        def emit(op, arg=0): return self.emit(op, line, arg)
        def name(op, v): self.name(op, v, line)
        if kind == 'تعبير': self.expr(a[0]); emit('Pop')
        elif kind == 'إسناد':
            dest, op, val = a
            if op != '=': name('Load', dest)
            self.expr(val)
            if op != '=': emit(BINARY[op[0]])
            name('Store', dest)
        elif kind == 'إذا':
            self.expr(a[0]); other = emit('Jf'); self.block(a[1])
            if a[2] is not None:
                end = emit('Jump'); self.patch(other); self.block(a[2]); self.patch(end)
            else: self.patch(other)
        elif kind in {'طالما', 'كرر', 'لكل'}:
            if kind == 'طالما':
                cond, body = a; start = len(self.code); self.expr(cond)
            elif kind == 'كرر':
                cond, body = a; counter = self.temp()
                self.expr(cond); emit('RepeatCount'); name('Store', counter)
                start = len(self.code); name('Load', counter); emit('Int', 0); emit('Gt')
            else:
                dest, iterable, body = a; values, index = self.temp(), self.temp()
                self.expr(iterable); name('Store', values)
                emit('Int', 0); name('Store', index)
                start = len(self.code)
                name('Load', index); name('Load', values); emit('Length', 1); emit('Lt')
            end = emit('Jf')
            if kind == 'لكل':
                name('Load', values); name('Load', index); emit('Index'); name('Store', dest)
            breaks, continues = [], []
            self.loops.append((breaks, continues)); self.block(body); self.loops.pop()
            for site in continues: self.patch(site)
            if kind != 'طالما':
                loc = counter if kind == 'كرر' else index
                name('Load', loc); emit('Int', 1); emit('Sub' if kind == 'كرر' else 'Add'); name('Store', loc)
            emit('Jump', start); self.patch(end)
            for site in breaks: self.patch(site)
        elif kind in {'توقف','تابع'}:
            self.loops[-1][int(kind == 'تابع')].append(emit('Jump'))
        elif kind == 'أرجع':
            if a[0] is None: emit('Nil')
            else: self.expr(a[0])
            emit('Ret')
        elif kind == 'دالة':
            dest, params, body = a
            if len(params) > 512 or len(set(params)) != len(params) or BUILTIN.keys() & set(params):
                raise خطأ_نحوي('معاملات متكررة أو محجوزة أو أكثر من الحد', line)
            unit = len(self.units)
            if unit >= 16384: raise خطأ_نحوي('عدد دوال أكبر من الحد', line)
            code = []; self.units.append(([self.intern(p, line) for p in params], code))
            outer, loops = self.code, self.loops
            self.code, self.loops = code, []
            self.block(body); emit('Nil'); emit('Ret')
            self.code, self.loops = outer, loops
            emit('Closure', unit); name('Store', dest)
        else: raise خطأ_نحوي('جملة غير مدعومة في المسار الأصلي: ' + kind, line)

    def encode(self):
        result = bytearray(b'ARBC\x01\0\0\0')
        def count(n): result.extend(struct.pack('<I', n))
        count(len(self.strings))
        for s in self.strings:
            b = s.encode('utf-8'); count(len(b)); result.extend(b)
        count(len(self.units))
        for params, code in self.units:
            count(len(params))
            for p in params: count(p)
            count(len(code))
            for ins in code: result.extend(struct.pack('<BIq', *ins))
        if len(result) > 8*1024*1024: raise خطأ_نحوي('حجم Bytecode يتجاوز 8 MiB', 0)
        return bytes(result)


def compile_source(source):
    try:
        ast = validate(parse(tokenize(source)))
        compiler = Compiler()
        compiler.block(ast[1]); compiler.emit('Nil', 0); compiler.emit('Ret', 0)
        return compiler.encode()
    except RecursionError as e:
        raise خطأ_نحوي('تداخل الشيفرة يتجاوز حد المترجم', 0) from e


def main(args):
    from pathlib import Path
    import sys
    from arab.lexer import خطأ_معجمي
    if len(args) != 2 or Path(args[1]).suffix != '.arbc':
        print('الاستخدام: عرب ترجم ملف.arab ناتج.arbc (مسار تجريبي)', file=sys.stderr)
        return 2
    src, dest = map(Path, args)
    created = False
    try:
        with src.open('rb') as f: data = f.read(2*1024*1024+1)
        if len(data) > 2*1024*1024: raise خطأ_نحوي('المصدر أكبر من 2 MiB', 0)
        output = compile_source(data.decode('utf-8-sig'))
        with dest.open('xb') as f:
            created = True
            f.write(output)
        return 0
    except (خطأ_نحوي, خطأ_معجمي, OSError, UnicodeError) as e:
        if created:
            try: dest.unlink()
            except OSError as cleanup: print('تعذر حذف الملف الناقص: ' + str(cleanup), file=sys.stderr)
        line = getattr(e, 'سطر', 0)
        print(f'عرب — خطأ ترجمة في السطر {line}: {e}', file=sys.stderr)
        return 1
