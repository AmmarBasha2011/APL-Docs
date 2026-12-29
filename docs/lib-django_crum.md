Last updated: 2026-12-08

# مكتبة django_crum

مكتبة crum للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `crum`.

حزمة Python: [`django-crum`](https://pypi.org/project/django-crum/). الرخصة: PSF-2.0. الريبو: [apl-django_crum](https://github.com/AmmarBasha2011/apl-django_crum).

## التثبيت

```
عمار مكتبة تحميل django_crum
```

## الاستخدام

```apl
استورد crum
```

## الكلمات اللي بتضيفها

**9 عنصراً عربياً** (الدوال: 9، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `كروم_جلب_كورينت_ريكويست` | `crum.get_current_request` |
| `كروم_جلب_كورينت_وسير` | `crum.get_current_user` |
| `كروم_ضبط_كورينت_ريكويست` | `crum.set_current_request` |
| `كروم_ضبط_كورينت_وسير` | `crum.set_current_user` |
| `كروم_كورينت_ريكويست_وسير_ميدليوار` | `crum.CurrentRequestUserMiddleware` |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_استثناء` | `crum.CurrentRequestUserMiddleware.process_exception` |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريسبونس` | `crum.CurrentRequestUserMiddleware.process_response` |
| `كروم_كورينت_ريكويست_وسير_ميدليوار_بروسيس_ريكويست` | `crum.CurrentRequestUserMiddleware.process_request` |
| `كروم_يمبيرسونات` | `crum.impersonate` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-django_crum/issues) ومعاه الكود ورسالة الخطأ.
