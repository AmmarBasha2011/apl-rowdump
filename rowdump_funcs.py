"""مولّد تلقائياً — مكتبة rowdump لـ APL.

مكتبة rowdump للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rowdump، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROWDUMP_FUNCS = {
    "رودومب_كور_فرّغ": "rowdump.core.Dump",
    "رودومب_كور_فرّغ_أغلق": "rowdump.core.Dump.close",
    "رودومب_كور_فرّغ_رو": "rowdump.core.Dump.row",
    "رودومب_كور_فرّغ_كولس": "rowdump.core.Dump.cols",
    "رودومب_كور_كولومن": "rowdump.core.Column",
    "رودومب_كور_كولومن_فورمات_قيمة": "rowdump.core.Column.format_value",
}

ROWDUMP_CONSTS = {
}

IMPORT_MODULES = ['rowdump', 'rowdump.core']
IMPORT_CHECK = r"(?<![\w.])(?:rowdump)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROWDUMP_HELP = [
    "# rowdump - مكتبة rowdump للغة APL",
]

_ROWDUMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rowdump_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROWDUMP_CONSTS:
        return ROWDUMP_CONSTS[word]
    if word in ROWDUMP_FUNCS:
        return ROWDUMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROWDUMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROWDUMP_TOKEN.sub(_rowdump_replace, text)
