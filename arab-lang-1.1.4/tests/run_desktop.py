"""Exercise a real Tk event loop and ARAB callbacks against persistent SQLite."""
import json, os, sqlite3, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from arab.interpreter import مفسر
from arab.stdlib import الواجهات

source=ROOT/'examples/دفتر_المصروفات.arab'; original=الواجهات.نافذة.اعرض
results=[]; errors=[]
def automated(window):
    def scenario():
        try:
            _,name,_,amount,state,total,save,close=window._عناصر
            assert window._جذر.winfo_viewable()
            name.insert(0,"قهوة ' عربية"); amount.insert(0,'٠'); save.invoke()
            assert 'موجباً' in state.cget('text')
            assert total.cget('text')=='الإجمالي: 0'
            amount.delete(0,'end'); amount.insert(0,'۲۵');save.invoke()
            assert state.cget('text')=='حُفظ المصروف';assert total.cget('text')=='الإجمالي: 25'
            results.extend(['رفض الصفر دون تغيير المجموع','زر حفظ: استدعاء دالة عرب ومعاملة SQLite وعرض مجموع 25'])
            close.invoke()
        except BaseException as error:
            errors.append(error);window.أغلق()
    window._جذر.after(120,scenario)
    original(window)

with tempfile.TemporaryDirectory() as tmp:
    cwd=os.getcwd();os.chdir(tmp)
    الواجهات.نافذة.اعرض=automated
    try:
        مفسر().نفذ_مصدر(source.read_text(encoding='utf8'),str(source))
        if errors:raise errors[0]
        assert len(results)==2
        with sqlite3.connect('مصروفات.sqlite3') as db:
            assert db.execute('SELECT label,units FROM expenses').fetchall()==[("قهوة ' عربية",25)]
        results.append('إعادة فتح SQLite: صف واحد بالمبلغ 25 والنص العربي كاملاً')
    finally:الواجهات.نافذة.اعرض=original;os.chdir(cwd)
print(json.dumps({'status':'PASS','tests':results,'method':'Tk 8.6 mainloop on real Xvfb display, Tk Button.invoke, ARAB callbacks, actual SQLite database'},ensure_ascii=False,indent=2))
