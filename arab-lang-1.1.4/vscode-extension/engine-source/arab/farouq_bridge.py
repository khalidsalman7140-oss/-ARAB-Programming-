"""Tested local adapters for the pinned AlFarouqAI alpha; no network on import."""
from alfarouqai import Client as _Client, KnowledgeBase as _KnowledgeBase
from alfarouqai.arabic import process as _process
from alfarouqai.core import Config as _Config


def حلل_نص(نص):
    return _Client().run('text.analyze', text=نص).to_dict()


def حلل_العربية(نص):
    return _process(text=نص, config=_Config(), stem=False).to_dict()


def حلل_جدولا(مسار):
    return _Client().run('data.profile', data=مسار).to_dict()


def اقرأ_نصا(مسار):
    from pathlib import Path
    if Path(مسار).suffix.lower() != '.txt':
        raise ValueError('هذا الغلاف يدعم TXT فقط؛ صيغ المستندات الأخرى غير معتمدة هنا')
    return _Client().run('document.read', document=مسار).to_dict()


def ابحث(نص, سؤال, حد=3):
    index = _KnowledgeBase()
    index.add(نص)
    return index.search(سؤال, k=حد).to_dict()


def اخف_بيانات(نص):
    return _Client().run('privacy.redact', text=نص).to_dict()
