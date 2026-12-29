Last updated: 2026-12-05

# مكتبة chardet

تخمين ترميز نص أو ملف.

التصنيف: نصوص. حزمة Python: [`chardet`](https://pypi.org/project/chardet/). الريبو: [apl-chardet](https://github.com/AmmarBasha2011/apl-chardet).

## التثبيت

```
عمار مكتبة تحميل chardet
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد chardet
نتيجة = شاردت_ديتيكت("مرحباً بالعالم".encode("utf-8"))
اطبع("الترميز:", نتيجة["encoding"])
```

## النتيجة

```
الترميز: utf-8
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `شاردت_ديتيكت` | `chardet.detect` |
| `شاردت_ديتيكت_كل` | `chardet.detect_all` |
| `شاردت_افتراضي_MAX_BYTES` | `chardet.DEFAULT_MAX_BYTES` |
| `شاردت_مينيموم_ثريشولد` | `chardet.MINIMUM_THRESHOLD` |
| `شاردت_كلي_مين` | `chardet.cli.main` |
| `شاردت_ينومس_ينكودينج_يرا` | `chardet.enums.EncodingEra` |
| `شاردت_موديلس_حمّل_موديلس` | `chardet.models.load_models` |
| `شاردت_بيبيلين_HIGH_BYTES` | `chardet.pipeline.HIGH_BYTES` |
| `شاردت_موديلس_ART_لانجواج` | `chardet.models.ART_LANGUAGE` |
| `شاردت_موديلس_بيجرام_بروفيل` | `chardet.models.BigramProfile` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-chardet/issues) ومعاه الكود ورسالة الخطأ.
