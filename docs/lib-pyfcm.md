Last updated: 2026-12-08

# مكتبة pyfcm

مكتبة pyfcm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyfcm`.

حزمة Python: [`pyfcm`](https://pypi.org/project/pyfcm/). الرخصة: PSF-2.0. الريبو: [apl-pyfcm](https://github.com/AmmarBasha2011/apl-pyfcm).

## التثبيت

```
عمار مكتبة تحميل pyfcm
```

## الاستخدام

```apl
استورد pyfcm
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `بيفكم_اسينك_فكم_سيند_ريكويست` | `pyfcm.async_fcm.send_request` |
| `بيفكم_اسينك_فكم_فيتش_تاسكس` | `pyfcm.async_fcm.fetch_tasks` |
| `بيفكم_باسيبي_أساس_API` | `pyfcm.baseapi.BaseAPI` |
| `بيفكم_باسيبي_أساس_API_بارس_بيلود` | `pyfcm.baseapi.BaseAPI.parse_payload` |
| `بيفكم_باسيبي_أساس_API_بارس_ريسبونس` | `pyfcm.baseapi.BaseAPI.parse_response` |
| `بيفكم_باسيبي_أساس_API_جسون_دومبس` | `pyfcm.baseapi.BaseAPI.json_dumps` |
| `بيفكم_باسيبي_أساس_API_ريكويست_هيديرس` | `pyfcm.baseapi.BaseAPI.request_headers` |
| `بيفكم_باسيبي_أساس_API_سيند_اسينك_ريكويست` | `pyfcm.baseapi.BaseAPI.send_async_request` |
| `بيفكم_باسيبي_أساس_API_سيند_ريكويست` | `pyfcm.baseapi.BaseAPI.send_request` |
| `بيفكم_فكم_FCM_نوتيفيكاتيون` | `pyfcm.fcm.FCMNotification` |
| `بيفكم_فكم_FCM_نوتيفيكاتيون_اسينك_نوتيفي_مولتيبل_ديفيسيس` | `pyfcm.fcm.FCMNotification.async_notify_multiple_devices` |
| `بيفكم_فكم_FCM_نوتيفيكاتيون_نوتيفي` | `pyfcm.fcm.FCMNotification.notify` |
| `بيفكم_يرورس_FCM_خطأ` | `pyfcm.errors.FCMError` |
| `بيفكم_يرورس_FCM_سيرفير_خطأ` | `pyfcm.errors.FCMServerError` |
| `بيفكم_يرورس_FCM_سيندير_يد_ميسماتش_خطأ` | `pyfcm.errors.FCMSenderIdMismatchError` |
| `بيفكم_يرورس_FCM_نوت_ريجيستيريد_خطأ` | `pyfcm.errors.FCMNotRegisteredError` |
| `بيفكم_يرورس_إعادة_محاولة_بعد_استثناء` | `pyfcm.errors.RetryAfterException` |
| `بيفكم_يرورس_اوثينتيكاتيون_خطأ` | `pyfcm.errors.AuthenticationError` |
| `بيفكم_يرورس_ينتيرنال_باكاج_خطأ` | `pyfcm.errors.InternalPackageError` |
| `بيفكم_يرورس_ينفاليد_بيانات_خطأ` | `pyfcm.errors.InvalidDataError` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyfcm/issues) ومعاه الكود ورسالة الخطأ.
