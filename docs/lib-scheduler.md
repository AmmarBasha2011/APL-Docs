Last updated: 2026-12-08

# مكتبة scheduler

مكتبة scheduler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scheduler`.

حزمة Python: [`scheduler`](https://pypi.org/project/scheduler/). الرخصة: PSF-2.0. الريبو: [apl-scheduler](https://github.com/AmmarBasha2011/apl-scheduler).

## التثبيت

```
عمار مكتبة تحميل scheduler
```

## الاستخدام

```apl
استورد scheduler
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 71، الثوابت: 30).

| الكلمة | بتقابل |
|---|---|
| `ستشيدولير_أساس_جوب_أساس_جوب` | `scheduler.base.job.BaseJob` |
| `ستشيدولير_أساس_جوب_أساس_جوب_فرق_زمني` | `scheduler.base.job.BaseJob.timedelta` |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير` | `scheduler.base.job_timer.JobTimer` |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_فرق_زمني` | `scheduler.base.job_timer.JobTimer.timedelta` |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_كالك_التالي_يكسيك` | `scheduler.base.job_timer.JobTimer.calc_next_exec` |
| `ستشيدولير_أساس_جوب_وتيل_بريتيفي_فرق_زمني` | `scheduler.base.job_util.prettify_timedelta` |
| `ستشيدولير_أساس_جوب_وتيل_تشيك_تيمينج_تزينفو` | `scheduler.base.job_util.check_timing_tzinfo` |
| `ستشيدولير_أساس_جوب_وتيل_تشيك_دوبليكات_يفيكتيف_تيمينجس` | `scheduler.base.job_util.check_duplicate_effective_timings` |
| `ستشيدولير_أساس_جوب_وتيل_جلب_بيندينج_تيمير` | `scheduler.base.job_util.get_pending_timer` |
| `ستشيدولير_أساس_جوب_وتيل_سان_تيمينج_أنواع` | `scheduler.base.job_util.sane_timing_types` |
| `ستشيدولير_أساس_جوب_وتيل_ستاندارديز_تيمينج_فورمات` | `scheduler.base.job_util.standardize_timing_format` |
| `ستشيدولير_أساس_جوب_وتيل_ضبط_بدء_تشيك_إيقاف_تزينفو` | `scheduler.base.job_util.set_start_check_stop_tzinfo` |
| `ستشيدولير_أساس_ديفينيتيون_جوب_نوع` | `scheduler.base.definition.JobType` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير` | `scheduler.base.scheduler.BaseScheduler` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوب` | `scheduler.base.scheduler.BaseScheduler.delete_job` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوبس` | `scheduler.base.scheduler.BaseScheduler.delete_jobs` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_جلب_جوبس` | `scheduler.base.scheduler.BaseScheduler.get_jobs` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ديلي` | `scheduler.base.scheduler.BaseScheduler.daily` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_سيكليك` | `scheduler.base.scheduler.BaseScheduler.cyclic` |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_مينوتيلي` | `scheduler.base.scheduler.BaseScheduler.minutely` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-scheduler/issues) ومعاه الكود ورسالة الخطأ.
