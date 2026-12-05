"""مولّد تلقائياً — مكتبة jsonschema_markdown لـ APL.

مكتبة jsonschema_markdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonschema_markdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONSCHEMA_MARKDOWN_FUNCS = {
    "جسونستشيما_ماركدون_كونفيرتير_ماركدون_جلب_بروبيرتي_يف_ريف": "jsonschema_markdown.converter.markdown.get_property_if_ref",
    "جسونستشيما_ماركدون_كونفيرتير_ماركدون_جينيرات": "jsonschema_markdown.converter.markdown.generate",
    "جسونستشيما_ماركدون_وتيلس_إنشاء_كونست_ماركدون": "jsonschema_markdown.utils.create_const_markdown",
    "جسونستشيما_ماركدون_وتيلس_إنشاء_ينوم_ماركدون": "jsonschema_markdown.utils.create_enum_markdown",
    "جسونستشيما_ماركدون_وتيلس_رتّب_بروبيرتيس": "jsonschema_markdown.utils.sort_properties",
}

JSONSCHEMA_MARKDOWN_CONSTS = {
}

IMPORT_MODULES = ['jsonschema_markdown', 'jsonschema_markdown.converter.markdown', 'jsonschema_markdown.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonschema_markdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONSCHEMA_MARKDOWN_HELP = [
    "# jsonschema_markdown - مكتبة jsonschema_markdown للغة APL",
]

_JSONSCHEMA_MARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonschema_markdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONSCHEMA_MARKDOWN_CONSTS:
        return JSONSCHEMA_MARKDOWN_CONSTS[word]
    if word in JSONSCHEMA_MARKDOWN_FUNCS:
        return JSONSCHEMA_MARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONSCHEMA_MARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONSCHEMA_MARKDOWN_TOKEN.sub(_jsonschema_markdown_replace, text)
