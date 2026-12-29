Last updated: 2026-12-08

# مكتبة openwakeword

مكتبة openwakeword للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openwakeword`.

حزمة Python: [`openwakeword`](https://pypi.org/project/openwakeword/). الرخصة: PSF-2.0. الريبو: [apl-openwakeword](https://github.com/AmmarBasha2011/apl-openwakeword).

## التثبيت

```
عمار مكتبة تحميل openwakeword
```

## الاستخدام

```apl
استورد openwakeword
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `وبينواكيورد_جلب_بريترينيد_موديل_باثس` | `openwakeword.get_pretrained_model_paths` |
| `وبينواكيورد_فاد_VAD` | `openwakeword.vad.VAD` |
| `وبينواكيورد_فاد_VAD_بريديكت` | `openwakeword.vad.VAD.predict` |
| `وبينواكيورد_فاد_VAD_ريسيت_ستاتيس` | `openwakeword.vad.VAD.reset_states` |
| `وبينواكيورد_كوستوم_فيريفير_موديل_ترين_فيريفير_موديل` | `openwakeword.custom_verifier_model.train_verifier_model` |
| `وبينواكيورد_كوستوم_فيريفير_موديل_ترين_كوستوم_فيريفير` | `openwakeword.custom_verifier_model.train_custom_verifier` |
| `وبينواكيورد_كوستوم_فيريفير_موديل_جلب_ريفيرينك_كليب_فيتوريس` | `openwakeword.custom_verifier_model.get_reference_clip_features` |
| `وبينواكيورد_كوستوم_فيريفير_موديل_سطّح_فيتوريس` | `openwakeword.custom_verifier_model.flatten_features` |
| `وبينواكيورد_موديل_موديل` | `openwakeword.model.Model` |
| `وبينواكيورد_موديل_موديل_بريديكت` | `openwakeword.model.Model.predict` |
| `وبينواكيورد_موديل_موديل_بريديكت_كليب` | `openwakeword.model.Model.predict_clip` |
| `وبينواكيورد_موديل_موديل_جلب_بارينت_موديل_فروم_لابيل` | `openwakeword.model.Model.get_parent_model_from_label` |
| `وبينواكيورد_موديل_موديل_ريسيت` | `openwakeword.model.Model.reset` |
| `وبينواكيورد_ميتريكس_جلب_خطأ_بوسيتيفيس` | `openwakeword.metrics.get_false_positives` |
| `وبينواكيورد_ميتريكس_جينيرات_روك_كورف_تبرس` | `openwakeword.metrics.generate_roc_curve_tprs` |
| `وبينواكيورد_ميتريكس_جينيرات_روك_كورف_فبرس` | `openwakeword.metrics.generate_roc_curve_fprs` |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس` | `openwakeword.utils.AudioFeatures` |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_فيتوريس` | `openwakeword.utils.AudioFeatures.get_features` |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_يمبيدينج_شاب` | `openwakeword.utils.AudioFeatures.get_embedding_shape` |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_ريسيت` | `openwakeword.utils.AudioFeatures.reset` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-openwakeword/issues) ومعاه الكود ورسالة الخطأ.
