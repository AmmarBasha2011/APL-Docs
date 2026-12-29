Last updated: 2026-12-08

# مكتبة aioredlock

مكتبة aioredlock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aioredlock`.

حزمة Python: [`aioredlock`](https://pypi.org/project/aioredlock/). الرخصة: PSF-2.0. الريبو: [apl-aioredlock](https://github.com/AmmarBasha2011/apl-aioredlock).

## التثبيت

```
عمار مكتبة تحميل aioredlock
```

## الاستخدام

```apl
استورد aioredlock
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 36، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `يوريدلوك_الجوريثم_يوريدلوك` | `aioredlock.algorithm.Aioredlock` |
| `يوريدلوك_الجوريثم_يوريدلوك_جلب_اكتيف_لوكس` | `aioredlock.algorithm.Aioredlock.get_active_locks` |
| `يوريدلوك_الجوريثم_يوريدلوك_جلب_قفل` | `aioredlock.algorithm.Aioredlock.get_lock` |
| `يوريدلوك_الجوريثم_يوريدلوك_ديستروي` | `aioredlock.algorithm.Aioredlock.destroy` |
| `يوريدلوك_الجوريثم_يوريدلوك_قفل` | `aioredlock.algorithm.Aioredlock.lock` |
| `يوريدلوك_الجوريثم_يوريدلوك_مدّد` | `aioredlock.algorithm.Aioredlock.extend` |
| `يوريدلوك_الجوريثم_يوريدلوك_هل_لوكيد` | `aioredlock.algorithm.Aioredlock.is_locked` |
| `يوريدلوك_الجوريثم_يوريدلوك_ونلوك` | `aioredlock.algorithm.Aioredlock.unlock` |
| `يوريدلوك_ريديس_ريديس` | `aioredlock.redis.Redis` |
| `يوريدلوك_ريديس_ريديس_امسح_كونيكتيونس` | `aioredlock.redis.Redis.clear_connections` |
| `يوريدلوك_ريديس_ريديس_جلب_قفل_مدة_حياة` | `aioredlock.redis.Redis.get_lock_ttl` |
| `يوريدلوك_ريديس_ريديس_ضبط_قفل` | `aioredlock.redis.Redis.set_lock` |
| `يوريدلوك_ريديس_ريديس_هل_لوكيد` | `aioredlock.redis.Redis.is_locked` |
| `يوريدلوك_ريديس_ريديس_ونسيت_قفل` | `aioredlock.redis.Redis.unset_lock` |
| `يوريدلوك_ريديس_ريس_خطأ` | `aioredlock.redis.raise_error` |
| `يوريدلوك_ريديس_كل_يكوال` | `aioredlock.redis.all_equal` |
| `يوريدلوك_ريديس_ينستانك` | `aioredlock.redis.Instance` |
| `يوريدلوك_ريديس_ينستانك_أغلق` | `aioredlock.redis.Instance.close` |
| `يوريدلوك_ريديس_ينستانك_جلب_قفل_مدة_حياة` | `aioredlock.redis.Instance.get_lock_ttl` |
| `يوريدلوك_ريديس_ينستانك_ضبط_قفل` | `aioredlock.redis.Instance.set_lock` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-aioredlock/issues) ومعاه الكود ورسالة الخطأ.
