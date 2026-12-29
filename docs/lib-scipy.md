Last updated: 2026-12-05

# مكتبة scipy

إحصاء وتحسين وحسابات علمية.

التصنيف: بيانات. حزمة Python: [`scipy`](https://pypi.org/project/scipy/). الريبو: [apl-scipy](https://github.com/AmmarBasha2011/apl-scipy).

## التثبيت

```
عمار مكتبة تحميل scipy
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من scipy استورد stats, optimize
اطبع("متوسط:", stats.tmean([1, 2, 3, 4, 5]))
نتيجة = optimize.minimize_scalar(lambda س: (س - 3) ** 2)
اطبع("أصغر قيمة عند:", round(float(نتيجة.x), 3))
```

## النتيجة

```
متوسط: 3.0
 أصغر قيمة عند: 3.0
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `اختبار_11` | `scipy.test` |
| `أظهر_إعداد_2` | `scipy.show_config` |
| `منخفض_مستوى_قابل_للاستدعاء` | `scipy.LowLevelCallable` |
| `اختبار_22` | `scipy.io.test` |
| `ساي_ODR` | `scipy.odr.ODR` |
| `ساي_dct` | `scipy.fft.dct` |
| `ساي_dst` | `scipy.fft.dst` |
| `ساي_f` | `scipy.stats.f` |
| `ساي_fft` | `scipy.fft.fft` |
| `ساي_fht` | `scipy.fft.fht` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-scipy/issues) ومعاه الكود ورسالة الخطأ.
