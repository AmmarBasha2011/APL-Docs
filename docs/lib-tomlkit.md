Last updated: 2026-12-05

# مكتبة tomlkit

تعديل TOML مع الحفاظ على التعليقات والتنسيق.

التصنيف: ملفات. حزمة Python: [`tomlkit`](https://pypi.org/project/tomlkit/). الريبو: [apl-tomlkit](https://github.com/AmmarBasha2011/apl-tomlkit).

## التثبيت

```
عمار مكتبة تحميل tomlkit
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد tomlkit
وثيقة = tomlkit.parse('name = "APL"  # تعليق\nversion = 3')
وثيقة["version"] = 4
اطبع(tomlkit.dumps(وثيقة))
```

## النتيجة

```
name = "APL"  # تعليق
version = 4
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `تومل_كيت_ابي_نل` | `tomlkit.api.nl` |
| `تومل_كيت_ابي_وس` | `tomlkit.api.ws` |
| `تومل_كيت_ابي_اوت` | `tomlkit.api.aot` |
| `تومل_كيت_ابي_مفتاح` | `tomlkit.api.key` |
| `تومل_كيت_ابي_تاريخ` | `tomlkit.api.date` |
| `تومل_كيت_ابي_حمّل` | `tomlkit.api.load` |
| `تومل_كيت_ابي_فرّغ` | `tomlkit.api.dump` |
| `تومل_كيت_ابي_وقت` | `tomlkit.api.time` |
| `تومل_كيت_ابي_اري` | `tomlkit.api.array` |
| `تومل_كيت_ابي_بارس` | `tomlkit.api.parse` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-tomlkit/issues) ومعاه الكود ورسالة الخطأ.
