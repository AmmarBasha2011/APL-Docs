Last updated: 2026-12-08

# مكتبة pins

مكتبة pins للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pins`.

حزمة Python: [`pins`](https://pypi.org/project/pins/). الرخصة: PSF-2.0. الريبو: [apl-pins](https://github.com/AmmarBasha2011/apl-pins).

## التثبيت

```
عمار مكتبة تحميل pins
```

## الاستخدام

```apl
استورد pins
```

## الكلمات اللي بتضيفها

**224 عنصراً عربياً** (الدوال: 208، الثوابت: 16).

| الكلمة | بتقابل |
|---|---|
| `بينس_إعداد_جلب_الو_بيكل_اقرأ` | `pins.config.get_allow_pickle_read` |
| `بينس_إعداد_جلب_الو_رسك_شورت_اسم` | `pins.config.get_allow_rsc_short_name` |
| `بينس_إعداد_جلب_بيانات_دير` | `pins.config.get_data_dir` |
| `بينس_إعداد_جلب_ذاكرة_مؤقتة_دير` | `pins.config.get_cache_dir` |
| `بينس_إعداد_جلب_فيتور_بريفيو` | `pins.config.get_feature_preview` |
| `بينس_بوردس_I_ملف_سيستيم` | `pins.boards.IFileSystem` |
| `بينس_بوردس_I_ملف_سيستيم_افتح` | `pins.boards.IFileSystem.open` |
| `بينس_بوردس_I_ملف_سيستيم_بوت` | `pins.boards.IFileSystem.put` |
| `بينس_بوردس_I_ملف_سيستيم_جلب` | `pins.boards.IFileSystem.get` |
| `بينس_بوردس_I_ملف_سيستيم_رم` | `pins.boards.IFileSystem.rm` |
| `بينس_بوردس_I_ملف_سيستيم_لس` | `pins.boards.IFileSystem.ls` |
| `بينس_بوردس_I_ملف_سيستيم_معلومات` | `pins.boards.IFileSystem.info` |
| `بينس_بوردس_I_ملف_سيستيم_مكدير` | `pins.boards.IFileSystem.mkdir` |
| `بينس_بوردس_I_ملف_سيستيم_يكسيستس` | `pins.boards.IFileSystem.exists` |
| `بينس_بوردس_أساس_بورد` | `pins.boards.BaseBoard` |
| `بينس_بوردس_أساس_بورد_بريبار_بين_فيرسيون` | `pins.boards.BaseBoard.prepare_pin_version` |
| `بينس_بوردس_أساس_بورد_بين_احذف` | `pins.boards.BaseBoard.pin_delete` |
| `بينس_بوردس_أساس_بورد_بين_اقرأ` | `pins.boards.BaseBoard.pin_read` |
| `بينس_بوردس_أساس_بورد_بين_اكتب` | `pins.boards.BaseBoard.pin_write` |
| `بينس_بوردس_أساس_بورد_بين_بروس` | `pins.boards.BaseBoard.pin_browse` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pins/issues) ومعاه الكود ورسالة الخطأ.
