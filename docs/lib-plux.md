Last updated: 2026-12-08

# مكتبة plux

مكتبة plux للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plux`.

حزمة Python: [`plux`](https://pypi.org/project/plux/). الرخصة: PSF-2.0. الريبو: [apl-plux](https://github.com/AmmarBasha2011/apl-plux).

## التثبيت

```
عمار مكتبة تحميل plux
```

## الاستخدام

```apl
استورد plux
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 132، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `بلوكس_بويلد_إعداد_اقرأ_بلوكس_إعداد_فروم_وركدير` | `plux.build.config.read_plux_config_from_workdir` |
| `بلوكس_بويلد_إعداد_بارس_بيبروجيكت_تومل` | `plux.build.config.parse_pyproject_toml` |
| `بلوكس_بويلد_إعداد_بلوكس_كونفيجوراتيون` | `plux.build.config.PluxConfiguration` |
| `بلوكس_بويلد_إعداد_بلوكس_كونفيجوراتيون_ميرج` | `plux.build.config.PluxConfiguration.merge` |
| `بلوكس_بويلد_إعداد_بويلد_باكيند` | `plux.build.config.BuildBackend` |
| `بلوكس_بويلد_إعداد_حمّل_بيبروجيكت_تومل` | `plux.build.config.load_pyproject_toml` |
| `بلوكس_بويلد_إعداد_ديتيرمين_بويلد_باكيند_فروم_إعداد` | `plux.build.config.determine_build_backend_from_config` |
| `بلوكس_بويلد_إعداد_ديتيرمين_بويلد_باكيند_فروم_بيبروجيكت_إعداد` | `plux.build.config.determine_build_backend_from_pyproject_config` |
| `بلوكس_بويلد_إعداد_ينتريبوينت_بويلد_نمط` | `plux.build.config.EntrypointBuildMode` |
| `بلوكس_بويلد_بروجيكت_بروجيكت` | `plux.build.project.Project` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_إنشاء_باكاج_فيندير` | `plux.build.project.Project.create_package_finder` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_إنشاء_بلوجين_فهرس_بويلدير` | `plux.build.project.Project.create_plugin_index_builder` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_اقرأ_ستاتيك_بلوكس_إعداد` | `plux.build.project.Project.read_static_plux_config` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_بويلد_ينتريبوينتس` | `plux.build.project.Project.build_entrypoints` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_جد_بلوكس_فهرس_ملف` | `plux.build.project.Project.find_plux_index_file` |
| `بلوكس_بويلد_بروجيكت_بروجيكت_جد_ينتري_بوينت_ملف` | `plux.build.project.Project.find_entry_point_file` |
| `بلوكس_بويلد_ديسكوفيري_باكاج_فيندير` | `plux.build.discovery.PackageFinder` |
| `بلوكس_بويلد_ديسكوفيري_باكاج_فيندير_جد_باكاجيس` | `plux.build.discovery.PackageFinder.find_packages` |
| `بلوكس_بويلد_ديسكوفيري_بلوجين_فروم_باكاج_فيندير` | `plux.build.discovery.PluginFromPackageFinder` |
| `بلوكس_بويلد_ديسكوفيري_بلوجين_فروم_باكاج_فيندير_جد_بلوجينس` | `plux.build.discovery.PluginFromPackageFinder.find_plugins` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-plux/issues) ومعاه الكود ورسالة الخطأ.
