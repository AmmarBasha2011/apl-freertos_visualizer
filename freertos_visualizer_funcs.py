"""مولّد تلقائياً — مكتبة freertos_visualizer لـ APL.

مكتبة freertos_visualizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية freertos_visualizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREERTOS_VISUALIZER_FUNCS = {
    "فريرتوس_فيسواليزير_فيسواليز_تاسك_فيسواليزاتيون": "freertos_visualizer.visualize.TaskVisualization",
    "فريرتوس_فيسواليزير_فيسواليز_تاسك_فيسواليزاتيون_بلوت_تاسك_ستاتيس": "freertos_visualizer.visualize.TaskVisualization.plot_task_states",
    "فريرتوس_فيسواليزير_فيسواليز_تاسك_فيسواليزاتيون_حدّث_تاسك_ستاتيس": "freertos_visualizer.visualize.TaskVisualization.update_task_states",
    "فريرتوس_فيسواليزير_فيسواليز_تاسك_فيسواليزاتيون_ينيت_UI": "freertos_visualizer.visualize.TaskVisualization.initUI",
    "فريرتوس_فيسواليزير_فيسواليز_مبل_كانفاس": "freertos_visualizer.visualize.MplCanvas",
    "فريرتوس_فيسواليزير_فيسواليز_مين": "freertos_visualizer.visualize.main",
}

FREERTOS_VISUALIZER_CONSTS = {
}

IMPORT_MODULES = ['freertos_visualizer', 'freertos_visualizer.visualize']
IMPORT_CHECK = r"(?<![\w.])(?:freertos_visualizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREERTOS_VISUALIZER_HELP = [
    "# freertos_visualizer - مكتبة freertos_visualizer للغة APL",
]

_FREERTOS_VISUALIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _freertos_visualizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREERTOS_VISUALIZER_CONSTS:
        return FREERTOS_VISUALIZER_CONSTS[word]
    if word in FREERTOS_VISUALIZER_FUNCS:
        return FREERTOS_VISUALIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREERTOS_VISUALIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREERTOS_VISUALIZER_TOKEN.sub(_freertos_visualizer_replace, text)
