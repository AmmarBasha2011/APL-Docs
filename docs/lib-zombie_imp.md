Last updated: 2026-12-08

# مكتبة zombie_imp

مكتبة imp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imp`.

حزمة Python: [`zombie-imp`](https://pypi.org/project/zombie-imp/). الرخصة: PSF-2.0. الريبو: [apl-zombie_imp](https://github.com/AmmarBasha2011/apl-zombie_imp).

## التثبيت

```
عمار مكتبة تحميل zombie_imp
```

## الاستخدام

```apl
استورد imp
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 16، الثوابت: 10).

| الكلمة | بتقابل |
|---|---|
| `يمب_جد_مودول` | `imp.find_module` |
| `يمب_جديد_مودول` | `imp.new_module` |
| `يمب_جلب_تاج` | `imp.get_tag` |
| `يمب_جلب_سوفيكسيس` | `imp.get_suffixes` |
| `يمب_جلب_ماجيك` | `imp.get_magic` |
| `يمب_حمّل_باكاج` | `imp.load_package` |
| `يمب_حمّل_ديناميك` | `imp.load_dynamic` |
| `يمب_حمّل_ساورك` | `imp.load_source` |
| `يمب_حمّل_كومبيليد` | `imp.load_compiled` |
| `يمب_حمّل_مودول` | `imp.load_module` |
| `يمب_ذاكرة_مؤقتة_فروم_ساورك` | `imp.cache_from_source` |
| `يمب_ريلود` | `imp.reload` |
| `يمب_ساورك_فروم_ذاكرة_مؤقتة` | `imp.source_from_cache` |
| `يمب_نول_يمبورتير` | `imp.NullImporter` |
| `يمب_نول_يمبورتير_جد_مودول` | `imp.NullImporter.find_module` |
| `يمب_ينيت_بويلتين` | `imp.init_builtin` |
| `يمب_C_بويلتين` | `imp.C_BUILTIN` |
| `يمب_C_يكستينسيون` | `imp.C_EXTENSION` |
| `يمب_IMP_HOOK` | `imp.IMP_HOOK` |
| `يمب_PKG_ديريكتوري` | `imp.PKG_DIRECTORY` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-zombie_imp/issues) ومعاه الكود ورسالة الخطأ.
