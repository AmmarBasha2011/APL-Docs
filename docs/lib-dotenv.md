Last updated: 2026-12-05

# مكتبة dotenv

قراءة الإعدادات من ملف .env.

التصنيف: نظام. حزمة Python: [`python-dotenv`](https://pypi.org/project/python-dotenv/). الريبو: [apl-dotenv](https://github.com/AmmarBasha2011/apl-dotenv).

## التثبيت

```
عمار مكتبة تحميل dotenv
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد dotenv, io
قيم = dotenv.dotenv_values(stream=io.StringIO("الاسم=APL\nالمنفذ=8080"))
اطبع(dict(قيم))
```

## النتيجة

```
{'الاسم': 'APL', 'المنفذ': '8080'}
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `دوت_اينف_جلب_كلي_نص` | `dotenv.get_cli_string` |
| `دوت_اينف_حمّل_يبيثون_يكستينسيون` | `dotenv.load_ipython_extension` |
| `دوت_اينف_مين_دوت_ينف` | `dotenv.main.DotEnv` |
| `دوت_اينف_بارسير_خطأ` | `dotenv.parser.Error` |
| `دوت_اينف_مين_جلب_مفتاح` | `dotenv.main.get_key` |
| `دوت_اينف_مين_ريوريت` | `dotenv.main.rewrite` |
| `دوت_اينف_مين_ضبط_مفتاح` | `dotenv.main.set_key` |
| `دوت_اينف_بارسير_ريدير` | `dotenv.parser.Reader` |
| `دوت_اينف_بارسير_بيندينج` | `dotenv.parser.Binding` |
| `دوت_اينف_فاريابليس_اتوم` | `dotenv.variables.Atom` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-dotenv/issues) ومعاه الكود ورسالة الخطأ.
