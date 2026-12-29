Last updated: 2026-12-08

# مكتبة fpgen

مكتبة fpgen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fpgen`.

حزمة Python: [`fpgen`](https://pypi.org/project/fpgen/). الرخصة: PSF-2.0. الريبو: [apl-fpgen](https://github.com/AmmarBasha2011/apl-fpgen).

## التثبيت

```
عمار مكتبة تحميل fpgen
```

## الاستخدام

```apl
استورد fpgen
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 50، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `فبجين_بكجمان_احذف_موديل` | `fpgen.pkgman.remove_model` |
| `فبجين_بكجمان_اسيرت_دونلوديد` | `fpgen.pkgman.assert_downloaded` |
| `فبجين_بكجمان_دونلود_موديل` | `fpgen.pkgman.download_model` |
| `فبجين_بكجمان_ديكومبريس_موديل` | `fpgen.pkgman.decompress_model` |
| `فبجين_بكجمان_ريكومبريس_موديل` | `fpgen.pkgman.recompress_model` |
| `فبجين_بكجمان_فيليس_ار_ريسينت` | `fpgen.pkgman.files_are_recent` |
| `فبجين_بكجمان_موديل_بولير` | `fpgen.pkgman.ModelPuller` |
| `فبجين_بكجمان_موديل_بولير_تشيك_اسيت` | `fpgen.pkgman.ModelPuller.check_asset` |
| `فبجين_بكجمان_موديل_بولير_جلب_اسيت` | `fpgen.pkgman.ModelPuller.get_asset` |
| `فبجين_بكجمان_موديل_بولير_دونلود` | `fpgen.pkgman.ModelPuller.download` |
| `فبجين_بكجمان_موديل_بولير_ميسينج_اسيت_خطأ` | `fpgen.pkgman.ModelPuller.missing_asset_error` |
| `فبجين_بكجمان_يكستراكت_جسون` | `fpgen.pkgman.extract_json` |
| `فبجين_بيسيان_نيتورك_بيسيان_نود` | `fpgen.bayesian_network.BayesianNode` |
| `فبجين_بيسيان_نيتورك_بيسيان_نود_جلب_بروبابيليتيس_جيفين_كنون_قيم` | `fpgen.bayesian_network.BayesianNode.get_probabilities_given_known_values` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك` | `fpgen.bayesian_network.BayesianNetwork` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_تراك` | `fpgen.bayesian_network.BayesianNetwork.trace` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_ديستريبوتيون_فور_نود` | `fpgen.bayesian_network.BayesianNetwork.get_distribution_for_node` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_شاريد_بوسيبيليتيس` | `fpgen.bayesian_network.BayesianNetwork.get_shared_possibilities` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جلب_كل_انسيستورس` | `fpgen.bayesian_network.BayesianNetwork.get_all_ancestors` |
| `فبجين_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_سيرتين_نوديس` | `fpgen.bayesian_network.BayesianNetwork.generate_certain_nodes` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-fpgen/issues) ومعاه الكود ورسالة الخطأ.
