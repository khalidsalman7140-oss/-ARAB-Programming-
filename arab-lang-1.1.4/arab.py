# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# نقطة الدخول الرسمية للغة عرب
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arab.cli import main

if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print('\nأُوقف البرنامج بواسطة المستخدم.', file=sys.stderr)
        sys.exit(130)
    except (OSError, UnicodeError) as error:
        print('خطأ في الملفات أو الترميز: ' + str(error), file=sys.stderr)
        sys.exit(1)
