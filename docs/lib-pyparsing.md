Last updated: 2026-12-05

# مكتبة pyparsing

كتابة محللات للنصوص بقواعد بسيطة.

التصنيف: نصوص. حزمة Python: [`pyparsing`](https://pypi.org/project/pyparsing/). الريبو: [apl-pyparsing](https://github.com/AmmarBasha2011/apl-pyparsing).

## التثبيت

```
عمار مكتبة تحميل pyparsing
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد pyparsing
رقم = pyparsing.Word(pyparsing.nums)
جملة = رقم + "+" + رقم
نتيجة = جملة.parse_string("12 + 30")
اطبع(int(نتيجة[0]) + int(نتيجة[2]))
```

## النتيجة

```
42
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بايبارسنج_فيرسيون_معلومات` | `pyparsing.version_info` |
| `بايبارسنج_كور_ور` | `pyparsing.core.Or` |
| `بايبارسنج_كور_اند` | `pyparsing.core.And` |
| `بايبارسنج_كور_وبت` | `pyparsing.core.Opt` |
| `بايبارسنج_كور_حرف` | `pyparsing.core.Char` |
| `بايبارسنج_كور_قاموس` | `pyparsing.core.Dict` |
| `بايبارسنج_كور_كلمة` | `pyparsing.core.Word` |
| `بايبارسنج_كور_يتش` | `pyparsing.core.Each` |
| `بايبارسنج_كور_توكين` | `pyparsing.core.Token` |
| `بايبارسنج_كور_جمّع` | `pyparsing.core.Group` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyparsing/issues) ومعاه الكود ورسالة الخطأ.
