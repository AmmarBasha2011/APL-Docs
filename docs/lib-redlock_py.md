Last updated: 2026-12-08

# مكتبة redlock_py

مكتبة redlock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redlock`.

حزمة Python: [`redlock-py`](https://pypi.org/project/redlock-py/). الرخصة: PSF-2.0. الريبو: [apl-redlock_py](https://github.com/AmmarBasha2011/apl-redlock_py).

## التثبيت

```
عمار مكتبة تحميل redlock_py
```

## الاستخدام

```apl
استورد redlock
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `ريدلوك_ريدلوك` | `redlock.Redlock` |
| `ريدلوك_ريدلوك_جلب_فريد_يد` | `redlock.Redlock.get_unique_id` |
| `ريدلوك_ريدلوك_قفل` | `redlock.Redlock.lock` |
| `ريدلوك_ريدلوك_قفل_ينستانك` | `redlock.Redlock.lock_instance` |
| `ريدلوك_ريدلوك_ونلوك` | `redlock.Redlock.unlock` |
| `ريدلوك_ريدلوك_ونلوك_ينستانك` | `redlock.Redlock.unlock_instance` |
| `ريدلوك_قفل` | `redlock.Lock` |
| `ريدلوك_كانوت_وبتين_قفل` | `redlock.CannotObtainLock` |
| `ريدلوك_كلي_سجل` | `redlock.cli.log` |
| `ريدلوك_كلي_قفل` | `redlock.cli.lock` |
| `ريدلوك_كلي_مين` | `redlock.cli.main` |
| `ريدلوك_كلي_ونلوك` | `redlock.cli.unlock` |
| `ريدلوك_مولتيبل_ريدلوك_استثناء` | `redlock.MultipleRedlockException` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-redlock_py/issues) ومعاه الكود ورسالة الخطأ.
