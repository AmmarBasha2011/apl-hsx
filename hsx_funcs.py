"""مولّد تلقائياً — مكتبة hsx لـ APL.

مكتبة hsx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hsx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HSX_FUNCS = {
    "هسكس_هسكس_بارس_اترس": "hsx.hsx.parse_attrs",
    "هسكس_هسكس_بارس_تاج": "hsx.hsx.parse_tag",
    "هسكس_هسكس_تاج_ساورسيس": "hsx.hsx.tag_sources",
    "هسكس_هسكس_تدفق_يفالوات": "hsx.hsx.stream_Evaluate",
    "هسكس_هسكس_جد_ملف": "hsx.hsx.find_file",
    "هسكس_هسكس_جلب_تاجديفس": "hsx.hsx.get_tagdefs",
    "هسكس_هسكس_ستور": "hsx.hsx.store",
    "هسكس_هسكس_سلورب": "hsx.hsx.slurp",
    "هسكس_هسكس_سيمبل_تدفق_بارس": "hsx.hsx.simple_stream_parse",
    "هسكس_هسكس_فيليس": "hsx.hsx.files",
    "هسكس_هسكس_ماك_تاج_بارسير": "hsx.hsx.makeTagParser",
    "هسكس_هسكس_مك_أغلق_تاج_باتيرن": "hsx.hsx.mkCloseTagPattern",
    "هسكس_هسكس_مك_افتح_تاج_باتيرن": "hsx.hsx.mkOpenTagPattern",
    "هسكس_هسكس_مك_سيمبل_تاج_باتيرن": "hsx.hsx.mkSimpleTagPattern",
    "هسكس_هسكس_يفالوات_بلوك_تاج": "hsx.hsx.evaluate_block_tag",
    "هسكس_هسكس_يفالوات_سيمبل_تاج": "hsx.hsx.evaluate_simple_tag",
}

HSX_CONSTS = {
}

IMPORT_MODULES = ['hsx', 'hsx.hsx']
IMPORT_CHECK = r"(?<![\w.])(?:hsx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HSX_HELP = [
    "# hsx - مكتبة hsx للغة APL",
]

_HSX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hsx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HSX_CONSTS:
        return HSX_CONSTS[word]
    if word in HSX_FUNCS:
        return HSX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HSX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HSX_TOKEN.sub(_hsx_replace, text)
