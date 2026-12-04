"""مولّد تلقائياً — مكتبة usort لـ APL.

مكتبة usort للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية usort، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

USORT_FUNCS = {
    "وسورت_أنواع_خيارات": "usort.types.Options",
    "وسورت_أنواع_رتّب_مفتاح": "usort.types.SortKey",
    "وسورت_أنواع_رتّب_وارنينج": "usort.types.SortWarning",
    "وسورت_أنواع_سورتابل_بلوك": "usort.types.SortableBlock",
    "وسورت_أنواع_سورتابل_بلوك_أضف_يمبورت": "usort.types.SortableBlock.add_import",
    "وسورت_أنواع_سورتابل_يمبورت": "usort.types.SortableImport",
    "وسورت_أنواع_سورتابل_يمبورت_عنصر": "usort.types.SortableImportItem",
    "وسورت_أنواع_سورتابل_يمبورت_كالكولات_رتّب_مفتاح": "usort.types.SortableImport.calculate_sort_key",
    "وسورت_أنواع_كاس_ينسينسيتيف_ورديرينج": "usort.types.case_insensitive_ordering",
    "وسورت_أنواع_نتيجة": "usort.types.Result",
    "وسورت_أنواع_يمبورت_عنصر_كومينتس": "usort.types.ImportItemComments",
    "وسورت_أنواع_يمبورت_كومينتس": "usort.types.ImportComments",
    "وسورت_إعداد_إعداد": "usort.config.Config",
    "وسورت_إعداد_إعداد_جد": "usort.config.Config.find",
    "وسورت_إعداد_إعداد_حدّث_فروم_إعداد": "usort.config.Config.update_from_config",
    "وسورت_إعداد_إعداد_كاتيجوري": "usort.config.Config.category",
    "وسورت_إعداد_إعداد_هل_سيد_يفيكت_يمبورت": "usort.config.Config.is_side_effect_import",
    "وسورت_إعداد_إعداد_ويث_أول_بارتي": "usort.config.Config.with_first_party",
    "وسورت_إعداد_كنون_فاكتوري": "usort.config.known_factory",
    "وسورت_ابي_وسورت": "usort.api.usort",
    "وسورت_ابي_وسورت_بايتات": "usort.api.usort_bytes",
    "وسورت_ابي_وسورت_ستدين": "usort.api.usort_stdin",
    "وسورت_ابي_وسورت_مسار": "usort.api.usort_path",
    "وسورت_ابي_وسورت_ملف": "usort.api.usort_file",
    "وسورت_ابي_وسورت_نص": "usort.api.usort_string",
    "وسورت_ترانسلات_اسم_إلى_نود": "usort.translate.name_to_node",
    "وسورت_ترانسلات_ريندير_نود": "usort.translate.render_node",
    "وسورت_ترانسلات_عنصر_فروم_نود": "usort.translate.item_from_node",
    "وسورت_ترانسلات_يمبورت_إلى_نود": "usort.translate.import_to_node",
    "وسورت_ترانسلات_يمبورت_إلى_نود_سينجل": "usort.translate.import_to_node_single",
    "وسورت_ترانسلات_يمبورت_إلى_نود_مولتي": "usort.translate.import_to_node_multi",
    "وسورت_ترانسلات_يمبورت_فروم_نود": "usort.translate.import_from_node",
    "وسورت_ترانسلات_يمبورت_كومينتس_فروم_نود": "usort.translate.import_comments_from_node",
    "وسورت_سورتينج_يمبورت_سورتير": "usort.sorting.ImportSorter",
    "وسورت_سورتينج_يمبورت_سورتير_اسم_وفيرلاب": "usort.sorting.ImportSorter.name_overlap",
    "وسورت_سورتينج_يمبورت_سورتير_جد_اند_رتّب_بلوكس": "usort.sorting.ImportSorter.find_and_sort_blocks",
    "وسورت_سورتينج_يمبورت_سورتير_رتّب_مودول": "usort.sorting.ImportSorter.sort_module",
    "وسورت_سورتينج_يمبورت_سورتير_سورتابل_بلوكس": "usort.sorting.ImportSorter.sortable_blocks",
    "وسورت_سورتينج_يمبورت_سورتير_فيكسوب_وهيتيسباك": "usort.sorting.ImportSorter.fixup_whitespace",
    "وسورت_سورتينج_يمبورت_سورتير_قسّم_ليدينج_أسطر": "usort.sorting.ImportSorter.partition_leading_lines",
    "وسورت_سورتينج_يمبورت_سورتير_قسّم_يمبورتس": "usort.sorting.ImportSorter.split_imports",
    "وسورت_سورتينج_يمبورت_سورتير_قسّم_ينبلاك": "usort.sorting.ImportSorter.split_inplace",
    "وسورت_سورتينج_يمبورت_سورتير_ميرج_اند_رتّب_يمبورتس": "usort.sorting.ImportSorter.merge_and_sort_imports",
    "وسورت_سورتينج_يمبورت_سورتير_هل_سورتابل_يمبورت": "usort.sorting.ImportSorter.is_sortable_import",
    "وسورت_سورتينج_يمبورت_سورتير_يملك_سكيب_كومينت": "usort.sorting.ImportSorter.has_skip_comment",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير": "usort.sorting.ImportSortingTransformer",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_جلب_وريجينال_نود": "usort.sorting.ImportSortingTransformer.get_original_node",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_عند_فيسيت": "usort.sorting.ImportSortingTransformer.on_visit",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_فيسيت_يندينتيد_بلوك": "usort.sorting.ImportSortingTransformer.visit_IndentedBlock",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_سيمبل_ستاتيمينت_سطر": "usort.sorting.ImportSortingTransformer.leave_SimpleStatementLine",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_مودول": "usort.sorting.ImportSortingTransformer.leave_Module",
    "وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_يندينتيد_بلوك": "usort.sorting.ImportSortingTransformer.leave_IndentedBlock",
    "وسورت_كلي_برينت_بينتشمارك": "usort.cli.print_benchmark",
    "وسورت_كلي_وسورت_كوماند": "usort.cli.usort_command",
    "وسورت_وتيل_بارس_يمبورت": "usort.util.parse_import",
    "وسورت_وتيل_برينت_تيمينجس": "usort.util.print_timings",
    "وسورت_وتيل_تري_بارس": "usort.util.try_parse",
    "وسورت_وتيل_توب_ليفيل_اسم": "usort.util.top_level_name",
    "وسورت_وتيل_تيميد": "usort.util.timed",
    "وسورت_وتيل_جلب_تيمينجس": "usort.util.get_timings",
    "وسورت_وتيل_ستيم_اربط": "usort.util.stem_join",
    "وسورت_وتيل_قسّم_ريلاتيف": "usort.util.split_relative",
    "وسورت_وتيل_قسّم_ينلين_كومينت": "usort.util.split_inline_comment",
    "وسورت_وتيل_ويث_دوتس": "usort.util.with_dots",
    "وسورت_وتيل_ينابل_ليبكست_ناتيف": "usort.util.enable_libcst_native",
}

USORT_CONSTS = {
    "وسورت_أنواع_CAT_FIRST_PARTY": "usort.types.CAT_FIRST_PARTY",
    "وسورت_أنواع_كومينت_يندينت": "usort.types.COMMENT_INDENT",
    "وسورت_إعداد_CAT_FIRST_PARTY": "usort.config.CAT_FIRST_PARTY",
    "وسورت_إعداد_CAT_THIRD_PARTY": "usort.config.CAT_THIRD_PARTY",
    "وسورت_إعداد_CAT_ستاندارد_ليبراري": "usort.config.CAT_STANDARD_LIBRARY",
    "وسورت_إعداد_CAT_فوتور": "usort.config.CAT_FUTURE",
    "وسورت_ترانسلات_كومينت_يندينت": "usort.translate.COMMENT_INDENT",
    "وسورت_فيرسيون_TYPE_تشيكينج": "usort.version.TYPE_CHECKING",
    "وسورت_كلي_بينتشمارك": "usort.cli.BENCHMARK",
    "وسورت_وتيل_ليبكست_بارسير_TYPE": "usort.util.LIBCST_PARSER_TYPE",
}

IMPORT_MODULES = ['usort', 'usort.api', 'usort.cli', 'usort.config', 'usort.sorting', 'usort.translate', 'usort.types', 'usort.util', 'usort.version']
IMPORT_CHECK = r"(?<![\w.])(?:usort)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

USORT_HELP = [
    "# usort - مكتبة usort للغة APL",
]

_USORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _usort_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in USORT_CONSTS:
        return USORT_CONSTS[word]
    if word in USORT_FUNCS:
        return USORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def USORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _USORT_TOKEN.sub(_usort_replace, text)
