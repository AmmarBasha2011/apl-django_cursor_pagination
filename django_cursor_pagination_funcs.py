"""مولّد تلقائياً — مكتبة django_cursor_pagination لـ APL.

مكتبة cursor_pagination للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cursor_pagination، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CURSOR_PAGINATION_FUNCS = {
    "كورسور_باجيناتيون_اعكس_ورديرينج": "cursor_pagination.reverse_ordering",
    "كورسور_باجيناتيون_كورسور_باج": "cursor_pagination.CursorPage",
    "كورسور_باجيناتيون_كورسور_باجيناتور": "cursor_pagination.CursorPaginator",
    "كورسور_باجيناتيون_كورسور_باجيناتور_اباج": "cursor_pagination.CursorPaginator.apage",
    "كورسور_باجيناتيون_كورسور_باجيناتور_ابلي_كورسور": "cursor_pagination.CursorPaginator.apply_cursor",
    "كورسور_باجيناتيون_كورسور_باجيناتور_باج": "cursor_pagination.CursorPaginator.page",
    "كورسور_باجيناتيون_كورسور_باجيناتور_بوسيتيون_فروم_ينستانك": "cursor_pagination.CursorPaginator.position_from_instance",
    "كورسور_باجيناتيون_كورسور_باجيناتور_ديكود_كورسور": "cursor_pagination.CursorPaginator.decode_cursor",
    "كورسور_باجيناتيون_كورسور_باجيناتور_كورسور": "cursor_pagination.CursorPaginator.cursor",
    "كورسور_باجيناتيون_كورسور_باجيناتور_ينكود_كورسور": "cursor_pagination.CursorPaginator.encode_cursor",
    "كورسور_باجيناتيون_ينفاليد_كورسور": "cursor_pagination.InvalidCursor",
}

DJANGO_CURSOR_PAGINATION_CONSTS = {
}

IMPORT_MODULES = ['cursor_pagination']
IMPORT_CHECK = r"(?<![\w.])(?:cursor_pagination)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CURSOR_PAGINATION_HELP = [
    "# django_cursor_pagination - مكتبة cursor_pagination للغة APL",
]

_DJANGO_CURSOR_PAGINATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_cursor_pagination_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CURSOR_PAGINATION_CONSTS:
        return DJANGO_CURSOR_PAGINATION_CONSTS[word]
    if word in DJANGO_CURSOR_PAGINATION_FUNCS:
        return DJANGO_CURSOR_PAGINATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CURSOR_PAGINATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CURSOR_PAGINATION_TOKEN.sub(_django_cursor_pagination_replace, text)
