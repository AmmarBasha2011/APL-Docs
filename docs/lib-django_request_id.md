Last updated: 2026-12-08

# مكتبة django_request_id

مكتبة request_id للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `request_id`.

حزمة Python: [`django-request-id`](https://pypi.org/project/django-request-id/). الرخصة: PSF-2.0. الريبو: [apl-django_request_id](https://github.com/AmmarBasha2011/apl-django_request_id).

## التثبيت

```
عمار مكتبة تحميل django_request_id
```

## الاستخدام

```apl
استورد request_id
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 7، الثوابت: 3).

| الكلمة | بتقابل |
|---|---|
| `ريكويست_يد_ابس_ريكويست_يد_إعداد` | `request_id.apps.RequestIdConfig` |
| `ريكويست_يد_تسجيل_ريكويست_يد_صفّي` | `request_id.logging.RequestIdFilter` |
| `ريكويست_يد_تسجيل_ريكويست_يد_صفّي_صفّي` | `request_id.logging.RequestIdFilter.filter` |
| `ريكويست_يد_تيمبلاتيتاجس_ريكويست_يد_جلب_ريكويست_يد` | `request_id.templatetags.request_id.get_request_id` |
| `ريكويست_يد_جلب_كورينت_ريكويست_يد` | `request_id.get_current_request_id` |
| `ريكويست_يد_جينيرات_ريكويست_يد` | `request_id.generate_request_id` |
| `ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار` | `request_id.wsgi.AddRequestIdHeaderMiddleware` |
| `ريكويست_يد_ديفاولتس_افتراضي_ريكويست_ID_هيدير_NAME` | `request_id.defaults.DEFAULT_REQUEST_ID_HEADER_NAME` |
| `ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار_هيدير_NAME` | `request_id.wsgi.AddRequestIdHeaderMiddleware.HEADER_NAME` |
| `ريكويست_يد_وسجي_افتراضي_ريكويست_ID_هيدير_NAME` | `request_id.wsgi.DEFAULT_REQUEST_ID_HEADER_NAME` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-django_request_id/issues) ومعاه الكود ورسالة الخطأ.
