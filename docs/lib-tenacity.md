Last updated: 2026-12-05

# مكتبة tenacity

إعادة محاولة الدالة اللي بتفشل.

التصنيف: أدوات. حزمة Python: [`tenacity`](https://pypi.org/project/tenacity/). الريبو: [apl-tenacity](https://github.com/AmmarBasha2011/apl-tenacity).

## التثبيت

```
عمار مكتبة تحميل tenacity
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد tenacity
محاولات = [0]
دالة غير_مستقرة():
    محاولات[0] += 1
    لو محاولات[0] < 3:
        ارفع خطأ("فشلت")
    ارجع "نجحت"
محاولة = tenacity.retry(stop=tenacity.stop_after_attempt(5))(غير_مستقرة)
اطبع(محاولة(), "بعد", محاولات[0], "محاولات")
```

## النتيجة

```
نجحت بعد 3 محاولات
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `تيناسيتي_إعادة_محاولة` | `tenacity.retry` |
| `تيناسيتي_فوتور` | `tenacity.Future` |
| `تيناسيتي_دو_نوم` | `tenacity.DoSleep` |
| `تيناسيتي_تري_اجين` | `tenacity.TryAgain` |
| `تيناسيتي_ريترينج` | `tenacity.Retrying` |
| `تيناسيتي_تكرار_حالة` | `tenacity.IterState` |
| `تيناسيتي_دو_محاولة` | `tenacity.DoAttempt` |
| `تيناسيتي_أساس_اكتيون` | `tenacity.BaseAction` |
| `تيناسيتي_إعادة_محاولة_خطأ` | `tenacity.RetryError` |
| `تيناسيتي_إعادة_محاولة_اكتيون` | `tenacity.RetryAction` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-tenacity/issues) ومعاه الكود ورسالة الخطأ.
