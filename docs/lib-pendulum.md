Last updated: 2026-12-05

# مكتبة pendulum

تواريخ بمناطق زمنية وحسابات أيام وشهور.

التصنيف: وقت. حزمة Python: [`pendulum`](https://pypi.org/project/pendulum/). الريبو: [apl-pendulum](https://github.com/AmmarBasha2011/apl-pendulum).

## التثبيت

```
عمار مكتبة تحميل pendulum
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد pendulum
د = بندولم_تاريخ_ووقت(2026, 12, 5, 12, 0, tz="Africa/Cairo")
اطبع(د.to_date_string())
اطبع("بعد 3 أيام:", د.add(days=3).to_date_string())
اطبع("اسم اليوم:", د.format("dddd"))
```

## النتيجة

```
2026-12-05
 بعد 3 أيام: 2026-12-08
 اسم اليوم: Saturday
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بندولم_نو` | `pendulum.now` |
| `بندولم_تاريخ` | `pendulum.date` |
| `بندولم_وقت` | `pendulum.time` |
| `بندولم_تودي` | `pendulum.today` |
| `بندولم_لوكال` | `pendulum.local` |
| `بندولم_نيف` | `pendulum.naive` |
| `بندولم_ترافيل` | `pendulum.travel` |
| `بندولم_فريز` | `pendulum.freeze` |
| `بندولم_سوندي` | `pendulum.SUNDAY` |
| `بندولم_فريدي` | `pendulum.FRIDAY` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pendulum/issues) ومعاه الكود ورسالة الخطأ.
