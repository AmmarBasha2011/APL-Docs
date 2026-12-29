Last updated: 2026-12-05

# مكتبة docopt

تعريف واجهة سطر الأوامر بنص الاستخدام نفسه.

التصنيف: سطر الأوامر. حزمة Python: [`docopt`](https://pypi.org/project/docopt/). الريبو: [apl-docopt](https://github.com/AmmarBasha2011/apl-docopt).

## التثبيت

```
عمار مكتبة تحميل docopt
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد docopt
استخدام = """الاستخدام: برنامج.py [--سرعة=<ن>] <ملف>"""
نتيجة = دوك_اوبت_دوكوبت("Usage: prog.py [--speed=<n>] <file>", argv=["--speed=5", "a.txt"])
اطبع(نتيجة["--speed"], نتيجة["<file>"])
```

## النتيجة

```
5 a.txt
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `دوك_اوبت_قاموس` | `docopt.Dict` |
| `دوك_اوبت_خيار` | `docopt.Option` |
| `دوك_اوبت_دوكوبت` | `docopt.docopt` |
| `دوك_اوبت_يثير` | `docopt.Either` |
| `دوك_اوبت_يكستراس` | `docopt.extras` |
| `دوك_اوبت_باتيرن` | `docopt.Pattern` |
| `دوك_اوبت_كوماند` | `docopt.Command` |
| `دوك_اوبت_ارجومينت` | `docopt.Argument` |
| `دوك_اوبت_ريكويريد` | `docopt.Required` |
| `دوك_اوبت_وبتيونال` | `docopt.Optional` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-docopt/issues) ومعاه الكود ورسالة الخطأ.
