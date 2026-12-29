Last updated: 2026-12-08

# مكتبة appdata

مكتبة appdata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `appdata`.

حزمة Python: [`appdata`](https://pypi.org/project/appdata/). الرخصة: PSF-2.0. الريبو: [apl-appdata](https://github.com/AmmarBasha2011/apl-appdata).

## التثبيت

```
عمار مكتبة تحميل appdata
```

## الاستخدام

```apl
استورد appdata
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 12، الثوابت: 3).

| الكلمة | بتقابل |
|---|---|
| `ابداتا_اب_بيانات_باثس` | `appdata.AppDataPaths` |
| `ابداتا_اب_بيانات_باثس_امسح` | `appdata.AppDataPaths.clear` |
| `ابداتا_اب_بيانات_باثس_تشيك_فور_يكسيبتيونس` | `appdata.AppDataPaths.check_for_exceptions` |
| `ابداتا_اب_بيانات_باثس_جلب_إعداد_مسار` | `appdata.AppDataPaths.get_config_path` |
| `ابداتا_اب_بيانات_باثس_جلب_سجل_ملف_مسار` | `appdata.AppDataPaths.get_log_file_path` |
| `ابداتا_اب_بيانات_باثس_جلب_قفل_ملف_مسار` | `appdata.AppDataPaths.get_lock_file_path` |
| `ابداتا_اب_بيانات_باثس_سيتوب` | `appdata.AppDataPaths.setup` |
| `ابداتا_اب_بيانات_باثس_قفل` | `appdata.AppDataPaths.lock` |
| `ابداتا_قفل_ملف_باسيد_قفل` | `appdata.lock.FileBasedLock` |
| `ابداتا_قفل_ملف_باسيد_قفل_اكوير` | `appdata.lock.FileBasedLock.acquire` |
| `ابداتا_قفل_ملف_باسيد_قفل_ريليس` | `appdata.lock.FileBasedLock.release` |
| `ابداتا_قفل_ملف_باسيد_قفل_كونتيكست` | `appdata.lock.FileBasedLock.context` |
| `ابداتا_اب_بيانات_باثس_افتراضي_EXT` | `appdata.AppDataPaths.DEFAULT_EXT` |
| `ابداتا_اب_بيانات_باثس_افتراضي_LOCK_FILE_NAME` | `appdata.AppDataPaths.DEFAULT_LOCK_FILE_NAME` |
| `ابداتا_اب_بيانات_باثس_افتراضي_LOG_FILE_NAME` | `appdata.AppDataPaths.DEFAULT_LOG_FILE_NAME` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-appdata/issues) ومعاه الكود ورسالة الخطأ.
