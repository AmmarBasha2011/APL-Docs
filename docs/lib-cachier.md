Last updated: 2026-12-08

# مكتبة cachier

مكتبة cachier للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cachier`.

حزمة Python: [`cachier`](https://pypi.org/project/cachier/). الرخصة: PSF-2.0. الريبو: [apl-cachier](https://github.com/AmmarBasha2011/apl-cachier).

## التثبيت

```
عمار مكتبة تحميل cachier
```

## الاستخدام

```apl
استورد cachier
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 17، الثوابت: 9).

| الكلمة | بتقابل |
|---|---|
| `كاتشير_إعداد_بارامس` | `cachier.config.Params` |
| `كاتشير_إعداد_بارامس_هاش_فونك` | `cachier.config.Params.hash_func` |
| `كاتشير_إعداد_جلب_افتراضي_بارامس` | `cachier.config.get_default_params` |
| `كاتشير_إعداد_جلب_جلوبال_بارامس` | `cachier.config.get_global_params` |
| `كاتشير_إعداد_ديسابل_كاتشينج` | `cachier.config.disable_caching` |
| `كاتشير_إعداد_ذاكرة_مؤقتة_ينتري` | `cachier.config.CacheEntry` |
| `كاتشير_إعداد_ضبط_افتراضي_بارامس` | `cachier.config.set_default_params` |
| `كاتشير_إعداد_ضبط_جلوبال_بارامس` | `cachier.config.set_global_params` |
| `كاتشير_إعداد_كسول_ذاكرة_مؤقتة_دير` | `cachier.config.LazyCacheDir` |
| `كاتشير_إعداد_ينابل_كاتشينج` | `cachier.config.enable_caching` |
| `كاتشير_كور_كاتشير` | `cachier.core.cachier` |
| `كاتشير_كوريس_أساس_ريكالكولاتيون_نيديد` | `cachier.cores.base.RecalculationNeeded` |
| `كاتشير_كوريس_ريديس_ميسينج_ريديس_كلينت` | `cachier.cores.redis.MissingRedisClient` |
| `كاتشير_كوريس_س_3_ميسينج_S_3_بوكيت` | `cachier.cores.s3.MissingS3Bucket` |
| `كاتشير_كوريس_سقل_ذاكرة_مؤقتة_تابل` | `cachier.cores.sql.CacheTable` |
| `كاتشير_كوريس_مونجو_ميسينج_مونجيتير` | `cachier.cores.mongo.MissingMongetter` |
| `كاتشير_وتيل_بارس_بايتات` | `cachier.util.parse_bytes` |
| `كاتشير_كور_MAX_وركيرس_ENVAR_NAME` | `cachier.core.MAX_WORKERS_ENVAR_NAME` |
| `كاتشير_كور_افتراضي_MAX_وركيرس` | `cachier.core.DEFAULT_MAX_WORKERS` |
| `كاتشير_كوريس_ريديس_REDIS_SLEEP_دوراتيون_IN_SEC` | `cachier.cores.redis.REDIS_SLEEP_DURATION_IN_SEC` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-cachier/issues) ومعاه الكود ورسالة الخطأ.
