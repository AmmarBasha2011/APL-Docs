Last updated: 2026-12-08

# مكتبة pbxproj

مكتبة pbxproj للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pbxproj`.

حزمة Python: [`pbxproj`](https://pypi.org/project/pbxproj/). الرخصة: PSF-2.0. الريبو: [apl-pbxproj](https://github.com/AmmarBasha2011/apl-pbxproj).

## التثبيت

```
عمار مكتبة تحميل pbxproj
```

## الاستخدام

```apl
استورد pbxproj
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `بكسبروج_PBX_روت_وبجيكت_روت_وبجيكت` | `pbxproj.PBXRootObject.rootObject` |
| `بكسبروج_PBX_مفتاح_PBX_مفتاح` | `pbxproj.PBXKey.PBXKey` |
| `بكسبروج_PBX_مفتاح_PBX_مفتاح_جلب_بارينت` | `pbxproj.PBXKey.PBXKey.get_parent` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس` | `pbxproj.PBXObjects.objects` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_بارس` | `pbxproj.PBXObjects.objects.parse` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بروجيكت_كونفيجوراتيونس` | `pbxproj.PBXObjects.objects.get_project_configurations` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_بويلدفاسيس_عند_تارجيت` | `pbxproj.PBXObjects.objects.get_buildphases_on_target` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_تارجيتس` | `pbxproj.PBXObjects.objects.get_targets` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_سيكتيونس` | `pbxproj.PBXObjects.objects.get_sections` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_كونفيجوراتيونس_عند_تارجيتس` | `pbxproj.PBXObjects.objects.get_configurations_on_targets` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_مفاتيح` | `pbxproj.PBXObjects.objects.get_keys` |
| `بكسبروج_PBX_وبجيكتس_وبجيكتس_جلب_وبجيكتس_ين_سيكتيون` | `pbxproj.PBXObjects.objects.get_objects_in_section` |
| `بكسبروج_بكسكلي_افتح_بروجيكت` | `pbxproj.pbxcli.open_project` |
| `بكسبروج_بكسكلي_باكوب_بروجيكت` | `pbxproj.pbxcli.backup_project` |
| `بكسبروج_بكسكلي_بكسبروج_شو_يكسيكوت` | `pbxproj.pbxcli.pbxproj_show.execute` |
| `بكسبروج_بكسكلي_بكسبروج_علم_مين` | `pbxproj.pbxcli.pbxproj_flag.main` |
| `بكسبروج_بكسكلي_بكسبروج_علم_يكسيكوت` | `pbxproj.pbxcli.pbxproj_flag.execute` |
| `بكسبروج_بكسكلي_بكسبروج_فولدير_مين` | `pbxproj.pbxcli.pbxproj_folder.main` |
| `بكسبروج_بكسكلي_بكسبروج_فولدير_يكسيكوت` | `pbxproj.pbxcli.pbxproj_folder.execute` |
| `بكسبروج_بكسكلي_بكسبروج_ملف_مين` | `pbxproj.pbxcli.pbxproj_file.main` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pbxproj/issues) ومعاه الكود ورسالة الخطأ.
