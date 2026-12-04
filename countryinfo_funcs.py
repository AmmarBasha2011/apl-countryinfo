"""مولّد تلقائياً — مكتبة countryinfo لـ APL.

مكتبة countryinfo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية countryinfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COUNTRYINFO_FUNCS = {
    "كاونترينفو_كاونترينفو_كاونتري_معلومات": "countryinfo.countryinfo.CountryInfo",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_اري": "countryinfo.countryinfo.CountryInfo.area",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_اسم": "countryinfo.countryinfo.CountryInfo.name",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_الت_سبيلينجس": "countryinfo.countryinfo.CountryInfo.alt_spellings",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_بروفينسيس": "countryinfo.countryinfo.CountryInfo.provinces",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_بوبولاتيون": "countryinfo.countryinfo.CountryInfo.population",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_بورديرس": "countryinfo.countryinfo.CountryInfo.borders",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_ترانسلاتيونس": "countryinfo.countryinfo.CountryInfo.translations",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_تلد": "countryinfo.countryinfo.CountryInfo.tld",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_تيميزون_ناميس": "countryinfo.countryinfo.CountryInfo.timezone_names",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_تيميزونيس": "countryinfo.countryinfo.CountryInfo.timezones",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_جوجل": "countryinfo.countryinfo.CountryInfo.google",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_جيو_جسون": "countryinfo.countryinfo.CountryInfo.geo_json",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_ديمونيم": "countryinfo.countryinfo.CountryInfo.demonym",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_ريجيون": "countryinfo.countryinfo.CountryInfo.region",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_سوبريجيون": "countryinfo.countryinfo.CountryInfo.subregion",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_علم": "countryinfo.countryinfo.CountryInfo.flag",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_قاموس": "countryinfo.countryinfo.CountryInfoDict",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كابيتال": "countryinfo.countryinfo.CountryInfo.capital",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كابيتال_لاتلنج": "countryinfo.countryinfo.CountryInfo.capital_latlng",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كالينج_كوديس": "countryinfo.countryinfo.CountryInfo.calling_codes",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كل": "countryinfo.countryinfo.CountryInfo.all",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كورينت_وتك_وفسيت": "countryinfo.countryinfo.CountryInfo.current_utc_offset",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_كورينسيس": "countryinfo.countryinfo.CountryInfo.currencies",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_لاتلنج": "countryinfo.countryinfo.CountryInfo.latlng",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_لانجواجيس": "countryinfo.countryinfo.CountryInfo.languages",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_معلومات": "countryinfo.countryinfo.CountryInfo.info",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_موديل": "countryinfo.countryinfo.CountryInfo.model",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_ناتيف_اسم": "countryinfo.countryinfo.CountryInfo.native_name",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_نيغبورس": "countryinfo.countryinfo.CountryInfo.neighbors",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_ويكي": "countryinfo.countryinfo.CountryInfo.wiki",
    "كاونترينفو_كاونترينفو_كاونتري_معلومات_يسو": "countryinfo.countryinfo.CountryInfo.iso",
    "كاونترينفو_كاونترينفو_يسو_قاموس": "countryinfo.countryinfo.IsoDict",
    "كاونترينفو_كلي_مين": "countryinfo.cli.main",
    "كاونترينفو_موديلس_كاونتري_موديل": "countryinfo.models.CountryModel",
    "كاونترينفو_موديلس_يسو_موديل": "countryinfo.models.IsoModel",
    "كاونترينفو_يكسيبتيونس_كاونتري_نوت_فاوند_خطأ": "countryinfo.exceptions.CountryNotFoundError",
}

COUNTRYINFO_CONSTS = {
}

IMPORT_MODULES = ['countryinfo', 'countryinfo.cli', 'countryinfo.countryinfo', 'countryinfo.exceptions', 'countryinfo.models']
IMPORT_CHECK = r"(?<![\w.])(?:countryinfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COUNTRYINFO_HELP = [
    "# countryinfo - مكتبة countryinfo للغة APL",
]

_COUNTRYINFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _countryinfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COUNTRYINFO_CONSTS:
        return COUNTRYINFO_CONSTS[word]
    if word in COUNTRYINFO_FUNCS:
        return COUNTRYINFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COUNTRYINFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COUNTRYINFO_TOKEN.sub(_countryinfo_replace, text)
