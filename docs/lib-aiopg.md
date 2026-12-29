Last updated: 2026-12-08

# مكتبة aiopg

مكتبة aiopg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiopg`.

حزمة Python: [`aiopg`](https://pypi.org/project/aiopg/). الرخصة: PSF-2.0. الريبو: [apl-aiopg](https://github.com/AmmarBasha2011/apl-aiopg).

## التثبيت

```
عمار مكتبة تحميل aiopg
```

## الاستخدام

```apl
استورد aiopg
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 80، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `يوبج_بول_إنشاء_بول` | `aiopg.pool.create_pool` |
| `يوبج_بول_بول` | `aiopg.pool.Pool` |
| `يوبج_بول_بول_أغلق` | `aiopg.pool.Pool.close` |
| `يوبج_بول_بول_اكوير` | `aiopg.pool.Pool.acquire` |
| `يوبج_بول_بول_امسح` | `aiopg.pool.Pool.clear` |
| `يوبج_بول_بول_انتظار_كلوسيد` | `aiopg.pool.Pool.wait_closed` |
| `يوبج_بول_بول_تيرمينات` | `aiopg.pool.Pool.terminate` |
| `يوبج_بول_بول_ريليس` | `aiopg.pool.Pool.release` |
| `يوبج_بول_بول_فروم_بول_فيل` | `aiopg.pool.Pool.from_pool_fill` |
| `يوبج_بول_بول_كورسور` | `aiopg.pool.Pool.cursor` |
| `يوبج_فيرسيون_معلومات` | `aiopg.VersionInfo` |
| `يوبج_كونيكتيون_افتراضي_كومبيلير` | `aiopg.connection.DefaultCompiler` |
| `يوبج_كونيكتيون_اقرأ_كوميتيد_كومبيلير` | `aiopg.connection.ReadCommittedCompiler` |
| `يوبج_كونيكتيون_ترانساكتيون` | `aiopg.connection.Transaction` |
| `يوبج_كونيكتيون_ترانساكتيون_بداية` | `aiopg.connection.Transaction.begin` |
| `يوبج_كونيكتيون_ترانساكتيون_بوينت` | `aiopg.connection.Transaction.point` |
| `يوبج_كونيكتيون_ترانساكتيون_رولباك` | `aiopg.connection.Transaction.rollback` |
| `يوبج_كونيكتيون_ترانساكتيون_رولباك_سافيبوينت` | `aiopg.connection.Transaction.rollback_savepoint` |
| `يوبج_كونيكتيون_ترانساكتيون_ريليس_سافيبوينت` | `aiopg.connection.Transaction.release_savepoint` |
| `يوبج_كونيكتيون_ترانساكتيون_سافيبوينت` | `aiopg.connection.Transaction.savepoint` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-aiopg/issues) ومعاه الكود ورسالة الخطأ.
