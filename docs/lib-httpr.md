Last updated: 2026-12-08

# مكتبة httpr

مكتبة httpr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `httpr`.

حزمة Python: [`httpr`](https://pypi.org/project/httpr/). الرخصة: PSF-2.0. الريبو: [apl-httpr](https://github.com/AmmarBasha2011/apl-httpr).

## التثبيت

```
عمار مكتبة تحميل httpr
```

## الاستخدام

```apl
استورد httpr
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 78، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `هتبر_HTTP_خطأ` | `httpr.HTTPError` |
| `هتبر_HTTP_ستاتوس_خطأ` | `httpr.HTTPStatusError` |
| `هتبر_أغلق_خطأ` | `httpr.CloseError` |
| `هتبر_احذف` | `httpr.delete` |
| `هتبر_اسينك_ستريمينج_ريسبونس` | `httpr.AsyncStreamingResponse` |
| `هتبر_اسينك_ستريمينج_ريسبونس_أغلق` | `httpr.AsyncStreamingResponse.close` |
| `هتبر_اسينك_ستريمينج_ريسبونس_اريد` | `httpr.AsyncStreamingResponse.aread` |
| `هتبر_اسينك_ستريمينج_ريسبونس_اقرأ` | `httpr.AsyncStreamingResponse.read` |
| `هتبر_اسينك_ستريمينج_ريسبونس_اكلوس` | `httpr.AsyncStreamingResponse.aclose` |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_أسطر` | `httpr.AsyncStreamingResponse.iter_lines` |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_بايتات` | `httpr.AsyncStreamingResponse.iter_bytes` |
| `هتبر_اسينك_ستريمينج_ريسبونس_تكرار_نص` | `httpr.AsyncStreamingResponse.iter_text` |
| `هتبر_اسينك_ستريمينج_ريسبونس_ريس_فور_ستاتوس` | `httpr.AsyncStreamingResponse.raise_for_status` |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_أسطر` | `httpr.AsyncStreamingResponse.aiter_lines` |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_بايتات` | `httpr.AsyncStreamingResponse.aiter_bytes` |
| `هتبر_اسينك_ستريمينج_ريسبونس_يتير_نص` | `httpr.AsyncStreamingResponse.aiter_text` |
| `هتبر_اسينك_كلينت` | `httpr.AsyncClient` |
| `هتبر_اسينك_كلينت_أغلق` | `httpr.AsyncClient.close` |
| `هتبر_اسينك_كلينت_احذف` | `httpr.AsyncClient.delete` |
| `هتبر_اسينك_كلينت_اكلوس` | `httpr.AsyncClient.aclose` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-httpr/issues) ومعاه الكود ورسالة الخطأ.
