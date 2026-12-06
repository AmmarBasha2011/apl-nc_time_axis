"""مولّد تلقائياً — مكتبة nc_time_axis لـ APL.

مكتبة nc_time_axis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nc_time_axis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NC_TIME_AXIS_FUNCS = {
    "نك_وقت_اكسيس_CF_وقت_فورماتير": "nc_time_axis.CFTimeFormatter",
    "نك_وقت_اكسيس_اوتو_CF_وقت_فورماتير": "nc_time_axis.AutoCFTimeFormatter",
    "نك_وقت_اكسيس_اوتو_CF_وقت_فورماتير_بيك_فورمات": "nc_time_axis.AutoCFTimeFormatter.pick_format",
    "نك_وقت_اكسيس_كاليندار_تاريخ_وقت": "nc_time_axis.CalendarDateTime",
    "نك_وقت_اكسيس_نيت_CDF_وقت_تاريخ_فورماتير": "nc_time_axis.NetCDFTimeDateFormatter",
    "نك_وقت_اكسيس_نيت_CDF_وقت_تاريخ_لوكاتور": "nc_time_axis.NetCDFTimeDateLocator",
    "نك_وقت_اكسيس_نيت_CDF_وقت_تاريخ_لوكاتور_تيك_قيم": "nc_time_axis.NetCDFTimeDateLocator.tick_values",
    "نك_وقت_اكسيس_نيت_CDF_وقت_تاريخ_لوكاتور_كومبوت_ريسولوتيون": "nc_time_axis.NetCDFTimeDateLocator.compute_resolution",
    "نك_وقت_اكسيس_نيت_CDF_وقت_كونفيرتير": "nc_time_axis.NetCDFTimeConverter",
    "نك_وقت_اكسيس_نيت_CDF_وقت_كونفيرتير_افتراضي_ونيتس": "nc_time_axis.NetCDFTimeConverter.default_units",
    "نك_وقت_اكسيس_نيت_CDF_وقت_كونفيرتير_اكسيسينفو": "nc_time_axis.NetCDFTimeConverter.axisinfo",
    "نك_وقت_اكسيس_نيت_CDF_وقت_كونفيرتير_كونفيرت": "nc_time_axis.NetCDFTimeConverter.convert",
    "نك_وقت_اكسيس_هل_نومليك": "nc_time_axis.is_numlike",
}

NC_TIME_AXIS_CONSTS = {
}

IMPORT_MODULES = ['nc_time_axis']
IMPORT_CHECK = r"(?<![\w.])(?:nc_time_axis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NC_TIME_AXIS_HELP = [
    "# nc_time_axis - مكتبة nc_time_axis للغة APL",
]

_NC_TIME_AXIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nc_time_axis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NC_TIME_AXIS_CONSTS:
        return NC_TIME_AXIS_CONSTS[word]
    if word in NC_TIME_AXIS_FUNCS:
        return NC_TIME_AXIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NC_TIME_AXIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NC_TIME_AXIS_TOKEN.sub(_nc_time_axis_replace, text)
