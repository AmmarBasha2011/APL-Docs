Last updated: 2026-12-05

# مكتبة qrcode

توليد أكواد QR.

التصنيف: صور ورسوم. حزمة Python: [`qrcode`](https://pypi.org/project/qrcode/). الريبو: [apl-qrcode](https://github.com/AmmarBasha2011/apl-qrcode).

## التثبيت

```
عمار مكتبة تحميل qrcode
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد qrcode
صورة = qrcode.make("https://ammarbasha2011.github.io/APL/", error_correction=كيو_ار_ERROR_كوريكت_M)
اطبع("اتعمل QR بحجم:", صورة.size)
```

## النتيجة

```
اتعمل QR بحجم: (370, 370)
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `كيو_ار_شغّل_يكسامبل` | `qrcode.run_example` |
| `كيو_ار_ERROR_كوريكت_H` | `qrcode.ERROR_CORRECT_H` |
| `كيو_ار_ERROR_كوريكت_L` | `qrcode.ERROR_CORRECT_L` |
| `كيو_ار_ERROR_كوريكت_M` | `qrcode.ERROR_CORRECT_M` |
| `كيو_ار_ERROR_كوريكت_Q` | `qrcode.ERROR_CORRECT_Q` |
| `كيو_ار_وتيل_G15` | `qrcode.util.G15` |
| `كيو_ار_وتيل_G18` | `qrcode.util.G18` |
| `كيو_ار_أساس_جلوج` | `qrcode.base.glog` |
| `كيو_ار_أساس_جيكسب` | `qrcode.base.gexp` |
| `كيو_ار_مين_ماك` | `qrcode.main.make` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-qrcode/issues) ومعاه الكود ورسالة الخطأ.
