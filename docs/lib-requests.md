Last updated: 2026-12-05

# مكتبة requests

إرسال طلبات HTTP وقراءة الردود. أشهر مكتبة بايثون للتعامل مع الإنترنت.

التصنيف: ويب. حزمة Python: [`requests`](https://pypi.org/project/requests/). الريبو: [apl-requests](https://github.com/AmmarBasha2011/apl-requests).

## التثبيت

```
عمار مكتبة تحميل requests
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد requests
رد = جيت("https://example.com", timeout=20)
اطبع("كود الحالة:", رد.status_code)
اطبع("نوع المحتوى:", رد.headers["content-type"].split(";")[0])
اطبع("فيه Example Domain؟", "Example Domain" في رد.text)
```

## النتيجة

```
كود الحالة: 200
 نوع المحتوى: text/html
 فيه Example Domain؟ True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `احفظ_ملف_طلبات` | `open` |
| `مصادقة_أساسية_طلبات` | `HTTPBasicAuth` |
| `مصادقة_ملخصة` | `HTTPDigestAuth` |
| `جلسة_جيت` | `session.get` |
| `جيت` | `requests.get` |
| `put` | `requests.put` |
| `جلسة_بوست` | `session.post` |
| `احصل_على` | `requests.get` |
| `ضع_في` | `requests.put` |
| `head` | `requests.head` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-requests/issues) ومعاه الكود ورسالة الخطأ.
