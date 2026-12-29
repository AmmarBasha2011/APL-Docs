Last updated: 2026-12-05

# مكتبة yaml

قراءة وكتابة ملفات YAML.

التصنيف: ملفات. حزمة Python: [`pyyaml`](https://pypi.org/project/pyyaml/). الريبو: [apl-yaml](https://github.com/AmmarBasha2011/apl-yaml).

## التثبيت

```
عمار مكتبة تحميل yaml
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد yaml
نص = يامل_ساف_فرّغ({"الاسم": "أحمد", "مهارات": ["APL", "Python"]}, allow_unicode=True)
اطبع(نص)
اطبع(يامل_ساف_حمّل(نص)["مهارات"][0])
```

## النتيجة

```
الاسم: أحمد
مهارات:
- APL
- Python

APL
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `يامل_حمّل` | `yaml.load` |
| `يامل_سكان` | `yaml.scan` |
| `يامل_فرّغ` | `yaml.dump` |
| `يامل_يميت` | `yaml.emit` |
| `يامل_بارس` | `yaml.parse` |
| `يامل_كومبوس` | `yaml.compose` |
| `يامل_حمّل_كل` | `yaml.load_all` |
| `يامل_فرّغ_كل` | `yaml.dump_all` |
| `يامل_وارنينجس` | `yaml.warnings` |
| `يامل_ساف_حمّل` | `yaml.safe_load` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-yaml/issues) ومعاه الكود ورسالة الخطأ.
