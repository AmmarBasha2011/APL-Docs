Last updated: 2026-12-05

# مكتبة pydantic

نماذج بيانات بتتحقق من القيم وتحوّل الأنواع لوحدها.

التصنيف: بيانات. حزمة Python: [`pydantic`](https://pypi.org/project/pydantic/). الريبو: [apl-pydantic](https://github.com/AmmarBasha2011/apl-pydantic).

## التثبيت

```
عمار مكتبة تحميل pydantic
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد pydantic
صنف مستخدم(pydantic.BaseModel):
    الاسم: str
    العمر: int
م = مستخدم(الاسم="أحمد", العمر="30")
اطبع(م)
اطبع("العمر اتحول لرقم:", type(م.العمر).__name__)
حاول:
    مستخدم(الاسم="سارة", العمر="مش رقم")
امسك pydantic.ValidationError:
    اطبع("القيمة اترفضت")
```

## النتيجة

```
الاسم='أحمد' العمر=30
 العمر اتحول لرقم: int
 القيمة اترفضت
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بيدانتيك_فيرسيون` | `pydantic.VERSION` |
| `بيدانتيك_TYPE_تشيكينج` | `pydantic.TYPE_CHECKING` |
| `بيدانتيك_أنواع_تاج` | `pydantic.types.Tag` |
| `بيدانتيك_أنواع_جسون` | `pydantic.types.Json` |
| `بيدانتيك_كولور_RGBA` | `pydantic.color.RGBA` |
| `بيدانتيك_ف_1_فيرسيون` | `pydantic.v1.VERSION` |
| `بيدانتيك_كولور_كولور` | `pydantic.color.Color` |
| `بيدانتيك_أنواع_سيكريت` | `pydantic.types.Secret` |
| `بيدانتيك_أنواع_صارم` | `pydantic.types.Strict` |
| `بيدانتيك_أنواع_كونستر` | `pydantic.types.constr` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pydantic/issues) ومعاه الكود ورسالة الخطأ.
