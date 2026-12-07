"""مولّد تلقائياً — مكتبة minchin_text لـ APL.

مكتبة minchin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minchin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINCHIN_TEXT_FUNCS = {
    "مينتشين_نص_انتظار": "minchin.text.wait",
    "مينتشين_نص_انسويرس": "minchin.text.Answers",
    "مينتشين_نص_بروجريسبار": "minchin.text.progressbar",
    "مينتشين_نص_بروجريسبار_حدّث": "minchin.text.progressbar.update",
    "مينتشين_نص_بروجريسبار_ريسيت": "minchin.text.progressbar.reset",
    "مينتشين_نص_برينت_كولس": "minchin.text.print_cols",
    "مينتشين_نص_تيتل": "minchin.text.title",
    "مينتشين_نص_جلب_تيرمينال_حجم": "minchin.text.get_terminal_size",
    "مينتشين_نص_رينبو_برينت": "minchin.text.rainbow_print",
    "مينتشين_نص_سوبتيتل": "minchin.text.subtitle",
    "مينتشين_نص_سينتيريد": "minchin.text.centered",
    "مينتشين_نص_طول_نو_انسي": "minchin.text.length_no_ansi",
    "مينتشين_نص_فيرسيون_رقم_نص": "minchin.text.version_number_str",
    "مينتشين_نص_كلوك_عند_يمين": "minchin.text.clock_on_right",
    "مينتشين_نص_كويري_يس_كويت": "minchin.text.query_yes_quit",
    "مينتشين_نص_كويري_يس_نو": "minchin.text.query_yes_no",
    "مينتشين_نص_كويري_يس_نو_كل": "minchin.text.query_yes_no_all",
    "مينتشين_نص_كويري_يس_نو_كل_لاشيء": "minchin.text.query_yes_no_all_none",
}

MINCHIN_TEXT_CONSTS = {
}

IMPORT_MODULES = ['minchin', 'minchin.text']
IMPORT_CHECK = r"(?<![\w.])(?:minchin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINCHIN_TEXT_HELP = [
    "# minchin_text - مكتبة minchin للغة APL",
]

_MINCHIN_TEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minchin_text_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINCHIN_TEXT_CONSTS:
        return MINCHIN_TEXT_CONSTS[word]
    if word in MINCHIN_TEXT_FUNCS:
        return MINCHIN_TEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINCHIN_TEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINCHIN_TEXT_TOKEN.sub(_minchin_text_replace, text)
