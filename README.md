Last updated: 2026-12-04

# مكتبة usort للغة APL

مكتبة usort للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `usort`.

## التثبيت

```
عمار مكتبة تحميل usort
```

أو من داخل مشروعك:

```apl
استورد usort
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `usort`، فلازم تكون متسطبة:

```
pip install usort
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 65، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسورت_أنواع_خيارات` | `usort.types.Options` | دالة |
| `وسورت_أنواع_رتّب_مفتاح` | `usort.types.SortKey` | دالة |
| `وسورت_أنواع_رتّب_وارنينج` | `usort.types.SortWarning` | دالة |
| `وسورت_أنواع_سورتابل_بلوك` | `usort.types.SortableBlock` | دالة |
| `وسورت_أنواع_سورتابل_بلوك_أضف_يمبورت` | `usort.types.SortableBlock.add_import` | دالة |
| `وسورت_أنواع_سورتابل_يمبورت` | `usort.types.SortableImport` | دالة |
| `وسورت_أنواع_سورتابل_يمبورت_عنصر` | `usort.types.SortableImportItem` | دالة |
| `وسورت_أنواع_سورتابل_يمبورت_كالكولات_رتّب_مفتاح` | `usort.types.SortableImport.calculate_sort_key` | دالة |
| `وسورت_أنواع_كاس_ينسينسيتيف_ورديرينج` | `usort.types.case_insensitive_ordering` | دالة |
| `وسورت_أنواع_نتيجة` | `usort.types.Result` | دالة |
| `وسورت_أنواع_يمبورت_عنصر_كومينتس` | `usort.types.ImportItemComments` | دالة |
| `وسورت_أنواع_يمبورت_كومينتس` | `usort.types.ImportComments` | دالة |
| `وسورت_إعداد_إعداد` | `usort.config.Config` | دالة |
| `وسورت_إعداد_إعداد_جد` | `usort.config.Config.find` | دالة |
| `وسورت_إعداد_إعداد_حدّث_فروم_إعداد` | `usort.config.Config.update_from_config` | دالة |
| `وسورت_إعداد_إعداد_كاتيجوري` | `usort.config.Config.category` | دالة |
| `وسورت_إعداد_إعداد_هل_سيد_يفيكت_يمبورت` | `usort.config.Config.is_side_effect_import` | دالة |
| `وسورت_إعداد_إعداد_ويث_أول_بارتي` | `usort.config.Config.with_first_party` | دالة |
| `وسورت_إعداد_كنون_فاكتوري` | `usort.config.known_factory` | دالة |
| `وسورت_ابي_وسورت` | `usort.api.usort` | دالة |
| `وسورت_ابي_وسورت_بايتات` | `usort.api.usort_bytes` | دالة |
| `وسورت_ابي_وسورت_ستدين` | `usort.api.usort_stdin` | دالة |
| `وسورت_ابي_وسورت_مسار` | `usort.api.usort_path` | دالة |
| `وسورت_ابي_وسورت_ملف` | `usort.api.usort_file` | دالة |
| `وسورت_ابي_وسورت_نص` | `usort.api.usort_string` | دالة |
| `وسورت_ترانسلات_اسم_إلى_نود` | `usort.translate.name_to_node` | دالة |
| `وسورت_ترانسلات_ريندير_نود` | `usort.translate.render_node` | دالة |
| `وسورت_ترانسلات_عنصر_فروم_نود` | `usort.translate.item_from_node` | دالة |
| `وسورت_ترانسلات_يمبورت_إلى_نود` | `usort.translate.import_to_node` | دالة |
| `وسورت_ترانسلات_يمبورت_إلى_نود_سينجل` | `usort.translate.import_to_node_single` | دالة |
| `وسورت_ترانسلات_يمبورت_إلى_نود_مولتي` | `usort.translate.import_to_node_multi` | دالة |
| `وسورت_ترانسلات_يمبورت_فروم_نود` | `usort.translate.import_from_node` | دالة |
| `وسورت_ترانسلات_يمبورت_كومينتس_فروم_نود` | `usort.translate.import_comments_from_node` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير` | `usort.sorting.ImportSorter` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_اسم_وفيرلاب` | `usort.sorting.ImportSorter.name_overlap` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_جد_اند_رتّب_بلوكس` | `usort.sorting.ImportSorter.find_and_sort_blocks` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_رتّب_مودول` | `usort.sorting.ImportSorter.sort_module` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_سورتابل_بلوكس` | `usort.sorting.ImportSorter.sortable_blocks` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_فيكسوب_وهيتيسباك` | `usort.sorting.ImportSorter.fixup_whitespace` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_قسّم_ليدينج_أسطر` | `usort.sorting.ImportSorter.partition_leading_lines` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_قسّم_يمبورتس` | `usort.sorting.ImportSorter.split_imports` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_قسّم_ينبلاك` | `usort.sorting.ImportSorter.split_inplace` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_ميرج_اند_رتّب_يمبورتس` | `usort.sorting.ImportSorter.merge_and_sort_imports` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_هل_سورتابل_يمبورت` | `usort.sorting.ImportSorter.is_sortable_import` | دالة |
| `وسورت_سورتينج_يمبورت_سورتير_يملك_سكيب_كومينت` | `usort.sorting.ImportSorter.has_skip_comment` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير` | `usort.sorting.ImportSortingTransformer` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_جلب_وريجينال_نود` | `usort.sorting.ImportSortingTransformer.get_original_node` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_عند_فيسيت` | `usort.sorting.ImportSortingTransformer.on_visit` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_فيسيت_يندينتيد_بلوك` | `usort.sorting.ImportSortingTransformer.visit_IndentedBlock` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_سيمبل_ستاتيمينت_سطر` | `usort.sorting.ImportSortingTransformer.leave_SimpleStatementLine` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_مودول` | `usort.sorting.ImportSortingTransformer.leave_Module` | دالة |
| `وسورت_سورتينج_يمبورت_سورتينج_ترانسفورمير_ليف_يندينتيد_بلوك` | `usort.sorting.ImportSortingTransformer.leave_IndentedBlock` | دالة |
| `وسورت_كلي_برينت_بينتشمارك` | `usort.cli.print_benchmark` | دالة |
| `وسورت_كلي_وسورت_كوماند` | `usort.cli.usort_command` | دالة |
| `وسورت_وتيل_بارس_يمبورت` | `usort.util.parse_import` | دالة |
| `وسورت_وتيل_برينت_تيمينجس` | `usort.util.print_timings` | دالة |
| `وسورت_وتيل_تري_بارس` | `usort.util.try_parse` | دالة |
| `وسورت_وتيل_توب_ليفيل_اسم` | `usort.util.top_level_name` | دالة |
| `وسورت_وتيل_تيميد` | `usort.util.timed` | دالة |
| `وسورت_وتيل_جلب_تيمينجس` | `usort.util.get_timings` | دالة |
| `وسورت_وتيل_ستيم_اربط` | `usort.util.stem_join` | دالة |
| `وسورت_وتيل_قسّم_ريلاتيف` | `usort.util.split_relative` | دالة |
| `وسورت_وتيل_قسّم_ينلين_كومينت` | `usort.util.split_inline_comment` | دالة |
| `وسورت_وتيل_ويث_دوتس` | `usort.util.with_dots` | دالة |
| `وسورت_وتيل_ينابل_ليبكست_ناتيف` | `usort.util.enable_libcst_native` | دالة |
| `وسورت_أنواع_CAT_FIRST_PARTY` | `usort.types.CAT_FIRST_PARTY` | ثابت |
| `وسورت_أنواع_كومينت_يندينت` | `usort.types.COMMENT_INDENT` | ثابت |
| `وسورت_إعداد_CAT_FIRST_PARTY` | `usort.config.CAT_FIRST_PARTY` | ثابت |
| `وسورت_إعداد_CAT_THIRD_PARTY` | `usort.config.CAT_THIRD_PARTY` | ثابت |
| `وسورت_إعداد_CAT_ستاندارد_ليبراري` | `usort.config.CAT_STANDARD_LIBRARY` | ثابت |
| `وسورت_إعداد_CAT_فوتور` | `usort.config.CAT_FUTURE` | ثابت |
| `وسورت_ترانسلات_كومينت_يندينت` | `usort.translate.COMMENT_INDENT` | ثابت |
| `وسورت_فيرسيون_TYPE_تشيكينج` | `usort.version.TYPE_CHECKING` | ثابت |
| `وسورت_كلي_بينتشمارك` | `usort.cli.BENCHMARK` | ثابت |
| `وسورت_وتيل_ليبكست_بارسير_TYPE` | `usort.util.LIBCST_PARSER_TYPE` | ثابت |
