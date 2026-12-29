Last updated: 2026-12-05

# مكتبة schedule

تشغيل دوال كل فترة زمنية.

التصنيف: أدوات. حزمة Python: [`schedule`](https://pypi.org/project/schedule/). الريبو: [apl-schedule](https://github.com/AmmarBasha2011/apl-schedule).

## التثبيت

```
عمار مكتبة تحميل schedule
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد schedule
نتائج = []
جدولة_يفيري(1).seconds.do(lambda: نتائج.append("اشتغلت"))
اطبع("عدد المهام:", len(جدولة_جلب_جوبس()))
جدولة_شغّل_كل()
اطبع(نتائج)
```

## النتيجة

```
عدد المهام: 1
 ['اشتغلت']
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `جدولة_جوب` | `schedule.Job` |
| `جدولة_امسح` | `schedule.clear` |
| `جدولة_يفيري` | `schedule.every` |
| `جدولة_كرر` | `schedule.repeat` |
| `جدولة_شغّل_كل` | `schedule.run_all` |
| `جدولة_التالي_شغّل` | `schedule.next_run` |
| `جدولة_جلب_جوبس` | `schedule.get_jobs` |
| `جدولة_ستشيدولير` | `schedule.Scheduler` |
| `جدولة_كانسيل_جوب` | `schedule.CancelJob` |
| `جدولة_كانسيل_جوب_2` | `schedule.cancel_job` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-schedule/issues) ومعاه الكود ورسالة الخطأ.
