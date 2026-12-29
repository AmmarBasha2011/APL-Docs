Last updated: 2026-12-05

# مكتبة simplejson

JSON مع خيارات إضافية للترميز والترتيب.

التصنيف: ملفات. حزمة Python: [`simplejson`](https://pypi.org/project/simplejson/). الريبو: [apl-simplejson](https://github.com/AmmarBasha2011/apl-simplejson).

## التثبيت

```
عمار مكتبة تحميل simplejson
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد simplejson
نص = سيمبل_جيسون_دومبس({"الاسم": "أحمد", "العمر": 30}, ensure_ascii=False, sort_keys=True)
اطبع(نص)
اطبع(سيمبل_جيسون_لودس(نص)["الاسم"])
```

## النتيجة

```
{"الاسم": "أحمد", "العمر": 30}
 أحمد
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `سيمبل_جيسون_حمّل` | `simplejson.load` |
| `سيمبل_جيسون_فرّغ` | `simplejson.dump` |
| `سيمبل_جيسون_دومبس` | `simplejson.dumps` |
| `سيمبل_جيسون_لودس` | `simplejson.loads` |
| `سيمبل_جيسون_سيمبل_أول` | `simplejson.simple_first` |
| `سيمبل_جيسون_كومبات_ب` | `simplejson.compat.b` |
| `سيمبل_جيسون_تول_مين` | `simplejson.tool.main` |
| `سيمبل_جيسون_كومبات_PY3` | `simplejson.compat.PY3` |
| `سيمبل_جيسون_ديكودير_PY3` | `simplejson.decoder.PY3` |
| `سيمبل_جيسون_ينكودير_PY3` | `simplejson.encoder.PY3` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-simplejson/issues) ومعاه الكود ورسالة الخطأ.
