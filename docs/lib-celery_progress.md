Last updated: 2026-12-08

# مكتبة celery_progress

مكتبة celery_progress للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `celery_progress`.

حزمة Python: [`celery-progress`](https://pypi.org/project/celery-progress/). الرخصة: PSF-2.0. الريبو: [apl-celery_progress](https://github.com/AmmarBasha2011/apl-celery_progress).

## التثبيت

```
عمار مكتبة تحميل celery_progress
```

## الاستخدام

```apl
استورد celery_progress
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 22، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير` | `celery_progress.backend.BaseProgressRecorder` |
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.BaseProgressRecorder.set_progress` |
| `سيليري_بروجريس_باكيند_أساس_بروجريس_ريكوردير_ينكريمينت_بروجريس` | `celery_progress.backend.BaseProgressRecorder.increment_progress` |
| `سيليري_بروجريس_باكيند_بروجريس` | `celery_progress.backend.Progress` |
| `سيليري_بروجريس_باكيند_بروجريس_جلب_معلومات` | `celery_progress.backend.Progress.get_info` |
| `سيليري_بروجريس_باكيند_بروجريس_ريكوردير` | `celery_progress.backend.ProgressRecorder` |
| `سيليري_بروجريس_باكيند_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.ProgressRecorder.set_progress` |
| `سيليري_بروجريس_باكيند_جمّع_بروجريس` | `celery_progress.backend.GroupProgress` |
| `سيليري_بروجريس_باكيند_جمّع_بروجريس_جلب_معلومات` | `celery_progress.backend.GroupProgress.get_info` |
| `سيليري_بروجريس_باكيند_كنون_نتيجة` | `celery_progress.backend.KnownResult` |
| `سيليري_بروجريس_باكيند_كنون_نتيجة_ريدي` | `celery_progress.backend.KnownResult.ready` |
| `سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير` | `celery_progress.backend.ConsoleProgressRecorder` |
| `سيليري_بروجريس_باكيند_كونسول_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.ConsoleProgressRecorder.set_progress` |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير` | `celery_progress.backend.AbstractProgressRecorder` |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ضبط_بروجريس` | `celery_progress.backend.AbstractProgressRecorder.set_progress` |
| `سيليري_بروجريس_باكيند_مجرد_بروجريس_ريكوردير_ينكريمينت_بروجريس` | `celery_progress.backend.AbstractProgressRecorder.increment_progress` |
| `سيليري_بروجريس_عروض_جلب_بروجريس` | `celery_progress.views.get_progress` |
| `سيليري_بروجريس_عروض_جلب_جمّع_بروجريس` | `celery_progress.views.get_group_progress` |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_كلوسينج_جمّع_سيند` | `celery_progress.websockets.backend.closing_group_send` |
| `سيليري_بروجريس_ويبسوكيتس_باكيند_ويب_سوكيت_بروجريس_ريكوردير` | `celery_progress.websockets.backend.WebSocketProgressRecorder` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-celery_progress/issues) ومعاه الكود ورسالة الخطأ.
