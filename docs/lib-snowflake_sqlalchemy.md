Last updated: 2026-12-08

# مكتبة snowflake_sqlalchemy

مكتبة snowflake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `snowflake`.

حزمة Python: [`snowflake-sqlalchemy`](https://pypi.org/project/snowflake-sqlalchemy/). الرخصة: PSF-2.0. الريبو: [apl-snowflake_sqlalchemy](https://github.com/AmmarBasha2011/apl-snowflake_sqlalchemy).

## التثبيت

```
عمار مكتبة تحميل snowflake_sqlalchemy
```

## الاستخدام

```apl
استورد snowflake
```

## الكلمات اللي بتضيفها

**433 عنصراً عربياً** (الدوال: 360، الثوابت: 73).

| الكلمة | بتقابل |
|---|---|
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_بوست_إنشاء_تابل` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.post_create_table` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.get_column_specification` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_جلب_يدينتيتي_خيارات` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.get_identity_options` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_دينورماليز_كولومن_اسم` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.denormalize_column_name` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_أسقط_تابل_كومينت` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_drop_table_comment` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_أسقط_كولومن_كومينت` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_drop_column_comment` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_إنشاء_ستاج` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_create_stage` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_إنشاء_ملف_فورمات` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_create_file_format` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_بريماري_مفتاح_كونسترينت` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_primary_key_constraint` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_فريد_كونسترينت` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_unique_constraint` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_فوريجن_مفتاح_كونسترينت` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_foreign_key_constraint` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_فيسيت_يدينتيتي_كولومن` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.visit_identity_column` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_DDL_كومبيلير_هاندل_كلوستير_حسب` | `snowflake.sqlalchemy.base.SnowflakeDDLCompiler.handle_cluster_by` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_ORM_سيليكت_كومبيل_حالة` | `snowflake.sqlalchemy.base.SnowflakeORMSelectCompileState` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_سيليكت_حالة` | `snowflake.sqlalchemy.base.SnowflakeSelectState` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_كومبيلير` | `snowflake.sqlalchemy.base.SnowflakeCompiler` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_كومبيلير_احذف_يكسترا_فروم_كلاوس` | `snowflake.sqlalchemy.base.SnowflakeCompiler.delete_extra_from_clause` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_كومبيلير_حد_كلاوس` | `snowflake.sqlalchemy.base.SnowflakeCompiler.limit_clause` |
| `سنوفلاك_سقلالتشيمي_أساس_سنوفلاك_كومبيلير_حدّث_فروم_كلاوس` | `snowflake.sqlalchemy.base.SnowflakeCompiler.update_from_clause` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-snowflake_sqlalchemy/issues) ومعاه الكود ورسالة الخطأ.
