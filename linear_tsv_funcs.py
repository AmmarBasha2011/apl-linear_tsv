"""مولّد تلقائياً — مكتبة linear_tsv لـ APL.

مكتبة tsv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tsv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINEAR_TSV_FUNCS = {
    "تسف_إلى": "tsv.to",
    "تسف_بارس_أسطر": "tsv.parse_lines",
    "تسف_بارس_سطر": "tsv.parse_line",
    "تسف_بارس_فيلد": "tsv.parse_field",
    "تسف_تشيك_سطر_كونسيستينسي": "tsv.check_line_consistency",
    "تسف_ريدير": "tsv.reader",
    "تسف_فورمات_فيلد": "tsv.format_field",
    "تسف_فورمات_فيلدس": "tsv.format_fields",
    "تسف_فورمات_كوليكتيون": "tsv.format_collection",
    "تسف_فينال_باكسلاش_ين_فيلد_هل_فوربيدين": "tsv.FinalBackslashInFieldIsForbidden",
    "تسف_قاموس_ريدير": "tsv.DictReader",
    "تسف_قاموس_وريتير": "tsv.DictWriter",
    "تسف_هل_ناميدتوبل": "tsv.is_namedtuple",
    "تسف_وريتير": "tsv.writer",
    "تسف_وريتير_وريتيرو": "tsv.writer.writerow",
    "تسف_وريتير_وريتيروس": "tsv.writer.writerows",
    "تسف_ون": "tsv.un",
    "تسف_يسكاب_سبيسيال_تشارس": "tsv.escape_special_chars",
}

LINEAR_TSV_CONSTS = {
}

IMPORT_MODULES = ['tsv']
IMPORT_CHECK = r"(?<![\w.])(?:tsv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINEAR_TSV_HELP = [
    "# linear_tsv - مكتبة tsv للغة APL",
]

_LINEAR_TSV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _linear_tsv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINEAR_TSV_CONSTS:
        return LINEAR_TSV_CONSTS[word]
    if word in LINEAR_TSV_FUNCS:
        return LINEAR_TSV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINEAR_TSV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINEAR_TSV_TOKEN.sub(_linear_tsv_replace, text)
