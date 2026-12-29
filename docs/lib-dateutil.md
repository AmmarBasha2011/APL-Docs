Last updated: 2026-12-05

# مكتبة dateutil

قراءة التواريخ من نصوص وإضافة شهور وسنين.

التصنيف: وقت. حزمة Python: [`python-dateutil`](https://pypi.org/project/python-dateutil/). الريبو: [apl-dateutil](https://github.com/AmmarBasha2011/apl-dateutil).

## التثبيت

```
عمار مكتبة تحميل dateutil
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من dateutil استورد parser, relativedelta
د = parser.parse("2026-12-05 20:00")
اطبع("بعد شهر:", (د + relativedelta.relativedelta(months=1)).date())
```

## النتيجة

```
بعد شهر: 2027-01-05
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ديتاتيل_رول_رول` | `dateutil.rrule.rrule` |
| `ديتاتيل_وتيلس_تودي` | `dateutil.utils.today` |
| `ديتاتيل_رول_DAILY` | `dateutil.rrule.DAILY` |
| `ديتاتيل_بارس` | `dateutil.parser.parse` |
| `ديتاتيل_رول_هاورلي` | `dateutil.rrule.HOURLY` |
| `ديتاتيل_رول_ويكلي` | `dateutil.rrule.WEEKLY` |
| `ديتاتيل_رول_يرلي` | `dateutil.rrule.YEARLY` |
| `ديتاتيل_رول_ويكدي` | `dateutil.rrule.weekday` |
| `ديتاتيل_يستير_يستير` | `dateutil.easter.easter` |
| `ديتاتيل_رول_مونثلي` | `dateutil.rrule.MONTHLY` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-dateutil/issues) ومعاه الكود ورسالة الخطأ.
