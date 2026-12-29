Last updated: 2026-12-08

# مكتبة mr_proper

مكتبة mr_proper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mr_proper`.

حزمة Python: [`mr-proper`](https://pypi.org/project/mr-proper/). الرخصة: PSF-2.0. الريبو: [apl-mr_proper](https://github.com/AmmarBasha2011/apl-mr_proper).

## التثبيت

```
عمار مكتبة تحميل mr_proper
```

## الاستخدام

```apl
استورد mr_proper
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 25، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `مر_بروبير_بوبليك_ابي_هل_فونكتيون_بور` | `mr_proper.public_api.is_function_pure` |
| `مر_بروبير_بور_فاليداتورس_نوت_موتاتيس_ارجس` | `mr_proper.pure_validators.not_mutates_args` |
| `مر_بروبير_بور_فاليداتورس_نوت_وسيس_سيلف_ور_كلاس_فارس` | `mr_proper.pure_validators.not_uses_self_or_class_vars` |
| `مر_بروبير_بور_فاليداتورس_نوت_يملك_فوربيدين_ارجومينتس_أنواع` | `mr_proper.pure_validators.not_has_forbidden_arguments_types` |
| `مر_بروبير_بور_فاليداتورس_نوت_يملك_لوكال_يمبورتس` | `mr_proper.pure_validators.not_has_local_imports` |
| `مر_بروبير_بور_فاليداتورس_وسيس_فقط_ارجس_اند_لوكال_فارس` | `mr_proper.pure_validators.uses_only_args_and_local_vars` |
| `مر_بروبير_بور_فاليداتورس_يملك_ريتورنس` | `mr_proper.pure_validators.has_returns` |
| `مر_بروبير_بور_فاليداتورس_يملك_نو_بلاكليستيد_كالس` | `mr_proper.pure_validators.has_no_blacklisted_calls` |
| `مر_بروبير_مين_تشيك_ملف` | `mr_proper.main.check_file` |
| `مر_بروبير_وتيلس_است_بور_جلب_اسم_يمبورت_مسار` | `mr_proper.utils.ast_pure.get_name_import_path` |
| `مر_بروبير_وتيلس_است_بور_جلب_فونكديف_حسب` | `mr_proper.utils.ast_pure.get_funcdef_by` |
| `مر_بروبير_وتيلس_است_بور_جلب_ملف_مسار_حسب` | `mr_proper.utils.ast_pure.get_file_path_by` |
| `مر_بروبير_وتيلس_است_بور_جلب_نوت_بور_ينتيرنال_كالس` | `mr_proper.utils.ast_pure.get_not_pure_internal_calls` |
| `مر_بروبير_وتيلس_است_بور_يكستراكت_يمبورت_معلومات_فروم_يمبورت_نود` | `mr_proper.utils.ast_pure.extract_import_info_from_import_node` |
| `مر_بروبير_وتيلس_است_بور_ينتيتي_يمبورت_معلومات` | `mr_proper.utils.ast_pure.EntityImportInfo` |
| `مر_بروبير_وتيلس_است_جلب_است_تري` | `mr_proper.utils.ast.get_ast_tree` |
| `مر_بروبير_وتيلس_است_جلب_فول_يمبورت_باثيس` | `mr_proper.utils.ast.get_full_import_pathes` |
| `مر_بروبير_وتيلس_است_جلب_كل_جلوبال_يمبورت_نوديس` | `mr_proper.utils.ast.get_all_global_import_nodes` |
| `مر_بروبير_وتيلس_است_جلب_كل_فونكديفس_فروم` | `mr_proper.utils.ast.get_all_funcdefs_from` |
| `مر_بروبير_وتيلس_است_جلب_لوكال_فار_ناميس_فروم_فونكديف` | `mr_proper.utils.ast.get_local_var_names_from_funcdef` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-mr_proper/issues) ومعاه الكود ورسالة الخطأ.
