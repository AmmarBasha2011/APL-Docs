Last updated: 2026-12-08

# مكتبة django_concurrency

مكتبة concurrency للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `concurrency`.

حزمة Python: [`django-concurrency`](https://pypi.org/project/django-concurrency/). الرخصة: PSF-2.0. الريبو: [apl-django_concurrency](https://github.com/AmmarBasha2011/apl-django_concurrency).

## التثبيت

```
عمار مكتبة تحميل django_concurrency
```

## الاستخدام

```apl
استورد concurrency
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `كونكورينسي_ابس_كونكورينسي_إعداد` | `concurrency.apps.ConcurrencyConfig` |
| `كونكورينسي_تريجيرس_أسقط_تريجيرس` | `concurrency.triggers.drop_triggers` |
| `كونكورينسي_تريجيرس_إنشاء_تريجيرس` | `concurrency.triggers.create_triggers` |
| `كونكورينسي_تريجيرس_بوستجر_SQL` | `concurrency.triggers.PostgreSQL` |
| `كونكورينسي_تريجيرس_تريجير_ريجيستري` | `concurrency.triggers.TriggerRegistry` |
| `كونكورينسي_تريجيرس_تريجير_ريجيستري_ألحق` | `concurrency.triggers.TriggerRegistry.append` |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري` | `concurrency.triggers.TriggerFactory` |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_أسقط` | `concurrency.triggers.TriggerFactory.drop` |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_إنشاء` | `concurrency.triggers.TriggerFactory.create` |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_تريجير` | `concurrency.triggers.TriggerFactory.get_trigger` |
| `كونكورينسي_تريجيرس_تريجير_فاكتوري_جلب_قائمة` | `concurrency.triggers.TriggerFactory.get_list` |
| `كونكورينسي_تريجيرس_جلب_تريجير_اسم` | `concurrency.triggers.get_trigger_name` |
| `كونكورينسي_تريجيرس_جلب_تريجيرس` | `concurrency.triggers.get_triggers` |
| `كونكورينسي_تريجيرس_سقليت_3` | `concurrency.triggers.Sqlite3` |
| `كونكورينسي_تريجيرس_فاكتوري` | `concurrency.triggers.factory` |
| `كونكورينسي_تريجيرس_مي_SQL` | `concurrency.triggers.MySQL` |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_ادمين_تيست_ميكسين` | `concurrency.test_utils.ConcurrencyAdminTestMixin` |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين` | `concurrency.test_utils.ConcurrencyTestMixin` |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_سافيتي` | `concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_safety` |
| `كونكورينسي_تيست_وتيلس_كونكورينسي_تيست_ميكسين_تيست_كونكورينسي_كونفليكت` | `concurrency.test_utils.ConcurrencyTestMixin.test_concurrency_conflict` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-django_concurrency/issues) ومعاه الكود ورسالة الخطأ.
