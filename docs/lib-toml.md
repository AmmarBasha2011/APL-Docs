Last updated: 2026-12-05

# مكتبة toml

قراءة وكتابة ملفات TOML.

التصنيف: ملفات. حزمة Python: [`toml`](https://pypi.org/project/toml/). الريبو: [apl-toml](https://github.com/AmmarBasha2011/apl-toml).

## التثبيت

```
عمار مكتبة تحميل toml
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد toml
بيانات = toml.loads('اسم = "APL"\nإصدار = 3')
اطبع(بيانات["اسم"], بيانات["إصدار"])
اطبع(toml.dumps({"أ": 1}).strip())
```

## النتيجة

```
APL 3
 "أ" = 1
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `تومل_تز_تومل_تز` | `toml.tz.TomlTz` |
| `تومل_ديكودير_حمّل` | `toml.decoder.load` |
| `تومل_ينكودير_فرّغ` | `toml.encoder.dump` |
| `تومل_ديكودير_لودس` | `toml.decoder.loads` |
| `تومل_ينكودير_دومبس` | `toml.encoder.dumps` |
| `تومل_ديكودير_تومل_ديكودير` | `toml.decoder.TomlDecoder` |
| `تومل_ينكودير_تومل_ينكودير` | `toml.encoder.TomlEncoder` |
| `تومل_ديكودير_كومينت_قيمة` | `toml.decoder.CommentValue` |
| `تومل_ديكودير_تومل_ديكود_خطأ` | `toml.decoder.TomlDecodeError` |
| `تومل_ديكودير_ينلين_تابل_قاموس` | `toml.decoder.InlineTableDict` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-toml/issues) ومعاه الكود ورسالة الخطأ.
