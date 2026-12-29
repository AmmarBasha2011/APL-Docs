Last updated: 2026-12-08

# مكتبة celery_singleton

مكتبة celery_singleton للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `celery_singleton`.

حزمة Python: [`celery-singleton`](https://pypi.org/project/celery-singleton/). الرخصة: PSF-2.0. الريبو: [apl-celery_singleton](https://github.com/AmmarBasha2011/apl-celery_singleton).

## التثبيت

```
عمار مكتبة تحميل celery_singleton
```

## الاستخدام

```apl
استورد celery_singleton
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `سيليري_سينجليتون_إعداد_إعداد` | `celery_singleton.config.Config` |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند` | `celery_singleton.backends.base.BaseBackend` |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_امسح` | `celery_singleton.backends.base.BaseBackend.clear` |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_جلب` | `celery_singleton.backends.base.BaseBackend.get` |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_قفل` | `celery_singleton.backends.base.BaseBackend.lock` |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_ونلوك` | `celery_singleton.backends.base.BaseBackend.unlock` |
| `سيليري_سينجليتون_باكيندس_جلب_باكيند` | `celery_singleton.backends.get_backend` |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند` | `celery_singleton.backends.redis.RedisBackend` |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_امسح` | `celery_singleton.backends.redis.RedisBackend.clear` |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_جلب` | `celery_singleton.backends.redis.RedisBackend.get` |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_قفل` | `celery_singleton.backends.redis.RedisBackend.lock` |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_ونلوك` | `celery_singleton.backends.redis.RedisBackend.unlock` |
| `سيليري_سينجليتون_سينجليتون_امسح_لوكس` | `celery_singleton.singleton.clear_locks` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون` | `celery_singleton.singleton.Singleton` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_ابلي_اسينك` | `celery_singleton.singleton.Singleton.apply_async` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_اكوير_قفل` | `celery_singleton.singleton.Singleton.aquire_lock` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_جلب_يكسيستينج_تاسك_يد` | `celery_singleton.singleton.Singleton.get_existing_task_id` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_جينيرات_قفل` | `celery_singleton.singleton.Singleton.generate_lock` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_ريليس_قفل` | `celery_singleton.singleton.Singleton.release_lock` |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_عند_دوبليكات` | `celery_singleton.singleton.Singleton.on_duplicate` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-celery_singleton/issues) ومعاه الكود ورسالة الخطأ.
