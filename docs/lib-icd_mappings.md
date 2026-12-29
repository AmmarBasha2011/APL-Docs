Last updated: 2026-12-08

# مكتبة icd_mappings

مكتبة icdmappings للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icdmappings`.

حزمة Python: [`icd-mappings`](https://pypi.org/project/icd-mappings/). الرخصة: PSF-2.0. الريبو: [apl-icd_mappings](https://github.com/AmmarBasha2011/apl-icd_mappings).

## التثبيت

```
عمار مكتبة تحميل icd_mappings
```

## الاستخدام

```apl
استورد icdmappings
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور` | `icdmappings.validators.icd10_validator.ICD10Validator` |
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_بروسيدوريس` | `icdmappings.validators.icd10_validator.ICD10Validator.validate_procedures` |
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd10_validator.ICD10Validator.validate_diagnostics` |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور` | `icdmappings.validators.icd9_validator.ICD9Validator` |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_بروسيدوريس` | `icdmappings.validators.icd9_validator.ICD9Validator.validate_procedures` |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd9_validator.ICD9Validator.validate_diagnostics` |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface` |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_بروسيدوريس` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_procedures` |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_diagnostics` |
| `يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك` | `icdmappings.mappers.mapper_interface.MapperInterface` |
| `يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك_طبّق` | `icdmappings.mappers.mapper_interface.MapperInterface.map` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ICD_10_مدى` | `icdmappings.mappers.utils.icd10_lookup_utils.ICD10Range` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بارس_مدى_باوند` | `icdmappings.mappers.utils.icd10_lookup_utils.parse_range_bound` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بويلد_لوكوب_فروم_مدى_ديسكريبتيونس` | `icdmappings.mappers.utils.icd10_lookup_utils.build_lookup_from_range_descriptions` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_طبّق_حسب_مدى_لوكوب` | `icdmappings.mappers.utils.icd10_lookup_utils.map_by_range_lookup` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ليتير_سبان` | `icdmappings.mappers.utils.icd10_lookup_utils.letter_span` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_نورماليز_يكد_10_كود` | `icdmappings.mappers.utils.icd10_lookup_utils.normalize_icd10_code` |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_يكستراكت_كاتيجوري_رقم` | `icdmappings.mappers.utils.icd10_lookup_utils.extract_category_number` |
| `يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس` | `icdmappings.mappers.icd10_to_blocks.ICD10toBlocks` |
| `يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس_طبّق` | `icdmappings.mappers.icd10_to_blocks.ICD10toBlocks.map` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-icd_mappings/issues) ومعاه الكود ورسالة الخطأ.
