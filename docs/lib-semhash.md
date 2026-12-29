Last updated: 2026-12-08

# مكتبة semhash

مكتبة semhash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `semhash`.

حزمة Python: [`semhash`](https://pypi.org/project/semhash/). الرخصة: PSF-2.0. الريبو: [apl-semhash](https://github.com/AmmarBasha2011/apl-semhash).

## التثبيت

```
عمار مكتبة تحميل semhash
```

## الاستخدام

```apl
استورد semhash
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 35، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `سيمهاش_داتاموديلس_دوبليكات_ريكورد` | `semhash.datamodels.DuplicateRecord` |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة` | `semhash.datamodels.DeduplicationResult` |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_جلب_ليست_سيميلار_فروم_دوبليكاتيس` | `semhash.datamodels.DeduplicationResult.get_least_similar_from_duplicates` |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_ريثريشولد` | `semhash.datamodels.DeduplicationResult.rethreshold` |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_سيليكتيد_ويث_دوبليكاتيس` | `semhash.datamodels.DeduplicationResult.selected_with_duplicates` |
| `سيمهاش_داتاموديلس_سيليكتيد_ويث_دوبليكاتيس` | `semhash.datamodels.SelectedWithDuplicates` |
| `سيمهاش_داتاموديلس_صفّي_نتيجة` | `semhash.datamodels.FilterResult` |
| `سيمهاش_ريكوردس_احذف_يكساكت_دوبليكاتيس` | `semhash.records.remove_exact_duplicates` |
| `سيمهاش_ريكوردس_بريبار_ريكوردس` | `semhash.records.prepare_records` |
| `سيمهاش_ريكوردس_جمّع_ريكوردس_حسب_مفتاح` | `semhash.records.group_records_by_key` |
| `سيمهاش_ريكوردس_طبّق_ديدوبليكاتيون_نتيجة_إلى_سترينجس` | `semhash.records.map_deduplication_result_to_strings` |
| `سيمهاش_ريكوردس_فاليدات_كولومنس` | `semhash.records.validate_columns` |
| `سيمهاش_ريكوردس_قاموس_إلى_نص` | `semhash.records.dict_to_string` |
| `سيمهاش_سيمهاش_سيم_هاش` | `semhash.semhash.SemHash` |
| `سيمهاش_سيمهاش_سيم_هاش_جد_ريبريسينتاتيف` | `semhash.semhash.SemHash.find_representative` |
| `سيمهاش_سيمهاش_سيم_هاش_ديدوبليكات` | `semhash.semhash.SemHash.deduplicate` |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_جد_ريبريسينتاتيف` | `semhash.semhash.SemHash.self_find_representative` |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_ديدوبليكات` | `semhash.semhash.SemHash.self_deduplicate` |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_صفّي_اوتليرس` | `semhash.semhash.SemHash.self_filter_outliers` |
| `سيمهاش_سيمهاش_سيم_هاش_صفّي_اوتليرس` | `semhash.semhash.SemHash.filter_outliers` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-semhash/issues) ومعاه الكود ورسالة الخطأ.
