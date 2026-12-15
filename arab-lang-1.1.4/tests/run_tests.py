#!/usr/bin/env python3
# Actual unittest execution, with per-case status/output instead of invented results.
from pathlib import Path
import io,json,sys,time,unittest,contextlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
class EvidenceResult(unittest.TextTestResult):
 def __init__(self,*a,**k):super().__init__(*a,**k);self.evidence=[]
 def startTest(self,test):
  self.started=time.monotonic();self.capture=io.StringIO();self.oldout=sys.stdout;self.olderr=sys.stderr;sys.stdout=self.capture;sys.stderr=self.capture;super().startTest(test)
 def stopTest(self,test):
  sys.stdout=self.oldout;sys.stderr=self.olderr;super().stopTest(test)
 def record(self,test,status,detail=''):
  self.evidence.append({'test':test.id(),'method':'تنفيذ unittest فعلي؛ القيم المتوقعة وassertions في المصدر المسمى نفسه','expected':'اكتمال التنفيذ وتحقيق جميع مطابقات assert المحددة في هذا الاختبار','actual':{'captured_output':self.capture.getvalue(),'assertion_error':detail,'assertions_satisfied':status=='PASS'},'status':status,'seconds':round(time.monotonic()-self.started,4)})
 def addSuccess(self,test):super().addSuccess(test);self.record(test,'PASS')
 def addError(self,test,err):super().addError(test,err);self.record(test,'ERROR',self._exc_info_to_string(err,test))
 def addFailure(self,test,err):super().addFailure(test,err);self.record(test,'FAIL',self._exc_info_to_string(err,test))
 def addSkip(self,test,reason):super().addSkip(test,reason);self.record(test,'SKIP',reason)

def main():
 reports=ROOT/'reports';reports.mkdir(exist_ok=True)
 suite=unittest.defaultTestLoader.discover(str(ROOT/'tests'),pattern='test_*.py')
 with (reports/'unit-tests.log').open('w',encoding='utf-8') as f:
  result=unittest.TextTestRunner(stream=f,verbosity=2,resultclass=EvidenceResult).run(suite)
 (reports/'unit-tests.json').write_text(json.dumps({'run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'results':result.evidence},ensure_ascii=False,indent=2),encoding='utf-8')
 print(f'اختبارات فعلية: {result.testsRun}؛ فشل: {len(result.failures)}؛ أخطاء: {len(result.errors)}؛ متجاوزة: {len(result.skipped)}')
 return 0 if result.wasSuccessful() else 1
if __name__=='__main__':sys.exit(main())
