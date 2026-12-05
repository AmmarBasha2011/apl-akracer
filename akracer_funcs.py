"""مولّد تلقائياً — مكتبة akracer لـ APL.

مكتبة py_mini_racer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_mini_racer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AKRACER_FUNCS = {
    "بي_ميني_راسير_بي_ميني_راسير_JSOOM_استثناء": "py_mini_racer.py_mini_racer.JSOOMException",
    "بي_ميني_راسير_بي_ميني_راسير_JS_بارس_استثناء": "py_mini_racer.py_mini_racer.JSParseException",
    "بي_ميني_راسير_بي_ميني_راسير_JS_سيمبول": "py_mini_racer.py_mini_racer.JSSymbol",
    "بي_ميني_راسير_بي_ميني_راسير_JS_فونكتيون": "py_mini_racer.py_mini_racer.JSFunction",
    "بي_ميني_راسير_بي_ميني_راسير_JS_كونفيرسيون_استثناء": "py_mini_racer.py_mini_racer.JSConversionException",
    "بي_ميني_راسير_بي_ميني_راسير_JS_مهلة_استثناء": "py_mini_racer.py_mini_racer.JSTimeoutException",
    "بي_ميني_راسير_بي_ميني_راسير_JS_وبجيكت": "py_mini_racer.py_mini_racer.JSObject",
    "بي_ميني_راسير_بي_ميني_راسير_JS_يفال_استثناء": "py_mini_racer.py_mini_racer.JSEvalException",
    "بي_ميني_راسير_بي_ميني_راسير_اري_بوفير_بيت": "py_mini_racer.py_mini_racer.ArrayBufferByte",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير": "py_mini_racer.py_mini_racer.MiniRacer",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_أساس_استثناء": "py_mini_racer.py_mini_racer.MiniRacerBaseException",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_أنواع": "py_mini_racer.py_mini_racer.MiniRacerTypes",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_استدعاء": "py_mini_racer.py_mini_racer.MiniRacer.call",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_ضبط_سوفت_ميموري_حد": "py_mini_racer.py_mini_racer.MiniRacer.set_soft_memory_limit",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_قيمة": "py_mini_racer.py_mini_racer.MiniRacerValue",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_قيمة_إلى_بيثون": "py_mini_racer.py_mini_racer.MiniRacerValue.to_python",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_قيمة_ستروكت": "py_mini_racer.py_mini_racer.MiniRacerValueStruct",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_لو_ميموري_نوتيفيكاتيون": "py_mini_racer.py_mini_racer.MiniRacer.low_memory_notification",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_هيب_إحصاءات": "py_mini_racer.py_mini_racer.MiniRacer.heap_stats",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_هيب_سنابشوت": "py_mini_racer.py_mini_racer.MiniRacer.heap_snapshot",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_واس_سوفت_ميموري_حد_ريتشيد": "py_mini_racer.py_mini_racer.MiniRacer.was_soft_memory_limit_reached",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_يفال": "py_mini_racer.py_mini_racer.MiniRacer.eval",
    "بي_ميني_راسير_بي_ميني_راسير_ميني_راسير_يكسيكوت": "py_mini_racer.py_mini_racer.MiniRacer.execute",
    "بي_ميني_راسير_بي_ميني_راسير_هل_ونيكود": "py_mini_racer.py_mini_racer.is_unicode",
    "بي_ميني_راسير_بي_ميني_راسير_ورونج_ريتورن_نوع_استثناء": "py_mini_racer.py_mini_racer.WrongReturnTypeException",
}

AKRACER_CONSTS = {
    "بي_ميني_راسير_بي_ميني_راسير_يكستينسيون_NAME": "py_mini_racer.py_mini_racer.EXTENSION_NAME",
    "بي_ميني_راسير_بي_ميني_راسير_يكستينسيون_PATH": "py_mini_racer.py_mini_racer.EXTENSION_PATH",
}

IMPORT_MODULES = ['py_mini_racer', 'py_mini_racer.py_mini_racer']
IMPORT_CHECK = r"(?<![\w.])(?:py_mini_racer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AKRACER_HELP = [
    "# akracer - مكتبة py_mini_racer للغة APL",
]

_AKRACER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _akracer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AKRACER_CONSTS:
        return AKRACER_CONSTS[word]
    if word in AKRACER_FUNCS:
        return AKRACER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AKRACER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AKRACER_TOKEN.sub(_akracer_replace, text)
