Last updated: 2026-12-08

# مكتبة typeid_python

مكتبة typeid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typeid`.

حزمة Python: [`typeid-python`](https://pypi.org/project/typeid-python/). الرخصة: PSF-2.0. الريبو: [apl-typeid_python](https://github.com/AmmarBasha2011/apl-typeid_python).

## التثبيت

```
عمار مكتبة تحميل typeid_python
```

## الاستخدام

```apl
استورد typeid
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 38، الثوابت: 12).

| الكلمة | بتقابل |
|---|---|
| `تيبيد_كوديكس_أساس_32_ديكود` | `typeid.codecs.base32.decode` |
| `تيبيد_كوديكس_أساس_32_ينكود` | `typeid.codecs.base32.encode` |
| `تيبيد_كور_بارسينج_جلب_بريفيكس_اند_سوفيكس` | `typeid.core.parsing.get_prefix_and_suffix` |
| `تيبيد_كور_تيبيد_فروم_نص` | `typeid.core.typeid.from_string` |
| `تيبيد_كور_تيبيد_فروم_ويد` | `typeid.core.typeid.from_uuid` |
| `تيبيد_كور_تيبيد_نوع_ID` | `typeid.core.typeid.TypeID` |
| `تيبيد_كور_تيبيد_نوع_ID_فروم_نص` | `typeid.core.typeid.TypeID.from_string` |
| `تيبيد_كور_تيبيد_نوع_ID_فروم_ويد` | `typeid.core.typeid.TypeID.from_uuid` |
| `تيبيد_كور_فاكتوري_تيبيد_فاكتوري` | `typeid.core.factory.typeid_factory` |
| `تيبيد_كور_فاكتوري_نوع_ID_فاكتوري` | `typeid.core.factory.TypeIDFactory` |
| `تيبيد_كور_فاليداتيون_فاليدات_بريفيكس` | `typeid.core.validation.validate_prefix` |
| `تيبيد_كور_فاليداتيون_فاليدات_سوفيكس_اند_ديكود` | `typeid.core.validation.validate_suffix_and_decode` |
| `تيبيد_كور_يرورس_بريفيكس_فاليداتيون_استثناء` | `typeid.core.errors.PrefixValidationException` |
| `تيبيد_كور_يرورس_سوفيكس_فاليداتيون_استثناء` | `typeid.core.errors.SuffixValidationException` |
| `تيبيد_كور_يرورس_نوع_ID_استثناء` | `typeid.core.errors.TypeIDException` |
| `تيبيد_كور_يرورس_ينفاليد_نوع_ID_نص_استثناء` | `typeid.core.errors.InvalidTypeIDStringException` |
| `تيبيد_يكسبلين_ديسكوفيري_تكرار_افتراضي_كانديدات_باثس` | `typeid.explain.discovery.iter_default_candidate_paths` |
| `تيبيد_يكسبلين_ديسكوفيري_ديسكوفير_ستشيما_مسار` | `typeid.explain.discovery.discover_schema_path` |
| `تيبيد_يكسبلين_ديسكوفيري_ديسكوفيري_نتيجة` | `typeid.explain.discovery.DiscoveryResult` |
| `تيبيد_يكسبلين_ريجيستري_حمّل_ريجيستري` | `typeid.explain.registry.load_registry` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-typeid_python/issues) ومعاه الكود ورسالة الخطأ.
