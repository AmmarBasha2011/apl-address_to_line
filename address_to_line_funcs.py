"""مولّد تلقائياً — مكتبة address_to_line لـ APL.

مكتبة address_to_line للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية address_to_line، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADDRESS_TO_LINE_FUNCS = {
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير": "address_to_line.sections.SectionHeader",
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل": "address_to_line.sections.SectionHeaderTable",
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل_برينت": "address_to_line.sections.SectionHeaderTable.print",
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل_جلب_سيكتيون_هيدير": "address_to_line.sections.SectionHeaderTable.get_section_header",
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_فروم_سطر": "address_to_line.sections.SectionHeader.from_line",
    "ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_يحتوي": "address_to_line.sections.SectionHeader.contains",
    "ادريس_تو_لاين_فورمات_ادريس_إلى_صحيح": "address_to_line.format.address_to_int",
    "ادريس_تو_لاين_فورمات_ادريس_إلى_نص": "address_to_line.format.address_to_str",
    "ادريس_تو_لاين_فونكتيونس_ادريس_إلى_وفسيت": "address_to_line.functions.address_to_offset",
    "ادريس_تو_لاين_فونكتيونس_ريسولف_ساورك_لوكاتيونس": "address_to_line.functions.resolve_source_locations",
    "ادريس_تو_لاين_فونكتيونس_ساورك_لوكاتيون": "address_to_line.functions.SourceLocation",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون": "address_to_line.maps.MemoryRegion",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون_باكيد_حسب_ملف": "address_to_line.maps.MemoryRegion.backed_by_file",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون_فروم_سطر": "address_to_line.maps.MemoryRegion.from_line",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون_وفسيت": "address_to_line.maps.MemoryRegion.offset",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون_وفسيت_ينتو_ملف": "address_to_line.maps.MemoryRegion.offset_into_file",
    "ادريس_تو_لاين_مابس_ميموري_ريجيون_يحتوي": "address_to_line.maps.MemoryRegion.contains",
    "ادريس_تو_لاين_مابس_ميموري_طبّق": "address_to_line.maps.MemoryMap",
    "ادريس_تو_لاين_مابس_ميموري_طبّق_جلب_ريجيون": "address_to_line.maps.MemoryMap.get_region",
    "ادريس_تو_لاين_مابس_ميموري_طبّق_مميز_فيليناميس": "address_to_line.maps.MemoryMap.distinct_filenames",
}

ADDRESS_TO_LINE_CONSTS = {
    "ادريس_تو_لاين_سيكتيونس_PIPE": "address_to_line.sections.PIPE",
}

IMPORT_MODULES = ['address_to_line', 'address_to_line.format', 'address_to_line.functions', 'address_to_line.maps', 'address_to_line.sections']
IMPORT_CHECK = r"(?<![\w.])(?:address_to_line)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADDRESS_TO_LINE_HELP = [
    "# address_to_line - مكتبة address_to_line للغة APL",
]

_ADDRESS_TO_LINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _address_to_line_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADDRESS_TO_LINE_CONSTS:
        return ADDRESS_TO_LINE_CONSTS[word]
    if word in ADDRESS_TO_LINE_FUNCS:
        return ADDRESS_TO_LINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADDRESS_TO_LINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADDRESS_TO_LINE_TOKEN.sub(_address_to_line_replace, text)
