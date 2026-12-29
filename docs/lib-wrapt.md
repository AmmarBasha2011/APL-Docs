Last updated: 2026-12-05

# مكتبة wrapt

كتابة مزخرفات (decorators) بشكل سليم.

التصنيف: أدوات. حزمة Python: [`wrapt`](https://pypi.org/project/wrapt/). الريبو: [apl-wrapt](https://github.com/AmmarBasha2011/apl-wrapt).

## التثبيت

```
عمار مكتبة تحميل wrapt
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد wrapt
@wrapt.decorator
دالة مضاعف(مغلّف, نسخة, معطيات, مفاتيح):
    ارجع مغلّف(*معطيات, **مفاتيح) * 2
@مضاعف
دالة ثلاثة():
    ارجع 3
اطبع(ثلاثة())
```

## النتيجة

```
6
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `رابت_باتشيس_ابلي_باتش` | `wrapt.patches.apply_patch` |
| `رابت_باتشيس_وراب_وبجيكت` | `wrapt.patches.wrap_object` |
| `رابت_باتشيس_ريسولف_مسار` | `wrapt.patches.resolve_path` |
| `رابت_ديكوراتورس_مزخرف` | `wrapt.decorators.decorator` |
| `رابت_ورابيرس_وبجيكت_بروكسي` | `wrapt.wrappers.ObjectProxy` |
| `رابت_يمبورتير_وهين_يمبورتيد` | `wrapt.importer.when_imported` |
| `رابت_ارجومينتس_فورماتارجسبيك` | `wrapt.arguments.formatargspec` |
| `رابت_باتشيس_اتريبوت_غلاف` | `wrapt.patches.AttributeWrapper` |
| `رابت_باتشيس_فونكتيون_غلاف` | `wrapt.patches.function_wrapper` |
| `رابت_ورابيرس_فونكتيون_غلاف` | `wrapt.wrappers.FunctionWrapper` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-wrapt/issues) ومعاه الكود ورسالة الخطأ.
