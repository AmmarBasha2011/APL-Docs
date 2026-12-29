Last updated: 2026-12-08

# مكتبة eralchemy

مكتبة eralchemy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eralchemy`.

حزمة Python: [`eralchemy`](https://pypi.org/project/eralchemy/). الرخصة: PSF-2.0. الريبو: [apl-eralchemy](https://github.com/AmmarBasha2011/apl-eralchemy).

## التثبيت

```
عمار مكتبة تحميل eralchemy
```

## الاستخدام

```apl
استورد eralchemy
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 75، الثوابت: 9).

| الكلمة | بتقابل |
|---|---|
| `يرالتشيمي_بارسير_احذف_كومينتس_فروم_سطر` | `eralchemy.parser.remove_comments_from_line` |
| `يرالتشيمي_بارسير_بارس_سطر` | `eralchemy.parser.parse_line` |
| `يرالتشيمي_بارسير_بارسينج_استثناء` | `eralchemy.parser.ParsingException` |
| `يرالتشيمي_بارسير_حدّث_موديلس` | `eralchemy.parser.update_models` |
| `يرالتشيمي_بارسير_دوبليكات_تابل_استثناء` | `eralchemy.parser.DuplicateTableException` |
| `يرالتشيمي_بارسير_دوبليكات_كولومن_استثناء` | `eralchemy.parser.DuplicateColumnException` |
| `يرالتشيمي_بارسير_ريلاتيون_نو_كول_استثناء` | `eralchemy.parser.RelationNoColException` |
| `يرالتشيمي_بارسير_سطر_مكرر_إلى_ينتيرميدياري` | `eralchemy.parser.line_iterator_to_intermediary` |
| `يرالتشيمي_بارسير_صفّي_أسطر_فروم_كومينتس` | `eralchemy.parser.filter_lines_from_comments` |
| `يرالتشيمي_بارسير_ماركدون_ملف_إلى_ينتيرميدياري` | `eralchemy.parser.markdown_file_to_intermediary` |
| `يرالتشيمي_بارسير_نو_كورينت_تابل_استثناء` | `eralchemy.parser.NoCurrentTableException` |
| `يرالتشيمي_سقلا_اسم_فور_سكالار_ريلاتيونشيب` | `eralchemy.sqla.name_for_scalar_relationship` |
| `يرالتشيمي_سقلا_تابل_إلى_ينتيرميدياري` | `eralchemy.sqla.table_to_intermediary` |
| `يرالتشيمي_سقلا_تشيك_كل_كومباوند_سام_بارينت` | `eralchemy.sqla.check_all_compound_same_parent` |
| `يرالتشيمي_سقلا_داتاباس_إلى_ينتيرميدياري` | `eralchemy.sqla.database_to_intermediary` |
| `يرالتشيمي_سقلا_ديكلاراتيف_إلى_ينتيرميدياري` | `eralchemy.sqla.declarative_to_intermediary` |
| `يرالتشيمي_سقلا_ريلاتيون_إلى_ينتيرميدياري` | `eralchemy.sqla.relation_to_intermediary` |
| `يرالتشيمي_سقلا_فورمات_اسم` | `eralchemy.sqla.format_name` |
| `يرالتشيمي_سقلا_فورمات_نوع` | `eralchemy.sqla.format_type` |
| `يرالتشيمي_سقلا_كولومن_إلى_ينتيرميدياري` | `eralchemy.sqla.column_to_intermediary` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-eralchemy/issues) ومعاه الكود ورسالة الخطأ.
