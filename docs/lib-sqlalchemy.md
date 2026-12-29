Last updated: 2026-12-05

# مكتبة sqlalchemy

التعامل مع قواعد البيانات من بايثون.

التصنيف: بيانات. حزمة Python: [`sqlalchemy`](https://pypi.org/project/sqlalchemy/). الريبو: [apl-sqlalchemy](https://github.com/AmmarBasha2011/apl-sqlalchemy).

## التثبيت

```
عمار مكتبة تحميل sqlalchemy
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد sqlalchemy
محرك = sqlalchemy.create_engine("sqlite:///:memory:")
مع محرك.begin() مثل اتصال:
    اتصال.execute(sqlalchemy.text("create table ط (ا integer, ب text)"))
    اتصال.execute(sqlalchemy.text("insert into ط values (1, 'أحمد'), (2, 'سارة')"))
    صفوف = اتصال.execute(sqlalchemy.text("select ب from ط order by ا")).all()
اطبع([ص[0] لكل ص في صفوف])
```

## النتيجة

```
['أحمد', 'سارة']
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ألكيمي_يفينت_كانسيل` | `sqlalchemy.event.CANCEL` |
| `ألكيمي_يكسك_SA_وارنينج` | `sqlalchemy.exc.SAWarning` |
| `ألكيمي_يكسك_بيانات_خطأ` | `sqlalchemy.exc.DataError` |
| `ألكيمي_سجل_يدينتيفيد` | `sqlalchemy.log.Identified` |
| `ألكيمي_يكسك_DBAPI_خطأ` | `sqlalchemy.exc.DBAPIError` |
| `ألكيمي_سجل_ستاكليفيل` | `sqlalchemy.log.STACKLEVEL` |
| `ألكيمي_سقل_NO_لينتينج` | `sqlalchemy.sql.NO_LINTING` |
| `ألكيمي_يفينت_NO_ريتفال` | `sqlalchemy.event.NO_RETVAL` |
| `ألكيمي_سجل_كلاس_لوجير` | `sqlalchemy.log.class_logger` |
| `ألكيمي_يكسك_كومبيل_خطأ` | `sqlalchemy.exc.CompileError` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-sqlalchemy/issues) ومعاه الكود ورسالة الخطأ.
