Last updated: 2026-12-05

# مكتبة jsonschema

التأكد إن JSON مطابق لمخطط.

التصنيف: بيانات. حزمة Python: [`jsonschema`](https://pypi.org/project/jsonschema/). الريبو: [apl-jsonschema](https://github.com/AmmarBasha2011/apl-jsonschema).

## التثبيت

```
عمار مكتبة تحميل jsonschema
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد jsonschema
مخطط = {"type": "object", "required": ["الاسم"], "properties": {"الاسم": {"type": "string"}}}
jsonschema.validate({"الاسم": "أحمد"}, مخطط)
اطبع("البيانات صحيحة")
حاول:
    jsonschema.validate({"الاسم": 5}, مخطط)
امسك jsonschema.ValidationError:
    اطبع("البيانات غلط")
```

## النتيجة

```
البيانات صحيحة
 البيانات غلط
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `جيسونسكيما_كلي_شغّل` | `jsonschema.cli.run` |
| `جيسونسكيما_كلي_مين` | `jsonschema.cli.main` |
| `جيسونسكيما_كلي_بارس_ارجس` | `jsonschema.cli.parse_args` |
| `جيسونسكيما_فاليداتورس_إنشاء` | `jsonschema.validators.create` |
| `جيسونسكيما_فاليداتورس_مدّد` | `jsonschema.validators.extend` |
| `جيسونسكيما_بروتوكولس_فاليداتور` | `jsonschema.protocols.Validator` |
| `جيسونسكيما_فاليداتورس_فاليدات` | `jsonschema.validators.validate` |
| `جيسونسكيما_فاليداتورس_فاليداتيس` | `jsonschema.validators.validates` |
| `جيسونسكيما_يكسيبتيونس_خطأ_تري` | `jsonschema.exceptions.ErrorTree` |
| `جيسونسكيما_يكسيبتيونس_بيست_طابق` | `jsonschema.exceptions.best_match` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-jsonschema/issues) ومعاه الكود ورسالة الخطأ.
