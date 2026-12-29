Last updated: 2026-12-05

# مكتبة matplotlib

رسم المنحنيات والأعمدة وحفظها كصور.

التصنيف: صور ورسوم. حزمة Python: [`matplotlib`](https://pypi.org/project/matplotlib/). الريبو: [apl-matplotlib](https://github.com/AmmarBasha2011/apl-matplotlib).

## التثبيت

```
عمار مكتبة تحميل matplotlib
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد matplotlib, os, tempfile
ماتبلوتلب_وس("Agg")
ماتبلوتلب_بيبلوت_بلوت([1, 2, 3], [1, 4, 9])
ماتبلوتلب_بيبلوت_تيتل("مربعات")
مسار = os.path.join(tempfile.gettempdir(), "apl_plot.png")
ماتبلوتلب_بيبلوت_سافيفيج(مسار)
اطبع("الملف اتكتب؟", os.path.getsize(مسار) > 0)
```

## النتيجة

```
الملف اتكتب؟ True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ماتبلوتلب_رك` | `matplotlib.rc` |
| `ماتبلوتلب_وس` | `matplotlib.use` |
| `ماتبلوتلب_رك_ملف` | `matplotlib.rc_file` |
| `ماتبلوتلب_رك_بارامس` | `matplotlib.RcParams` |
| `ماتبلوتلب_رك_بارامس_2` | `matplotlib.rc_params` |
| `ماتبلوتلب_رك_كونتيكست` | `matplotlib.rc_context` |
| `ماتبلوتلب_ركديفاولتس` | `matplotlib.rcdefaults` |
| `ماتبلوتلب_جلب_باكيند` | `matplotlib.get_backend` |
| `ماتبلوتلب_ينتيراكتيف` | `matplotlib.interactive` |
| `ماتبلوتلب_جلب_كاتشيدير` | `matplotlib.get_cachedir` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-matplotlib/issues) ومعاه الكود ورسالة الخطأ.
