# عرب 1.1.4 · تقرير هندسي / Engineering report

## الهوية والمعمارية
عرب لغة ذات قواعد عربية وشجرة تنفيذ خاصة. `lexer.py` يحوّل المصدر إلى رموز، و`parser.py` يبني AST، و`validation.py` يفحص سياق التحكم، و`interpreter.py` يقيّم العقد داخل نطاقات معجمية. يستخدم التنفيذ CPython لإدارة الذاكرة (عد المراجع وجمع الدورات)، والموارد الخارجية تُغلق عبر واجهاتها. لا يولّد المحرك شيفرة Python من أوامر المستخدم، لكنه ليس مستقلاً عنها. CLI يدير UTF-8 ورسائل التشخيص، واستيراد الوحدات يوفر وحدات قياسية وملفات عرب محلية وأغلفة مثبتة. لا توجد sandbox.

## قواعد الإصدار (مرجع موجز)
المصدر UTF-8 مع BOM اختياري؛ الترويسة تتبعها `:` وسطر جديد ثم كتلة إزاحة. الإزاحة تتراجع إلى مستوى سابق. `#` تعليق خارج النصوص. الأسماء تبدأ بحرف Unicode أو `_`؛ تليها حروف أو أرقام أو علامات تشكيل أو `_`، وتطبّع إلى NFC. تقبل الأعداد الأرقام `012` و`٠١٢` و`۰۱۲` والفاصل `.` أو `٫`. الفاصلة `،` مرادفة لـ `,`.

```ebnf
program     = { statement } ;
block       = NEWLINE INDENT statement { statement } DEDENT ;
if          = 'إذا' ['كان'] expression ':' block ['وإلا' ':' block] ;
while       = 'طالما' expression ':' block ;
foreach     = 'لكل' NAME 'في' expression ':' block ;
repeat      = 'كرر' expression 'مرات' ':' block ;
function    = 'دالة' NAME '(' [ names ] ')' ':' block ;
class       = 'صنف' NAME ':' NEWLINE INDENT function { function } DEDENT ;
try         = 'حاول' ':' block 'التقط' [NAME] ':' block ;
import      = 'استورد' ['مكتبة'] NAME ['باسم' NAME]
            | 'من' NAME 'استورد' member ['باسم' NAME] ;
```

هذه مقتطفات مواصفة وليست نحوًا آلياً مكتملاً. الجمل البسيطة تشمل الإسناد والنداء و`أرجع` و`توقف` و`تابع`. أسبقية التعبير من الأدنى: `أو`، `و`، المقارنات، الجمع والطرح، الضرب والقسمة والباقي، الأس، الأحادي، النداء والفهرسة. الأس يميني؛ لا تعتمد على المقارنات المتسلسلة. القوائم والقواميس قابلة للتعديل، والأعداد الصحيحة لا تمر عبر float عند تحويل نص صحيح. لا توجد وراثة أو async في القواعد الحالية. انظر [الدليل العربي](GUIDE_AR.md) و[English guide](GUIDE_EN.md).

## البدء والتطبيقات
ثبّت VSIX من Extensions → Install from VSIX. افتح مجلداً موثوقاً واحفظ ملف `.arab` واضغط Run؛ التنفيذ والإدخال والأخطاء في Integrated Terminal. مثال `دفتر_المصروفات.arab` يستخدم واجهة Tk ومخزن SQLite محلياً مع معاملات SQL مربوطة. شغّله من مصدر Python مع Tk وشاشة؛ الحزمة المضمّنة لا تشمل Tk. استخدم `عرب ابحث مكتبة NumPy` للبحث في السجل المحلي، ثم أوامر `معلومات/ثبت/تحقق/حدث/احذف`. البحث ليس سجلاً عالمياً. الأغلفة السابقة والفاروق تبقى اختيارية؛ لا ادعاء لربط OpenCV أو PyTorch أو TensorFlow أو إطار ويب جديد في هذا الإصدار.

## Architecture and trade-offs
This release retains the tree-walking interpreter rather than replacing it with a VM. A future native interpreter should first freeze semantic fixtures, port the parser and evaluation model, then separate third-party Python integration from the core. LLVM is premature without a stable value model; bytecode may be useful after profiling. Current source modules use lexical environments and the host manages memory; file, database, and window resources must be closed explicitly. The runtime is not sandboxed.

The VS Code extension runs a genuine process in its integrated terminal. Optional Arabic reading view does not change terminal shaping. For desktop development the expense tracker creates an actual Tk window, handles callbacks written in ARAB, validates input and persists expenses in SQLite. Source Python with Tk is required. Browser frameworks, model accelerators, and Windows GUI acceptance are not certified. Use the included tests and release report for executed results, rather than inferring support from import names.

See [installation](INSTALL_AR.md), [publishing](PUBLISH_AR_EN.md), [tested Farouq APIs](FAROUQ_AR.md), and `reports/TEST_REPORT_AR.md` in the distribution. Release candidates retain the existing publisher ID; Marketplace publication needs owner authorization. There is no claim of publication, native independence, or universal Arabic shaping in Terminal.
