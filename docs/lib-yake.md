Last updated: 2026-12-08

# مكتبة yake

مكتبة yake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yake`.

حزمة Python: [`yake`](https://pypi.org/project/yake/). الرخصة: PSF-2.0. الريبو: [apl-yake](https://github.com/AmmarBasha2011/apl-yake).

## التثبيت

```
عمار مكتبة تحميل yake
```

## الاستخدام

```apl
استورد yake
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 45، الثوابت: 5).

| الكلمة | بتقابل |
|---|---|
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة` | `yake.data.single_word.SingleWord` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_أضف_وكور` | `yake.data.single_word.SingleWord.add_occur` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب` | `yake.data.single_word.SingleWord.get` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_جراف_ميتريكس` | `yake.data.single_word.SingleWord.get_graph_metrics` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_متري` | `yake.data.single_word.SingleWord.get_metric` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_حدّث_ه` | `yake.data.single_word.SingleWord.update_h` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ضبط_متري` | `yake.data.single_word.SingleWord.set_metric` |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ينفاليدات_جراف_ذاكرة_مؤقتة` | `yake.data.single_word.SingleWord.invalidate_graph_cache` |
| `ياك_بيانات_فيتوريس_جلب_فيتور_اجريجاتيون` | `yake.data.features.get_feature_aggregation` |
| `ياك_بيانات_فيتوريس_كالكولات_تيرم_فيتوريس` | `yake.data.features.calculate_term_features` |
| `ياك_بيانات_فيتوريس_كالكولات_كومبوسيد_فيتوريس` | `yake.data.features.calculate_composed_features` |
| `ياك_بيانات_كور_بيانات_كور` | `yake.data.core.DataCore` |
| `ياك_بيانات_كور_بيانات_كور_أضف_كوكور` | `yake.data.core.DataCore.add_cooccur` |
| `ياك_بيانات_كور_بيانات_كور_أضف_ور_حدّث_كومبوسيدورد` | `yake.data.core.DataCore.add_or_update_composedword` |
| `ياك_بيانات_كور_بيانات_كور_بويلد_سينجل_تيرمس_فيتوريس` | `yake.data.core.DataCore.build_single_terms_features` |
| `ياك_بيانات_كور_بيانات_كور_بويلد_كانديدات` | `yake.data.core.DataCore.build_candidate` |
| `ياك_بيانات_كور_بيانات_كور_بويلد_مولت_تيرمس_فيتوريس` | `yake.data.core.DataCore.build_mult_terms_features` |
| `ياك_بيانات_كور_بيانات_كور_جلب_تاج` | `yake.data.core.DataCore.get_tag` |
| `ياك_بيانات_كور_بيانات_كور_جلب_تيرم` | `yake.data.core.DataCore.get_term` |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة` | `yake.data.composed_word.ComposedWord` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-yake/issues) ومعاه الكود ورسالة الخطأ.
