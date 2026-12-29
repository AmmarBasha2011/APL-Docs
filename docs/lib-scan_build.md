Last updated: 2026-12-08

# مكتبة scan_build

مكتبة clanganalyzer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clanganalyzer`.

حزمة Python: [`scan-build`](https://pypi.org/project/scan-build/). الرخصة: PSF-2.0. الريبو: [apl-scan_build](https://github.com/AmmarBasha2011/apl-scan_build).

## التثبيت

```
عمار مكتبة تحميل scan_build
```

## الاستخدام

```apl
استورد clanganalyzer
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 72، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `كلانجاناليزير_إعداد_اناليزير_إعداد` | `clanganalyzer.config.AnalyzerConfig` |
| `كلانجاناليزير_إعداد_جلب_ديسابليد_ارتشيتيكتوريس` | `clanganalyzer.config.get_disabled_architectures` |
| `كلانجاناليزير_إعداد_جلب_سوبورتيد_لانجواجيس` | `clanganalyzer.config.get_supported_languages` |
| `كلانجاناليزير_إعداد_جلب_يجنوريد_أعلام` | `clanganalyzer.config.get_ignored_flags` |
| `كلانجاناليزير_ارجومينتس_إنشاء_بارسير` | `clanganalyzer.arguments.create_parser` |
| `كلانجاناليزير_ارجومينتس_بارس_ارجس` | `clanganalyzer.arguments.parse_args` |
| `كلانجاناليزير_ارجومينتس_برينت_اكتيف_تشيكيرس` | `clanganalyzer.arguments.print_active_checkers` |
| `كلانجاناليزير_ارجومينتس_برينت_تشيكيرس` | `clanganalyzer.arguments.print_checkers` |
| `كلانجاناليزير_ارجومينتس_ريكونفيجور_تسجيل` | `clanganalyzer.arguments.reconfigure_logging` |
| `كلانجاناليزير_ارجومينتس_فاليدات_ارجس` | `clanganalyzer.arguments.validate_args` |
| `كلانجاناليزير_ارجومينتس_نورماليز_ارجس` | `clanganalyzer.arguments.normalize_args` |
| `كلانجاناليزير_اناليز_ارتش_تشيك` | `clanganalyzer.analyze.arch_check` |
| `كلانجاناليزير_اناليز_استثناء` | `clanganalyzer.analyze.exclude` |
| `كلانجاناليزير_اناليز_اناليز_باراميتيرس` | `clanganalyzer.analyze.analyze_parameters` |
| `كلانجاناليزير_اناليز_اناليز_بويلد` | `clanganalyzer.analyze.analyze_build` |
| `كلانجاناليزير_اناليز_تارجيت_تشيك` | `clanganalyzer.analyze.target_check` |
| `كلانجاناليزير_اناليز_تسجيل_اناليزير_اوتبوت` | `clanganalyzer.analyze.logging_analyzer_output` |
| `كلانجاناليزير_اناليز_ريبورت_ديريكتوري` | `clanganalyzer.analyze.report_directory` |
| `كلانجاناليزير_اناليز_ريبورت_فيلور` | `clanganalyzer.analyze.report_failure` |
| `كلانجاناليزير_اناليز_ريكوير` | `clanganalyzer.analyze.require` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-scan_build/issues) ومعاه الكود ورسالة الخطأ.
