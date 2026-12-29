Last updated: 2026-12-08

# مكتبة minisignxml

مكتبة minisignxml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minisignxml`.

حزمة Python: [`minisignxml`](https://pypi.org/project/minisignxml/). الرخصة: PSF-2.0. الريبو: [apl-minisignxml](https://github.com/AmmarBasha2011/apl-minisignxml).

## التثبيت

```
عمار مكتبة تحميل minisignxml
```

## الاستخدام

```apl
استورد minisignxml
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 31، الثوابت: 17).

| الكلمة | بتقابل |
|---|---|
| `مينيسيجنكسمل_إعداد_سيجنينج_إعداد` | `minisignxml.config.SigningConfig` |
| `مينيسيجنكسمل_إعداد_سيجنينج_إعداد_افتراضي` | `minisignxml.config.SigningConfig.default` |
| `مينيسيجنكسمل_إعداد_فيريفي_إعداد` | `minisignxml.config.VerifyConfig` |
| `مينيسيجنكسمل_إعداد_فيريفي_إعداد_افتراضي` | `minisignxml.config.VerifyConfig.default` |
| `مينيسيجنكسمل_سيجن_سيجن` | `minisignxml.sign.sign` |
| `مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت` | `minisignxml.verify.extract_verified_element` |
| `مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت_اند_سيرتيفيكات` | `minisignxml.verify.extract_verified_element_and_certificate` |
| `مينيسيجنكسمل_يرورس_سيرتيفيكات_ميسماتش` | `minisignxml.errors.CertificateMismatch` |
| `مينيسيجنكسمل_يرورس_فيريفيكاتيون_فيليد` | `minisignxml.errors.VerificationFailed` |
| `مينيسيجنكسمل_يرورس_مولتيبل_يليمينتس_فاوند` | `minisignxml.errors.MultipleElementsFound` |
| `مينيسيجنكسمل_يرورس_ميني_سيجن_XML_خطأ` | `minisignxml.errors.MiniSignXMLError` |
| `مينيسيجنكسمل_يرورس_نو_ID_اتريبوت` | `minisignxml.errors.NoIDAttribute` |
| `مينيسيجنكسمل_يرورس_ونسوبورتيد_الجوريثم` | `minisignxml.errors.UnsupportedAlgorithm` |
| `مينيسيجنكسمل_يرورس_ونسوبورتيد_هاشير` | `minisignxml.errors.UnsupportedHasher` |
| `مينيسيجنكسمل_يرورس_يليمينت_نوت_فاوند` | `minisignxml.errors.ElementNotFound` |
| `مينيسيجنكسمل_ينتيرنال_ناميسباسيس_ماك_ناميسباك` | `minisignxml.internal.namespaces.make_namespace` |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_أساس_64_بيناري_كونتينت` | `minisignxml.internal.utils.base64_binary_content` |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_احذف_بريسيرفينج_وهيتيسباك` | `minisignxml.internal.utils.remove_preserving_whitespace` |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_اسي_ب_64` | `minisignxml.internal.utils.ascii_b64` |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_بالضبط_واحد` | `minisignxml.internal.utils.exactly_one` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-minisignxml/issues) ومعاه الكود ورسالة الخطأ.
