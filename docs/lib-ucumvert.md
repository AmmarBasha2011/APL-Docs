Last updated: 2026-12-08

# مكتبة ucumvert

مكتبة ucumvert للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ucumvert`.

حزمة Python: [`ucumvert`](https://pypi.org/project/ucumvert/). الرخصة: PSF-2.0. الريبو: [apl-ucumvert](https://github.com/AmmarBasha2011/apl-ucumvert).

## التثبيت

```
عمار مكتبة تحميل ucumvert
```

## الاستخدام

```apl
استورد ucumvert
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 40، الثوابت: 3).

| الكلمة | بتقابل |
|---|---|
| `وكومفيرت_بارسير_بارس_وكوم` | `ucumvert.parser.parse_ucum` |
| `وكومفيرت_بارسير_جلب_وكوم_بارسير` | `ucumvert.parser.get_ucum_parser` |
| `وكومفيرت_بارسير_حدّث_لارك_وكوم_جرامار_ملف` | `ucumvert.parser.update_lark_ucum_grammar_file` |
| `وكومفيرت_بارسير_ونيتس_ترانسفورمير` | `ucumvert.parser.UnitsTransformer` |
| `وكومفيرت_بارسير_ينفاليد_وكوم_خطأ` | `ucumvert.parser.InvalidUcumError` |
| `وكومفيرت_سيتوب_تسجيل` | `ucumvert.setup_logging` |
| `وكومفيرت_كسمل_وتيل_جلب_أساس_ونيتس` | `ucumvert.xml_util.get_base_units` |
| `وكومفيرت_كسمل_وتيل_جلب_بريفيكسيس` | `ucumvert.xml_util.get_prefixes` |
| `وكومفيرت_كسمل_وتيل_جلب_متري_ونيتس` | `ucumvert.xml_util.get_metric_units` |
| `وكومفيرت_كسمل_وتيل_جلب_نون_متري_ونيتس` | `ucumvert.xml_util.get_non_metric_units` |
| `وكومفيرت_كسمل_وتيل_جلب_ونيتس` | `ucumvert.xml_util.get_units` |
| `وكومفيرت_كسمل_وتيل_جلب_ونيتس_ويث_فول_ديفينيتيون` | `ucumvert.xml_util.get_units_with_full_definition` |
| `وكومفيرت_كسمل_وتيل_وكوم_ونيت_ديفينيتيون` | `ucumvert.xml_util.UcumUnitDefinition` |
| `وكومفيرت_كلي_إنشاء_روت_بارسير` | `ucumvert.cli.create_root_parser` |
| `وكومفيرت_كلي_ديسينت_فورماتير` | `ucumvert.cli.DecentFormatter` |
| `وكومفيرت_كلي_روت_كمدس` | `ucumvert.cli.root_cmds` |
| `وكومفيرت_كلي_شغّل_كلي_اب` | `ucumvert.cli.run_cli_app` |
| `وكومفيرت_كلي_مين_كلي` | `ucumvert.cli.main_cli` |
| `وكومفيرت_كلي_ينتيراكتيف` | `ucumvert.cli.interactive` |
| `وكومفيرت_وكوم_بينت_إلى_بينت_اسم` | `ucumvert.ucum_pint.to_pint_name` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-ucumvert/issues) ومعاه الكود ورسالة الخطأ.
