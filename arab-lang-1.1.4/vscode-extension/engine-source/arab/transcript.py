"""Opt-in transcript. The program retains its original stdin and terminal output."""
import contextlib
import json
import sys
import threading


class Stream:
    def __init__(self, target, journal, channel, lock):
        self.target, self.journal, self.channel, self.lock = target, journal, channel, lock

    def write(self, text):
        with self.lock:
            count = self.target.write(text)
            if text and self.journal.tell() < 8 * 1024 * 1024:
                for start in range(0, min(len(text), 250000), 8192):
                    self.journal.write(json.dumps([self.channel, text[start:start+8192]], ensure_ascii=False) + '\n')
                if len(text) > 250000 or self.journal.tell() >= 8 * 1024 * 1024:
                    self.journal.write(json.dumps(['err','\n[اقتُطع سجل العرض؛ المخرجات الأصلية في الطرفية]\n'], ensure_ascii=False) + '\n')
                self.journal.flush()
        return count

    def flush(self):
        return self.target.flush()

    def __getattr__(self, name):
        return getattr(self.target, name)


@contextlib.contextmanager
def transcript(path):
    # Only a new file is allowed; never overwrite an existing user file.
    with open(path, 'x', encoding='utf-8', newline='\n') as journal:
        lock = threading.RLock()
        with contextlib.redirect_stdout(Stream(sys.stdout, journal, 'out', lock)), contextlib.redirect_stderr(Stream(sys.stderr, journal, 'err', lock)):
            yield
